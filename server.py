import http.server
import socketserver
import os
import sys
import mimetypes

PORT = 3000
DIRECTORY = os.path.dirname(os.path.abspath(__file__))

# Ensure correct MIME types
mimetypes.init()
mimetypes.add_type('application/javascript', '.js')
mimetypes.add_type('text/css', '.css')
mimetypes.add_type('image/svg+xml', '.svg')
mimetypes.add_type('video/mp4', '.mp4')
mimetypes.add_type('application/json', '.json')

class SPAHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIRECTORY, **kwargs)

    def do_GET(self):
        # Extract requested path without query or hash
        path = self.path.split('?')[0].split('#')[0]
        # Translate to local filesystem path
        local_path = os.path.normpath(os.path.join(DIRECTORY, path.lstrip('/')))

        # If file exists, serve it normally
        if os.path.isfile(local_path):
            return super().do_GET()

        # If it's a directory and has index.html
        if os.path.isdir(local_path) and os.path.isfile(os.path.join(local_path, 'index.html')):
            return super().do_GET()

        # SPA fallback: if requesting any route, serve index.html
        self.path = '/index.html'
        return super().do_GET()

    def end_headers(self):
        # Add CORS and caching headers for dev convenience
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

class ThreadingTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else PORT
    with ThreadingTCPServer(("", port), SPAHandler) as httpd:
        print(f"MAXSPACE clone server running at http://localhost:{port}")
        print("Press Ctrl+C to stop.")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")
