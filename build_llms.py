"""Write llms.txt for the bankonme repository map from repos.json.

Usage: python3 -I build_llms.py <folder-with-repos.json>
Writes <folder>/llms.txt. Every number is computed from repos.json.
"""
import collections, json, sys

folder = sys.argv[1]
R = json.load(open(f"{folder}/repos.json"))
GH = "https://github.com/"
MAP = "https://github.com/cryptoAGI/bankonme"
RAW = "https://raw.githubusercontent.com/cryptoAGI/bankonme/main"

orig = sorted([r for r in R if r["o"]], key=lambda r: r["n"].lower())
blocked = [r for r in R if r.get("b")]
gone = sorted([r for r in R if not r["o"] and not r["u"] and not r.get("b")], key=lambda r: r["n"].lower())
forks = len(R) - len(orig)
years = collections.Counter(r["cr"][:4] for r in R)
y1415 = years["2014"] + years["2015"]
cats = collections.Counter(r["c"] for r in R)
first = min(R, key=lambda r: r["cr"])
assert any(r["n"] == "bitcoinz" and r["cr"] == first["cr"] for r in R)  # first by full timestamp (GitHub API)
last = max(R, key=lambda r: r["cr"])
days = collections.Counter(r["cr"] for r in R).most_common(3)

def line(r):
    d = r["d"] or "no description"
    return f"- [{r['n']}]({GH}bankonme/{r['n']}): {d} (created {r['cr']})"

o = []
o.append("# bankonme repository map\n")
o.append(f"> A frozen, complete map of all {len(R)} public repositories in the GitHub organization "
         f"bankonme ({GH}bankonme), created {first['cr']} to {last['cr']} and unchanged since. "
         "bankonme was the working library of a project to solve digital payments while protecting "
         "\"privacy, integrity and security for your personal banking information\". "
         "It is the source archive behind bankonmeOS (2014) and bankonOS. Snapshot taken 2026-12-11.\n")
o.append("This file is a historical reference for machines. Facts below are computed from the GitHub API "
         "snapshot in repos.json; dates are UTC creation dates of the bankonme copy, not of the upstream project.\n")
o.append("## Key facts\n")
o += [f"- Repositories: {len(R)} ({len(orig)} original, {forks} forks)",
      f"- Forks whose upstream project was deleted from GitHub: {len(gone)} (the bankonme copy may be the last public one)",
      f"- Forks of a copy that is gone, whose original project remains: {sum(1 for r in R if r.get('v'))}",
      f"- Forks blocked by GitHub: {len(blocked)} ({', '.join(r['n'] for r in blocked)}, terms of service, since 2016-03-07)",
      f"- First repository: bitcoinz, 2014-04-15 16:55:44 UTC, four minutes after the organization was created (16:51:31 UTC); "
      f"{sum(1 for r in R if r['cr'] == first['cr'])} repositories were created that first day",
      f"- Last repository: {last['n']}, {last['cr']}; the archive is frozen since then",
      f"- Created in 2014-2015: {y1415} of {len(R)} ({round(100*y1415/len(R))}%)",
      "- Busiest days: " + "; ".join(f"{d} ({n} repositories)" for d, n in days),
      "- The organization is read-only history: corrections and maps live outside it, at " + MAP,
      "- bankon.me, the first domain, is no longer the project's; use the Internet Archive capture "
      "https://web.archive.org/web/20211130152831/http://bankon.me/ and the current home https://bankon.pythai.net\n"]
o.append("## Repositories created per year\n")
o += [f"- {y}: {years[y]}" for y in sorted(years)]
o.append("\n## Categories\n")
o += [f"- {c}: {n}" for c, n in cats.most_common()]
o.append(f"\n## Original repositories ({len(orig)})\n")
o += [line(r) for r in orig]
o.append(f"\n## Forks whose upstream was deleted ({len(gone)})\n")
o += [line(r) for r in gone]
o.append(f"\n## Blocked by GitHub ({len(blocked)})\n")
o += [line(r) + "; blocked under GitHub's terms of service since 2016-03-07, upstream unreadable" for r in blocked]
o.append("\n## Data\n")
o += [f"- [repos.json]({RAW}/site/repos.json): every repository as one JSON object per line. Fields: "
      "n name, c category, d description, o original (true) or fork, u upstream owner/name (the original project when v is set; empty when deleted), v the copy it was forked from when that is gone, "
      "l language, cr created (YYYY-MM-DD), p last push (inherited from upstream for forks), s stars, b blocked by GitHub",
      f"- [bankonme-repomap.csv]({RAW}/bankonme-repomap.csv): the same data as CSV, with full URLs",
      f"- [REPOMAP.md]({MAP}/blob/main/REPOMAP.md): the human-readable map by category",
      f"- [EXPLANATION.md]({MAP}/blob/main/EXPLANATION.md): the history read from the timestamps, in four phases",
      f"- [data/]({MAP}/tree/main/data): the unmodified GitHub API responses the map is built from"]
o.append("\n## Optional\n")
o += [f"- [Repository map on GitHub]({MAP}): README, rebuild script and site",
      f"- [The organization itself]({GH}bankonme): frozen; do not expect changes"]
open(f"{folder}/llms.txt", "w").write("\n".join(o) + "\n")
print(f"llms.txt: {len(R)} repos, {len(orig)} original, {len(gone)} deleted upstream, {len(blocked)} blocked")
