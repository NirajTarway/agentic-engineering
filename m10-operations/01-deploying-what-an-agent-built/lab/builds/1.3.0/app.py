"""tally-deploy: a very small service. It needs PORT and TALLY_KEY."""
import json
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

VERSION = "1.3.0"
NEEDS = ["TALLY_KEY"]
raise SystemExit(3)  # a crash at the start: imagine a missing library


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        missing = [name for name in NEEDS if not os.environ.get(name)]
        ready = self.path == "/readyz" and not missing
        body = json.dumps({"version": VERSION, "ready": ready, "missing": missing}).encode()
        self.send_response(200 if ready else 503)
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    stop = threading.Timer(120, os._exit, [0])  # a forgotten copy ends by itself
    stop.daemon = True
    stop.start()
    HTTPServer(("127.0.0.1", int(os.environ["PORT"])), Handler).serve_forever()
