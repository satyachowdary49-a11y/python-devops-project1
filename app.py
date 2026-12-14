from http.server import HTTPServer, BaseHTTPRequestHandler

class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        self.send_response(200)
        self.send_header("Content-type", "text/html")
        self.end_headers()

        self.wfile.write(b"<h1>Python DevOps Project</h1>")
        self.wfile.write(b"<h2>Application Deployed Successfully!</h2>")

server = HTTPServer(("0.0.0.0", 8000), MyHandler)

print("Python application running on port 8000")

server.serve_forever()
