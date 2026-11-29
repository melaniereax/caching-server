# Caching Server

A caching proxy server built with Python (roadmap.sh project).

Run it:
python main.py --port 3000 --origin http://dummyjson.com

It fetches responses from the origin server, stores them in an
in-memory cache, and serves repeat requests from the cache.
Responses include an X-Cache header: HIT (from cache) or MISS
(fetched from origin). Start with --clear-cache to begin with
an empty cache.
Project: https://roadmap.sh/projects/caching-server
