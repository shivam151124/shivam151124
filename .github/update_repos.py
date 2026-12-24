import json, re, urllib.request
u = "https://api.github.com/users/shivam151124/repos?sort=pushed&per_page=100"
repos = json.load(urllib.request.urlopen(u))
rows = [f"- [{r['name']}]({r['html_url']})" for r in repos if not r["fork"] and r["name"] != "shivam151124"][:10]
s = open("README.md", encoding="utf-8").read()
s = re.sub(r"(<!-- REPOSITORIES:START -->).*?(<!-- REPOSITORIES:END -->)", lambda m: m[1] + "\n" + "\n".join(rows) + "\n" + m[2], s, flags=re.S)
open("README.md", "w", encoding="utf-8").write(s)
