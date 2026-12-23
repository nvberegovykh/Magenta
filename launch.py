#!/usr/bin/env python3
"""Launch Magenta Studio on macOS, Linux, or Windows using the default browser."""
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import threading
import webbrowser

ROOT = Path(__file__).resolve().parent


class Handler(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(ROOT), **kwargs)


class Server(ThreadingHTTPServer):
    allow_reuse_address = True
    daemon_threads = True


def main():
    server = Server(("127.0.0.1", 0), Handler)
    url = f"http://127.0.0.1:{server.server_port}/"
    threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    print(f"Magenta Studio is open at {url}")
    print("Keep this window open while using the studio. Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping Magenta Studio.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
