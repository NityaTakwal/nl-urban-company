"""Local dev server for the web root: serves web/ as static files and routes /api/<name> to web/api/<name>.py's
`handler` class, the same contract the Vercel Python runtime uses. Loads .env from the repo root so keys stay
server-side. Stdlib only, plus python-dotenv when installed.

Run from the repo root:  .venv/bin/python web/dev.py      ->  http://127.0.0.1:8765/engine/"""
import importlib.util, os, sys
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

WEB = Path(__file__).resolve().parent
HOST, PORT = "127.0.0.1", int(os.environ.get("PORT", "8765"))
REDIRECTS = {"/deck": "/deck/NL_UrbanCompany.pdf", "/engine": "/engine/", "/app": "/app/", "/log": "/log/", "/demo": "/demo/"}   # mirrors vercel.json
_modules = {}   # api name -> module, imported once so in-memory rate limits and cache persist like a warm instance


def load_env():
    try:
        from dotenv import load_dotenv
    except ImportError:
        return
    load_dotenv(WEB.parent / ".env")


def api_module(name):
    if name not in _modules:
        path = WEB / "api" / f"{name}.py"
        if not name.isidentifier() or name.startswith("_") or not path.exists():
            return None
        spec = importlib.util.spec_from_file_location(f"api_{name}", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        _modules[name] = mod
    return _modules[name]


class Dev(SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=str(WEB), **kw)

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def _route(self, method):
        path = urlsplit(self.path).path
        if path in REDIRECTS:
            self.send_response(308)
            self.send_header("Location", REDIRECTS[path])
            self.end_headers()
            return
        if path.startswith("/api/"):
            mod = api_module(path[5:].strip("/"))
            fn = getattr(getattr(mod, "handler", None), f"do_{method}", None)
            if fn is None:
                self.send_error(404 if mod is None else 405)
                return
            fn(self)   # the api handler's methods only use BaseHTTPRequestHandler attributes, so this instance serves
            return
        if path.endswith(".py") or "/." in path or path.startswith("/api"):
            self.send_error(404)
            return
        if method == "GET":
            super().do_GET()
        elif method == "HEAD":
            super().do_HEAD()
        else:
            self.send_error(405)

    def do_GET(self):
        self._route("GET")

    def do_HEAD(self):
        self._route("HEAD")

    def do_POST(self):
        self._route("POST")

    def log_message(self, fmt, *args):   # request line only; bodies (pasted text) are never logged
        sys.stderr.write("%s %s\n" % (self.log_date_time_string(), fmt % args))


if __name__ == "__main__":
    load_env()
    print(f"serving {WEB} at http://{HOST}:{PORT}/engine/  (model key {'found' if os.environ.get('GEMINI_API_KEY') else 'missing'}; Fault Check at /app/)", flush=True)
    ThreadingHTTPServer((HOST, PORT), Dev).serve_forever()
