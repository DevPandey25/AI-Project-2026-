"""
╔══════════════════════════════════════════════════════╗
║        AI GAME PROJECT — Python Launcher             ║
║  Starts a local server and opens the game in browser ║
╚══════════════════════════════════════════════════════╝
Run: python run.py
"""
import http.server, socketserver, webbrowser, threading, os, sys

PORT = 8765
DIR  = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=DIR, **kw)
    def log_message(self, fmt, *args):   # silence logs
        pass

def serve():
    with socketserver.TCPServer(("", PORT), Handler) as httpd:
        httpd.serve_forever()

print("╔══════════════════════════════════════╗")
print("║   🎮  AI GAME PROJECT  🎮            ║")
print("╠══════════════════════════════════════╣")
print(f"║  Server → http://localhost:{PORT}      ║")
print("║  Press Ctrl+C to stop                ║")
print("╚══════════════════════════════════════╝")

t = threading.Thread(target=serve, daemon=True)
t.start()
webbrowser.open(f"http://localhost:{PORT}/index.html")

try:
    t.join()
except KeyboardInterrupt:
    print("\n👋  Server stopped.")
    sys.exit(0)
