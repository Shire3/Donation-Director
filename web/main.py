import http.server
import socketserver
import os
import webbrowser
import time

PORT = 8000
DIRECTORY = os.path.dirname(os.path.abspath(__file__)) or "."

def run_server():
    os.chdir(DIRECTORY)

    # Ensure index.html exists
    if not os.path.exists("index.html"):
        print("Error: index.html not found in the same folder as main.py")
        return

    handler = http.server.SimpleHTTPRequestHandler

    with socketserver.TCPServer(("", PORT), handler) as httpd:
        url = f"http://localhost:{PORT}/"
        print(f"Serving donation website at: {url}")
        print("Press Ctrl+C to stop the server.")

        # Open browser after a short delay so the server is ready
        def open_browser():
            time.sleep(0.7)
            webbrowser.open(url)

        # Start a thread to open the browser
        import threading
        threading.Thread(target=open_browser, daemon=True).start()

        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nServer stopped.")

if __name__ == "__main__":
    run_server()