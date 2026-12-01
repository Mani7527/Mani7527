"""Rebuild the PR sections of README.md (between PRS/COUNTS/ABOUT markers).

Lists every public PR by USER in repos USER does not own. Closed-unmerged PRs,
private repos and own repos are skipped. Exits without writing on any error.
"""
import json
import os
import re
import sys
import urllib.request
from html import escape

USER = os.environ.get("GH_USER", "Mani7527")
README = "README.md"
QUERY = """
query($login: String!, $after: String) {
  user(login: $login) {
    pullRequests(first: 100, after: $after, states: [OPEN, MERGED]) {
      pageInfo { hasNextPage endCursor }
      nodes { state number title url createdAt mergedAt
        repository { name nameWithOwner url isPrivate description owner { login } } }
    }
  }
}"""


def fetch():
    prs, after = [], None
    while True:
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=json.dumps({"query": QUERY, "variables": {"login": USER, "after": after}}).encode(),
            headers={"Authorization": f"bearer {os.environ['GITHUB_TOKEN']}", "Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=30) as r:
            data = json.load(r)
        if data.get("errors"):
            sys.exit(f"GraphQL error: {data['errors']}")
        page = data["data"]["user"]["pullRequests"]
        prs += page["nodes"]
        if not page["pageInfo"]["hasNextPage"]:
            return prs
        after = page["pageInfo"]["endCursor"]


def clean(text):
    """PR titles/descriptions are other people's text too: no HTML or markdown."""
    text = escape(" ".join((text or "").split()).replace("`", ""), quote=False)
    return re.sub(r"([\\\[\]*_~|!])", r"\\\1", text)


def line(p):
    return f"- [#{p['number']}]({p['url']}) {clean(p['title'])}"


def group(prs):
    out = {}
    for p in prs:
        out.setdefault(p["repository"]["nameWithOwner"], []).append(p)
    return out


def render(prs):
    prs = [p for p in prs if p and not p["repository"]["isPrivate"]
           and p["repository"]["owner"]["login"].lower() != USER.lower()]
    merged = sorted((p for p in prs if p["state"] == "MERGED"), key=lambda p: p["mergedAt"], reverse=True)
    opened = sorted((p for p in prs if p["state"] == "OPEN"), key=lambda p: p["createdAt"], reverse=True)
    mg, og = group(merged), group(opened)

    out = [f"### ✅ Merged ({len(merged)})", "", "<table>"]
    for name, items in mg.items():
        r = items[0]["repository"]
        desc = r["description"] or ""
        desc = desc if len(desc) <= 100 else desc[:97].rsplit(" ", 1)[0] + "..."
        out += ["<tr>", '<td width="80" align="center" valign="top">',
                f'  <a href="{r["url"]}"><img src="https://github.com/{r["owner"]["login"]}.png" width="56" alt="{escape(r["name"])}" /></a>',
                '</td>', '<td valign="top">', "",
                f"**[{clean(name)}]({r['url']})** &nbsp;·&nbsp; *{len(items)} merged*" + ("<br/>" if desc else "")]
        if desc:
            out.append(f"<sub>{clean(desc)}</sub>")
        out += ["", *map(line, items), "", "</td>", "</tr>"]
    out += ["</table>", "", f"### 🔍 In review ({len(opened)})", "", "<details>",
            "<summary>Show open pull requests</summary>", ""]
    for name, items in og.items():
        out += [f"**[{clean(name)}]({items[0]['repository']['url']})**", "", *map(line, items), ""]
    out.append("</details>")

    def repos(g, n=6):
        names = [clean(x.split("/")[1]) for x in g]
        return ", ".join(f"**{x}**" for x in names[:n]) + (" and more" if len(names) > n else "")

    plural = lambda n, s: f"{n} {s}" + ("" if n == 1 else "s")
    counts = [f"- ✅ **{plural(len(merged), 'merged PR')}** across {plural(len(mg), 'project')}",
              f"- 🔍 **{plural(len(opened), 'open PR')}** in review across {plural(len(og), 'project')}"]
    about = "Most of my time goes into open source. Recent merges: " + repos(mg) + f". I have {plural(len(opened), 'PR')} in review right now. Outside of that I build AI tools that run locally and full-stack web apps."
    return {"PRS": "\n".join(out), "COUNTS": "\n".join(counts), "ABOUT": about}


def replace(text, key, body):
    pat = re.compile(rf"(<!-- {key}:START -->).*?(<!-- {key}:END -->)", re.S)
    if len(pat.findall(text)) != 1:
        sys.exit(f"expected exactly one {key} marker pair in {README}")
    return pat.sub(lambda m: f"{m[1]}\n\n{body}\n\n{m[2]}", text)


if __name__ == "__main__":
    prs = json.load(open(os.environ["MOCK"])) if os.environ.get("MOCK") else fetch()
    text = open(README, encoding="utf-8").read()
    for key, body in render(prs).items():
        text = replace(text, key, body)
    open(README, "w", encoding="utf-8").write(text)
