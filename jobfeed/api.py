
import json
from pathlib import Path
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

from jobfeed.feed import load, search

DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "jobs.json"


class JobFeedHandler(BaseHTTPRequestHandler):

    def send_json(self, data, status=200):
        """Send a JSON response with the appropriate HTTP status."""
        response = json.dumps(data, indent=2).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()

        self.wfile.write(response)

    def do_GET(self):
        parsed_url = urlparse(self.path)

        # Homepage endpoint
        if parsed_url.path == "/":
            response = {
                "message": "Welcome to Job Feed API!",
                "description": "Search and explore fresher-friendly job opportunities.",
                "available_endpoints": {
                    "all_jobs": "/jobs",
                    "search_jobs": "/jobs?city=Pune&q=analyst",
                    "include_experienced": "/jobs?fresher_only=false"
                }
            }

            self.send_json(response)
            return

        # Jobs endpoint
        if parsed_url.path == "/jobs":

            params = parse_qs(parsed_url.query)

            city = params.get("city", [None])[0]
            role_contains = params.get("q", [None])[0]

            fresher_value = params.get(
                "fresher_only", ["true"]
            )[0].lower()

            fresher_only = fresher_value not in ("false", "0", "no")

            jobs = load(DATA_PATH)

            results = search(
                jobs,
                city=city,
                role_contains=role_contains,
                fresher_only=fresher_only
            )

            self.send_json(results)
            return

        # Handle unknown endpoints
        self.send_json(
            {"error": "Endpoint not found"},
            status=404
        )


if __name__ == "__main__":
    server = HTTPServer(("localhost", 8000), JobFeedHandler)

    print("Job Feed API running at http://localhost:8000")
    print("Homepage: http://localhost:8000/")
    print("Jobs API: http://localhost:8000/jobs")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down Job Feed API...")
        server.server_close()
