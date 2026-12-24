# muratcanozdemir.github.io

Front page for my project sites, and for selected repositories that have no site.

The front page leads to one page per role (`security/`, `bioinformatics/`, `infrastructure/`, `software/`), and `projects/` lists everything. Edit the lists in `build.py`, then run `python3 build.py` to rewrite them all. Topic tags are in `TAGS` in `build.py`, and `filter.js` turns them into filter buttons on `projects/`. Screenshots live in `images/` (1280 by 800, WebP; `cell-sift.webp` is a crop of its network map; `security.webp` and the lattice, cert-checker, grease, notecast, gated, assay, s3-vectors, sonarqube, door-security, door-software and anypoint images are drawn from `figures/`, `door-infrastructure.webp` is a closer crop of the same map (box 310,330,790,630), `morpha.webp` is a crop of that project's watershed demo, `somabench.svg` is a copy of that project's `docs/figure-summary.svg`, and `terraform-visualizer.webp` is a crop of that project's `docs/images/map.png`, box 16,300,1264,745); `node capture.mjs images` retakes them from the live sites (needs Node 22 and Google Chrome). The look shared by all the project sites is in `theme/v1/`. A push to `main` deploys the folder to GitHub Pages (`.github/workflows/pages.yml`).

Fonts in `fonts/` are Familjen Grotesk and IBM Plex Sans, under the SIL Open Font License.
