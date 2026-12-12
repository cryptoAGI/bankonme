# bankonme repository map: web reference

The frozen map of all 452 repositories in [github.com/bankonme](https://github.com/bankonme)
(2014-04-15 to 2022-09-04), as a web page for people and a text file for machines.

| File | For | What it is |
|---|---|---|
| [index.html](index.html) | people | The map: one tile per repository by category, and a searchable catalogue |
| [repomap.css](repomap.css) | people | The page's styles |
| [llms.txt](llms.txt) | machines | Historical reference in the [llms.txt](https://llmstxt.org) format: key facts, timeline, categories, the 23 originals, the 14 forks whose upstream was deleted, and the data fields |
| [repos.json](repos.json) | machines | Every repository, one JSON object per line |
| [repos.js](repos.js) | the page | The same data as a script, so `index.html` also works opened straight from disk (`file://`), where browsers block `fetch()` |

Open `index.html` in any browser, from disk or from a web server. GitHub shows it as source; to
view it there, clone the folder or use the copy kept with the map's source at
[cryptoAGI/bankonme](https://github.com/cryptoAGI/bankonme), which also holds the CSV, the raw
GitHub API snapshot and the scripts that rebuild every file here.

Snapshot taken 2026-12-11. The bankonme organization is frozen; this folder does not follow it.
