import json
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

from jobfeed.feed import load, search

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"

class JobFeedHandler(BaseHTTPRequestHandler):1

def do_GET(self):
        parsed_url = urlparse(self.path)

        if parsed_url.path != "/jobs":
            self.send_error(404, "Endpoint not found")
            return

        params = parse_qs(parsed_url.query)

        city = params.get("city", [None])[0]
        role_contains = params.get("q", [None])[0]

        fresher_value = params.get("fresher_only", ["true"])[0].lower()
        fresher_only = fresher_value not in ("false", "0", "no")

        jobs = load(DATA_PATH)

        results = search(
            jobs,
            city=city,
            role_contains=role_contains,
            fresher_only=fresher_only
        )

        response = json.dumps(results, indent=2).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()

        self.wfile.write(response)


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), JobFeedHandler)

    print("Job Feed API running at http://localhost:8000")

    server.serve_forever()
