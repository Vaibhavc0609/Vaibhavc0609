import json, os, re, urllib.request

USER = "Vaibhavc0609"
headers = {"Accept": "application/vnd.github+json"}
if os.getenv("GITHUB_TOKEN"):
    headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
url = f"https://api.github.com/users/{USER}/repos?sort=created&direction=desc&per_page=100"
repos = json.load(urllib.request.urlopen(urllib.request.Request(url, headers=headers)))

lines = []
for r in repos:
    if r["fork"] or r["name"] == USER:
        continue
    about = " ".join((r["description"] or "").split()).replace("<", "&lt;")
    lines.append(f"* [{r['name']}]({r['html_url']})" + (f": {about}" if about else ""))

readme = open("README.md", encoding="utf-8").read()
block = "<!--repos-->\n" + "\n".join(lines[:5]) + "\n<!--/repos-->"
readme = re.sub(r"<!--repos-->.*?<!--/repos-->", lambda m: block, readme, flags=re.S)
open("README.md", "w", encoding="utf-8").write(readme)
