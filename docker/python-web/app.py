from http.server import HTTPServer, BaseHTTPRequestHandler

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()
        self.wfile.write(b"<h1>Hello from Gary's Python Docker Server!</h1>")
        self.wfile.write(b"<p>CSE644 Assignment</p>")

HTTPServer(("0.0.0.0", 8888), Handler).serve_forever()
