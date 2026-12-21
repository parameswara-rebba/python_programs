# Lesson: Web requests
# Run it from the repo root:  python 3_advanced/10_automation/lessons/09_web_requests.py

"""Talk to websites and web APIs with urllib (built in). Most people later install the friendlier
`requests` package (python -m pip install requests), which works the same way in spirit.

This lesson builds URLs and parses a JSON response without going online, so it always runs.
The real network call is at the bottom and only runs if you set RUN_ONLINE = True.
"""

import json
from urllib.parse import urlencode, urlparse, quote
from urllib.request import Request, urlopen

RUN_ONLINE = False

params = {"q": "python tutorial", "page": 2}
url = "https://api.example.com/search?" + urlencode(params)     # spaces and symbols are escaped
print(url)
parts = urlparse(url)
print(parts.scheme, parts.netloc, parts.path, parts.query)
print(quote("a file name.txt"))

# What an API typically sends back: JSON text
response_text = '{"results": [{"title": "Intro", "stars": 5}, {"title": "Loops", "stars": 4}]}'
data = json.loads(response_text)
for item in data["results"]:
    print(f"  {item['title']}: {'*' * item['stars']}")

if RUN_ONLINE:
    request = Request("https://api.github.com/repos/python/cpython", headers={"User-Agent": "learning-python"})
    with urlopen(request, timeout=10) as response:
        repo = json.load(response)
    print("cpython has", repo["stargazers_count"], "stars")
