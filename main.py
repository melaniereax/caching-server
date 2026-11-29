from http.server import BaseHTTPRequestHandler, HTTPServer
import urllib.request
import argparse

parser = argparse.ArgumentParser()
parser.add_argument("--port", type=int)
parser.add_argument("--origin", type=str)
parser.add_argument("--clear-cache", action="store_true")

args = parser.parse_args()

cache = {}

if args.clear_cache:
    cache.clear()
    print("Cache cleared")


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path in cache:
            print("HIT")
            label = "HIT"
            answer = cache[self.path]
        else:
            print("MISS")
            label = "MISS"
            url = args.origin + self.path
            request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            answer = urllib.request.urlopen(request).read()
            cache[self.path] = answer
        self.send_response(200)
        self.send_header("X-Cache", label)
        self.end_headers()
        self.wfile.write(answer)

server = HTTPServer(("localhost", args.port), Handler)
server.serve_forever()
