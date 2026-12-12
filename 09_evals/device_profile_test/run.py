# Does the device list change Fault Check's answer? Same fault, two different device profiles (one fault with none).
# Run with the local server up: python3 09_evals/device_profile_test/run.py > 09_evals/device_profile_test/results.txt
import json, urllib.request, concurrent.futures as cf
API="http://127.0.0.1:8765/api/agent"
base={"category":"AC service","home":"2 BHK flat","city":"Pune","notes":""}
cases=[("washing machine is not draining, water stays in the drum",["front-load washing machine, 5–10 yrs"],["top-load washing machine, under 2 yrs"]),
("AC is on but not cooling much",["window AC, 10+ yrs"],["split AC, inverter, under 2 yrs"]),
("geyser water is only lukewarm",["storage geyser, 10+ yrs"],["instant geyser, under 2 yrs"]),
("fridge is not cooling properly",["double-door fridge, 10+ yrs"],[])]
def call(p,apps):
    j=dict(base,appliances=apps,id="custom")
    r=urllib.request.Request(API,data=json.dumps({"job":j,"problem":p}).encode(),headers={"Content-Type":"application/json"})
    return json.load(urllib.request.urlopen(r,timeout=60))
jobs=[(p,a) for p,a1,a2 in cases for a in (a1,a2)]
with cf.ThreadPoolExecutor(4) as ex:
    res=list(ex.map(lambda x:call(*x),jobs))
for (p,a),d in zip(jobs,res):
    print("\n##",p,"|",a,"->",d.get("verdict"),d.get("error"))
    print(" H:",d.get("headline")); print(" R:",(d.get("reasoning") or "")[:300])
    for s in d.get("steps",[]): print("  -",s[:160])
