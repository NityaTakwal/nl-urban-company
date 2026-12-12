"""Proves build 6 sends the model the same request as build 5 whenever the device type is unknown.

  python3 09_evals/prompt_diff.py [build5_agent.py] [typed_ids_out.json]

Builds the full model request (system prompt + user message) for every case in the main, holdout and device
sets under both builds. Untyped cases must be byte-identical; any difference prints "UNTYPED DIFF <id>".
Typed case ids are written out, since only those need re-testing on the live model.
"""
import importlib.util, json, glob, os, sys, collections
def load(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
b5 = load('b5', sys.argv[1] if len(sys.argv) > 1 else '09_evals/build5_ref/agent.py'); b6 = load('b6', 'web/api/agent.py')
assert b5.SYSTEM == b6.SYSTEM, 'SYSTEM differs'
cases = []
for f in [x for x in glob.glob('09_evals/cases/*.jsonl') if 'blind' not in x] + glob.glob('09_evals/cases_holdout*/holdout*.jsonl') + ['09_evals/cases_device/device.jsonl']:
    for l in open(f):
        if l.strip():
            c = json.loads(l); c['_f'] = f.split('/')[1]; cases.append(c) if 'problem' in c else None
cnt = collections.Counter(); typed_ids = collections.defaultdict(list)
for c in cases:
    job = dict({"id": "custom", "category": "Home repair", "home": "", "city": "", "notes": "", "appliances": c.get('appliances', [])}, **(c.get('job') or {}))
    job.setdefault('appliances', [])
    for k in ("category", "home", "city", "notes"): job.setdefault(k, "")
    p = c['problem']
    ids5 = b5.lookup_public_guidance(p, job['appliances']); ids6 = b6.lookup_public_guidance(p, job['appliances'])
    assert ids5 == ids6
    c5 = [b5.ENTRIES[i] for i in ids5] or [b5.ENTRIES['general']]
    c6 = [b6.typed_entry(b6.ENTRIES[i], b6.device_type(i, job, p)) for i in ids6] or [b6.ENTRIES['general']]
    typed = any(x.get('device_type') for x in c6)
    same = b5._user_prompt(job, p, c5) == b6._user_prompt(job, p, c6)
    hc = json.dumps(b5.home_card(job)) == json.dumps(b6.home_card(job)) if hasattr(b5, 'home_card') else None
    cnt[(c['_f'], 'typed' if typed else 'untyped', 'same' if same else 'DIFF')] += 1
    if typed: typed_ids[(c['_f'], c.get('set') or c['id'].split('-')[0])].append(c['id'])
    if not typed and not same: print('UNTYPED DIFF', c['id'])
for k, v in sorted(cnt.items()): print(k, v)
print({k: len(v) for k, v in typed_ids.items()})
json.dump({f'{a}|{b}': v for (a, b), v in typed_ids.items()}, open(sys.argv[2] if len(sys.argv) > 2 else os.devnull, 'w'))
