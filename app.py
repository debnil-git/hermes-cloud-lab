
from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import os
from datetime import datetime, timezone


class HealthHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path == "/health":
            response = {
                "status": "healthy",
                "application": "Hermes Cloud Lab",
                "environment": os.environ.get("APP_ENV", "not-set"),
                "message": "Python application is running!",
                "timestamp": datetime.now(timezone.utc).isoformat()
            }

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(response).encode())

        else:
            self.send_response(200)
            self.send_header("Content-Type", "text/plain")
            self.end_headers()
            self.wfile.write(
                b"Welcome to Hermes Cloud Lab!"
            )


port = int(os.environ.get("PORT", 8080))

server = HTTPServer(("0.0.0.0", port), HealthHandler)

print(f"Hermes Cloud Lab running on port {port}")

server.serve_forever()
