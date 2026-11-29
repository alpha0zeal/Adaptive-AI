"""Adaptive AI Full-Stack Unified Runner.

Starts the FastAPI backend and serves the advanced glassmorphic web UI
directly in the browser. Automatically chooses an open port.
"""

import os
import socket
import sys
import threading
import time
import webbrowser
from pathlib import Path

# Resolve base directories
ROOT_DIR = Path(__file__).resolve().parent
BACKEND_DIR = ROOT_DIR / "adaptive-ai-backend"
DATA_DIR = BACKEND_DIR / "data"

# Ensure backend is on PYTHONPATH
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

# Ensure data directory exists for SQLite
DATA_DIR.mkdir(parents=True, exist_ok=True)
os.chdir(BACKEND_DIR)


def find_free_port(start_port=8000, max_tries=10):
    for port in range(start_port, start_port + max_tries):
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            try:
                s.bind(("0.0.0.0", port))
                return port
            except OSError:
                continue
    return start_port


def open_browser(port):
    time.sleep(1.2)
    url = f"http://localhost:{port}"
    print(f"\n[+] Opening Adaptive AI in your browser: {url}\n")
    webbrowser.open(url)


def main():
    port = find_free_port(8000)

    print("=" * 65)
    print("  🚀 Starting Adaptive AI — Advanced Glassmorphic Platform")
    print(f"  🌐 URL: http://localhost:{port}")
    print(f"  📚 API Docs: http://localhost:{port}/docs")
    print("  ⭐ Thompson-Sampling Adaptation Engine Active")
    print("=" * 65)

    threading.Thread(target=open_browser, args=(port,), daemon=True).start()

    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=port, reload=False)


if __name__ == "__main__":
    main()
