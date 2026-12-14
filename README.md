# axxess-triaxis.github.io

Portfolio site, served by GitHub Pages at https://axxess-triaxis.github.io.

- `index.html`: the whole site (no build step).
- `portfolio.config.json`: name, intro, links, stack, and which repos are featured, hackathon entries or hidden. Edit this to change the page.
- `data.json`: repo data from the GitHub API, regenerated daily by `.github/workflows/refresh.yml`.
- `scripts/build_data.py`: the generator. Run locally with `python scripts/build_data.py`.
