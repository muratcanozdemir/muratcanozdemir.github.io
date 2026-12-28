#!/usr/bin/env python3
"""Writes the front page, the three role pages and the list of all projects. Run: python3 build.py"""
import math
from html import escape
from pathlib import Path

BASE = "https://muratcanozdemir.github.io"
GITHUB = "https://github.com/muratcanozdemir"

# (path of the Pages site, screenshot, title, one line, tile class)
TOOLS = [
    ("Terraform-visualizer", "terraform-visualizer", "Terraform State Visualizer", "State, diffs and plans, viewed in your browser.", "tile--lead"),
    ("lattice", "lattice", "lattice", "Semantic dataframe operations over Polars, as a library.", "tile--side"),
    ("cert-checker", "cert-checker", "cert-checker", "Finds TLS hosts affected by Chrome\u2019s planned distrust of P-256 CA keys.", ""),
    ("grease", "grease", "grease", "Drafts outreach emails from a job posting. You send them.", ""),
    ("notecast-py", "notecast-py", "notecast", "Turns a folder of notes into a knowledge graph with a local model.", ""),
]
# One row, several repositories: (title, one line, [(repository, link text)])
SONARQUBE = ("SonarQube tooling", "A Terraform provider, a Go client and CLI, and a plugin that checks shell scripts and CI pipelines.",
             [("terraform-provider-sonarqube", "Terraform provider"), ("sonarqube-go-client", "Go client"), ("sonar-shell-ci-plugin", "Shell and CI plugin")])
# Text rows under the Tools tiles
MORE_TOOLS = [
    (f"{GITHUB}/anypoint-go-client", "anypoint-go-client", "A Go library and single-binary CLI for the MuleSoft Anypoint Platform."),
    (f"{GITHUB}/s3-vectors-at-home", "s3-vectors-at-home", "A self-hosted vector store on MinIO and FAISS that speaks the Amazon S3 Vectors API."),
    (f"{BASE}/pr-drift/", "pr-drift", "Scores how far a pull request departs from a repository\u2019s history, using compression."),
    (f"{GITHUB}/codegraph-lsp", "codegraph-lsp", "Network analysis of a codebase, built from language server output."),
]
BOOKS = [
    ("data_structures", "data-structures", "Data Structures", "Data structures and distributed-systems algorithms, with systems built from them."),
    ("beyond-coverage", "beyond-coverage", "Beyond Coverage", "What passing tests have not shown: testing techniques, tried on real projects."),
    ("pythonings", "pythonings", "pythonings", "Rustlings-style exercises for advanced Python."),
    ("Python-Data-Science", "python-data-science", "Python Data Science", "Machine-learning projects from 2019, revisited, with older methods scored against newer ones."),
    ("white-hacker-tools", "white-hacker-tools", "ops://cheatsheets", "Command references for security, infrastructure and platform work."),
    ("waveguide", "waveguide", "waveguide", "The telecommunications stack, from signals to cellular systems, as a book with demos that run in your browser."),
    ("underkube", "underkube", "underkube", "Kubernetes from the Linux kernel upwards, as a book of experiments."),
    ("first-watch", "first-watch", "first-watch", "What changes on a managed cloud, learned on your own machine. Follows underkube."),
    ("continuum", "continuum", "Continuum", "Partial differential equations you can play with, each checked against a reference."),
    ("signalforge", "signalforge", "Signalforge", "Well-known synth sounds, built from scratch in Rust and playable in your browser."),
]
# Covers for the books page and the front page, by repository: (hue, motif, question)
COVERS = {
    "data_structures": (255, "tree", "How do a database, a message broker or Raft work inside?"),
    "beyond-coverage": (25, "gaps", "What do passing tests still miss?"),
    "pythonings": (95, "indent", "Can you fix broken Python until it passes?"),
    "Python-Data-Science": (305, "scatter", "Does the newer model really do better?"),
    "white-hacker-tools": (150, "prompt", "What was that command again?"),
    "waveguide": (220, "waves", "How does a bit get through the air?"),
    "underkube": (275, "layers", "Why did the pod die?"),
    "first-watch": (60, "beacon", "What changes when someone else runs the cluster?"),
    "continuum": (190, "bells", "Can you watch an equation being solved?"),
    "signalforge": (345, "keys", "How do you build a famous synth sound from nothing?"),
}

# Text rows: (link, title, one line)
BIO = [
    (f"{GITHUB}/assay", "assay", "Tests whether a pre-trained biological model beats a tuned baseline on identical splits."),
    (f"{GITHUB}/somabench", "somabench", "How two somatic variant callers degrade as tumour purity and depth fall. Early, research use only."),
    (f"{BASE}/nf-doctor/", "nf-doctor", "Checks a Slurm site before a Nextflow run, and explains failures after one."),
    (f"{BASE}/morpha/", "morpha", "Mathematical morphology and component trees for images, in Python with Rust hot loops."),
    (f"{GITHUB}/advanced-nn", "advanced-nn", "Feed-forward and attention layers as one similarity-weighted memory read."),
    (f"{GITHUB}/mlops-demo", "mlops-demo", "A local, closed MLOps loop with DVC, Nextflow, MLflow and Grafana."),
]
SECURITY = [
    (f"{BASE}/agent-security-architecture/ciso-summary/", "CISO summary", "AI agents in a fictional regulated lab company: decisions, risks and trade-offs on one page."),
    (f"{BASE}/agent-security-architecture/", "Agent security architecture", "Reference architecture, control mapping, risk assessment and roadmap. Study work."),
    (f"{GITHUB}/gated", "gated", "Scans packages as they are installed and blocks those that break policy."),
]
OTHER = [
    (f"{BASE}/msc-thesis-demo/", "Hyperspectral pixel classification", "A demo of my 2016 MSc thesis, with its networks retrained in 2026."),
    (f"{BASE}/claude-code-reality-check/", "Claude Code reality check", "Do popular Claude Code tips contradict each other? A Lean 4 check with an interactive dashboard."),
    (f"{BASE}/chess-endgames/", "chess-endgames", "How strong players scored in endgames, next to what the tablebase says."),
    (f"{BASE}/RSA/", "RSA padding demo", "Textbook RSA repeats itself and forges a signature; OAEP beside it. Rust, run in your browser."),
    (f"{BASE}/no-sacred-cows/", "No sacred cows", "Philosophical arguments taken apart in Lean 4."),
    (f"{BASE}/culinaria/", "Culinaria", "What sets cuisines apart, as a family tree built from their ingredients."),
    (f"{BASE}/shiftline/", "shiftline", "State machines for food orders, with a call centre console demo on synthetic data."),
    (f"{BASE}/vitae-ordo/", "vitae-ordo", "A children\u2019s game: pick clues until one animal, plant or insect fits."),
    (f"{GITHUB}/webapp-govsc", "webapp-govsc", "One SQLite-backed web app served from C, Go and CGI, benchmarked."),
]


# Topics that cut across the sections, by title. Every entry on the list of all projects needs some.
TAGS = {
    "Where the controls sit": ("Security", "AI and ML"),
    "CISO summary": ("Security", "AI and ML"),
    "Agent security architecture": ("Security", "AI and ML", "Infrastructure"),
    "gated": ("Security", "Developer tools"),
    "cell-sift": ("Bioinformatics", "Data", "AI and ML"),
    "assay": ("Bioinformatics", "AI and ML", "Data"),
    "somabench": ("Bioinformatics", "Data"),
    "nf-doctor": ("Bioinformatics", "Infrastructure", "Developer tools"),
    "morpha": ("Image analysis", "Maths and simulation", "Developer tools", "Software engineering"),
    "advanced-nn": ("AI and ML", "Maths and simulation"),
    "mlops-demo": ("AI and ML", "Infrastructure", "Bioinformatics"),
    "Terraform State Visualizer": ("Infrastructure", "Developer tools"),
    "lattice": ("Data", "AI and ML", "Developer tools"),
    "cert-checker": ("Security", "Infrastructure", "Developer tools"),
    "grease": ("AI and ML", "Developer tools"),
    "notecast": ("AI and ML", "Data"),
    "SonarQube tooling": ("Infrastructure", "Developer tools", "Security", "Software engineering"),
    "anypoint-go-client": ("Infrastructure", "Developer tools", "Software engineering"),
    "s3-vectors-at-home": ("Infrastructure", "Data", "AI and ML"),
    "pr-drift": ("Developer tools", "Data", "Software engineering"),
    "codegraph-lsp": ("Developer tools", "Data", "Software engineering"),
    "Data Structures": ("Books and guides", "Infrastructure", "Data", "Software engineering"),
    "Beyond Coverage": ("Books and guides", "Developer tools", "Software engineering"),
    "pythonings": ("Books and guides", "Developer tools", "Software engineering"),
    "Python Data Science": ("Books and guides", "AI and ML", "Data"),
    "ops://cheatsheets": ("Books and guides", "Security", "Infrastructure"),
    "waveguide": ("Signals", "Maths and simulation", "Books and guides"),
    "underkube": ("Books and guides", "Infrastructure"),
    "first-watch": ("Books and guides", "Infrastructure"),
    "shiftline": ("Software engineering",),
    "vitae-ordo": ("Games",),
    "Continuum": ("Maths and simulation", "Books and guides"),
    "Signalforge": ("Signals", "Maths and simulation", "Books and guides"),
    "Hyperspectral pixel classification": ("Remote sensing", "Image analysis", "AI and ML"),
    "Claude Code reality check": ("AI and ML", "Maths and simulation", "Developer tools"),
    "chess-endgames": ("Data",),
    "RSA padding demo": ("Security", "Maths and simulation"),
    "No sacred cows": ("Maths and simulation",),
    "Culinaria": ("Data",),
    "webapp-govsc": ("Infrastructure", "Software engineering"),
}


def tags(title):
    items = "".join(f"<li>{escape(t)}</li>" for t in TAGS[title])
    return f'\n          <ul class="tags" aria-label="Topics">{items}</ul>'


def shot(image, eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img class="shot" src="../images/{image}.webp" width="1280" height="800" alt="" {load}>'


def group(title, line, repos):
    links = " ".join(f'<a href="{GITHUB}/{repo}">{escape(text)}</a>' for repo, text in repos)
    return f'''          <li class="row row--group">
            <h3>{escape(title)}</h3>
            <div><p class="tile__line">{escape(line)}</p><p class="row__links">{links}</p>{tags(title)}</div>
          </li>'''


def tile(path, image, title, line, extra="", eager=False):
    return f'''        <li class="tile {extra}">
          {shot(image, eager)}
          <h3><a href="{BASE}/{path}/">{escape(title)}</a></h3>
          <p class="tile__line">{escape(line)}</p>{tags(title)}
        </li>'''


def rows(items):
    return "\n".join(
        f'''          <li class="row">
            <h3><a href="{url}">{escape(title)}</a></h3>
            <p class="tile__line">{escape(line)}</p>{tags(title)}
          </li>'''
        for url, title, line in items
    )


GH = GITHUB
# The role pages. Each case: (question, what was done, label, result, image, image description, [(url, link text)])
ROLES = [
    ("security", "Security and architecture",
     "Decisions, trade-offs and controls, and what each one does not cover.",
     "door-security", [
        ("Can a regulated lab let AI agents act in its systems?",
         "Wrote a reference architecture, risk assessment and CISO summary for a fictional life sciences company.",
         "What I concluded",
         "Yes, through one controlled route, with a person approving every change and no direct writes to regulated records. Prompt injection can be contained but not removed. A wrong agent draft approved into a regulated record stays above risk appetite, so that use waits for further controls. This is a design, not a built system.",
         "security", "Trust zones: an untrusted agent runtime, a control zone and a data zone",
         [(f"{BASE}/agent-security-architecture/ciso-summary/", "CISO summary"), (f"{BASE}/agent-security-architecture/", "Architecture")]),
        ("Can a bad package be stopped as it is installed?",
         "Built gated, a daemon that scans what package managers download and applies policy to it.",
         "What I found",
         "It depends on privilege. With kernel permission events the installer is held until the verdict. Without them gated races the package manager and can lose, and it then says so in the installer\u2019s own output.",
         "gated", "A download is scanned and allowed or denied, in one of two modes",
         [(f"{GH}/gated", "gated")]),
        ("Will Chrome\u2019s P-256 change affect my TLS hosts?",
         "Built cert-checker, which follows every certificate path to a root in the Chrome Root Store.",
         "What I found",
         "On 22 December 2026, github.com served an ECDSA chain through a P-256 intermediate, which is affected, and an RSA chain, which is not. google.com was not affected. Chrome intends to apply the change from 15 March 2027.",
         "cert-checker", "cert-checker output for github.com and google.com",
         [(f"{BASE}/cert-checker/", "cert-checker")]),
     ]),
    ("bioinformatics", "Bioinformatics",
     "Questions asked of public data, with the results and their limits.",
     "cell-sift", [
        ("Which flow cytometry barcodes stay distinct?",
         "Treated published barcodes as vectors, and tested on measured and simulated cells which can be told apart.",
         "What I found",
         "The 61 measured protein pairs separate well, with mean recall 0.986. Simulation is not enough on its own: it predicted 0.99 recall for one pair that a two-protein fit reads at 0.16 on real cells. Exploratory, not peer reviewed.",
         "cell-sift", "Map of single cells: cells carrying a pair of proteins form separate islands",
         [(f"{BASE}/cell-sift/", "cell-sift dashboard"), (f"{GH}/cell-sift", "Code and report")]),
        ("Does a pre-trained biological model beat a simple baseline?",
         "Built assay, and began by re-analysing the tables published in the CellGemma technical report.",
         "What I found",
         "24 of 27 stated aggregates replicate; 3 do not, and one of those reverses a comparison. The model\u2019s mean beats the mean-shift baseline in all 32 settings, with separated 95% intervals in 23.",
         "assay", "24 of 27 aggregates replicate, 3 do not",
         [(f"{GH}/assay", "assay")]),
        ("How do somatic variant callers degrade as purity and depth fall?",
         "Built a Nextflow pipeline and scored Mutect2 and Strelka2 against public truth sets.",
         "What I found",
         "SNV recall follows tumour read depth. On HG008, Strelka2 recalls more and Mutect2 is more precise; on trio mixtures, Mutect2 does better at low purity. One chromosome only, research use only.",
         "somabench.svg", "Recall and precision against tumour read depth",
         [(f"{GH}/somabench", "somabench")]),
     ]),
    ("infrastructure", "Infrastructure and platforms",
     "Tools you can install, for Terraform, SonarQube and vector search.",
     "door-infrastructure", [
        ("What is in this Terraform state, and what is about to change?",
         "Built a viewer that runs in the browser; files are not uploaded.",
         "What you get",
         "Module maps, comparison of two states or a plan with risk flags and blast radius, and a drift check for CI. Install with uvx terraform-state-visualizer.",
         "terraform-visualizer", "Map of the modules in a Terraform state and their dependencies",
         [(f"{BASE}/Terraform-visualizer/", "Open the app")]),
        ("Can SonarQube be managed as code, down to the pipelines?",
         "Built a Terraform provider, a Go client and CLI, and an analysis plugin.",
         "What you get",
         "The provider is in the Terraform Registry, with a migration guide from jdamata/sonarqube. The plugin adds ShellCheck and pipeline security rules to Community Build.",
         "sonarqube", "A quality gate written in Terraform",
         [("https://registry.terraform.io/providers/muratcanozdemir/sonarqube/latest", "Provider"), (f"{GH}/sonarqube-go-client", "Go client"), (f"{GH}/sonar-shell-ci-plugin", "Plugin")]),
        ("Can I use the S3 Vectors API without AWS?",
         "Built a self-hosted vector store on MinIO and FAISS that speaks that API.",
         "What you get",
         "Search by meaning, keyword or both, from the AWS SDKs or a text API. Install with pip install s3-vectors-at-home.",
         "s3-vectors", "A text search that matches a cat sentence to a kitten query",
         [(f"{GH}/s3-vectors-at-home", "s3-vectors-at-home")]),
     ]),
    ("software", "Software engineering",
     "Larger codebases, with their size and how they are tested.",
     "door-software", [
        ("Can I build the systems I would otherwise only describe?",
         "Implemented data structures and distributed-systems algorithms in Python, and systems built from them in Go, as a book with the code.",
         "What you get",
         "About 60,000 lines of code and 34,000 of tests: Raft, a SQL database, a message broker and more, with fuzzing and a linearizability checker.",
         "data-structures", "The Data Structures book",
         [(f"{BASE}/data_structures/", "Read the book"), (f"{GH}/data_structures", "Code")]),
        ("What do passing tests with full coverage still miss?",
         "Tried testing techniques on my own projects at fixed commits, and wrote up each as a chapter with the script that reproduces it.",
         "What I found",
         "Seven bugs, six of them planted and one real, got past passing tests although the line had run. Removing redundant tests gained little: the gaps were the larger result.",
         "beyond-coverage", "The Beyond Coverage book",
         [(f"{BASE}/beyond-coverage/", "Read the book"), (f"{GH}/beyond-coverage", "Code")]),
        ("How do I know an image algorithm gives the right answer?",
         "Built morpha, a Python image-processing library with its hot loops in Rust, about 38,000 lines without tests.",
         "What I found",
         "Release 0.2.0 changed many outputs, and lists them as breaking changes. The tests check algorithms against brute-force versions of their definitions and compare with libraries such as scikit-image and SciPy.",
         "morpha", "morpha\u2019s watershed demo: the gradient of a photo of coins, and the regions found",
         [(f"{BASE}/morpha/", "Documentation"), (f"{GH}/morpha", "Code")]),
        ("Can a vendor platform be scripted without its heavy CLI?",
         "Wrote a Go client library and command line tool for the MuleSoft Anypoint Platform, about 21,000 lines without tests.",
         "What you get",
         "A library that uses only the standard library, and a single binary for Linux, macOS and Windows with checksums and build provenance.",
         "anypoint", "Go code that lists Anypoint environments",
         [(f"{GH}/anypoint-go-client", "anypoint-go-client")]),
     ]),
]


def motif(kind):
    """The drawing on a cover, in a 200 by 150 box."""
    line = lambda pts, o=1: f'<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" opacity="{o:.2f}"/>'
    dot = lambda x, y, r=5, o=1: f'<circle class="fill" cx="{x:.1f}" cy="{y:.1f}" r="{r}" opacity="{o:.2f}"/>'
    box = lambda x, y, w, h, o=1: f'<rect class="fill" x="{x}" y="{y}" width="{w}" height="{h}" rx="3" opacity="{o:.2f}"/>'
    if kind == "tree":
        levels = [[(100, 20)], [(55, 65), (145, 65)], [(30, 115), (80, 115), (120, 115), (170, 115)]]
        parts = [line([p, c], .5) for up, down in zip(levels, levels[1:]) for i, p in enumerate(up) for c in down[2 * i:2 * i + 2]]
        parts += [dot(x, y, 9) for level in levels for x, y in level]
    elif kind == "gaps":
        missed = {(1, 4), (3, 1), (4, 6)}
        parts = [f'<rect x="{22 + c * 20}" y="{22 + r * 20}" width="14" height="14" rx="3"/>' if (r, c) in missed
                 else box(22 + c * 20, 22 + r * 20, 14, 14, .55) for r in range(6) for c in range(8)]
    elif kind == "indent":
        rows_ = [(0, 90), (1, 70), (2, 110), (2, 60), (1, 100), (2, 80), (0, 50)]
        parts = [box(30 + d * 22, 18 + i * 17, w, 8, 1 if i == 3 else .45) for i, (d, w) in enumerate(rows_)]
    elif kind == "scatter":
        parts = [dot(20 + i * 8.4, 125 - i * 4.6 + 14 * math.sin(i * 2.7), 3.5, .6) for i in range(20)]
        parts += [line([(20, 126), (180, 36)])]
    elif kind == "prompt":
        parts = [line([(30, 40), (55, 60), (30, 80)]), box(70, 74, 40, 7)]
        parts += [box(30, 100 + i * 15, w, 6, .4) for i, w in enumerate((130, 95, 115))]
    elif kind == "waves":
        parts = [line([(x, 75 + a * math.sin(x / p) * math.sin(math.pi * (x - 10) / 180)) for x in range(10, 191, 2)], o)
                 for a, p, o in ((52, 9, 1), (38, 15, .6), (24, 5, .35))]
    elif kind == "layers":
        parts = [f'<path d="M100 {y} L175 {y + 25} L100 {y + 50} L25 {y + 25} Z" opacity="{o}"/>' for y, o in ((15, 1), (42, .65), (69, .45), (90, .25))]
    elif kind == "beacon":
        parts = [f'<path d="M{100 - r} 125 A{r} {r} 0 0 1 {100 + r} 125" opacity="{o}"/>' for r, o in ((30, 1), (55, .65), (80, .4), (105, .2))]
        parts += [line([(100, 125), (165, 45)]), dot(100, 125, 8), dot(140, 76, 5)]
    elif kind == "keys":
        parts = [f'<rect x="{20 + i * 20}" y="45" width="20" height="90" rx="3"/>' for i in range(8)]
        parts += [box(33 + i * 20, 45, 14, 52) for i in (0, 1, 3, 4, 5)]
        parts += [line([(x, 22 + 12 * math.sin((x - 20) / 9)) for x in range(20, 181, 3)], .65)]
    else:  # bells: a pulse spreading as heat does
        parts = [line([(x, 128 - 1900 / s * math.exp(-((x - 100) / s) ** 2 / 2)) for x in range(10, 191, 3)], o)
                 for s, o in ((17, 1), (27, .65), (42, .45), (65, .28))]
    return f'<svg viewBox="0 0 200 150" aria-hidden="true">{"".join(parts)}</svg>'


def cover(repo, title):
    hue, kind, _ = COVERS[repo]
    return f'''<span class="cover" style="--hue: {hue}">
            <span class="cover__title">{escape(title).replace("_", "_<wbr>")}</span>
            {motif(kind)}
            <span class="cover__by">Murat Can Ozdemir</span>
          </span>'''


def books_page():
    items = "\n".join(
        f'''          <li class="book">
            <a href="{BASE}/{repo}/" tabindex="-1" aria-hidden="true">{cover(repo, title)}</a>
            <h2><a href="{BASE}/{repo}/">{escape(COVERS[repo][2])}</a></h2>
            <p class="tile__line"><b>{escape(title)}.</b> {escape(line)}</p>
            <p class="row__links"><a href="{BASE}/{repo}/">Read it</a> <a href="{GITHUB}/{repo}">Code</a></p>
          </li>'''
        for repo, _, title, line in BOOKS)
    page("books", "Books: Murat Can Ozdemir", "Free books by Murat Can Ozdemir, with code you can run.",
         f'''    <section class="section section--first">
      <div class="container">
        <h1>Books</h1>
        <p class="lead intro">Free to read online, with the code beside them. Pick the question you want answered.</p>
        <ul class="library">
{items}
        </ul>
      </div>
    </section>''')


def shelf():
    return "\n".join(f'          <li><a href="{BASE}/{repo}/" aria-label="{escape(title)}">{cover(repo, title)}</a></li>'
                     for repo, _, title, _ in BOOKS)


def picture(image, alt, root="../"):
    file = image if "." in image else f"{image}.webp"
    return f'<img class="art" src="{root}images/{file}" alt="{escape(alt)}" loading="lazy">'


def page(path, title, description, main, script=""):
    root = "../" if path else ""
    nav = "".join(f'\n      <a class="pill__jump" href="{root}{p}/"{current}>{label}</a>'
                  for p, label in (("security", "Security"), ("bioinformatics", "Bioinformatics"), ("infrastructure", "Infrastructure"), ("software", "Software"), ("books", "Books"), ("projects", "All projects"))
                  for current in [' aria-current="page"' if p == path else ""])
    url = f"{BASE}/{path}/" if path else f"{BASE}/"
    html = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  <meta name="description" content="{escape(description)}">
  <meta property="og:title" content="{escape(title)}">
  <meta property="og:description" content="{escape(description)}">
  <meta property="og:url" content="{url}">
  <link rel="canonical" href="{url}">
  <link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="{root}style.css">{f'''
  <script src="{root}{script}" defer></script>''' if script else ""}
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="top">
    <nav class="pill" aria-label="Site">
      <a class="pill__name" href="{root or "./"}">Murat Can Ozdemir</a>{nav}
      <a href="{GITHUB}">GitHub</a>
    </nav>
  </header>

  <main id="main">
{main}
  </main>

  <footer class="foot">
    <div class="container">
      <p class="foot__name">Murat Can Ozdemir</p>
      <p class="foot__links"><a href="{root}security/">Security</a> <a href="{root}bioinformatics/">Bioinformatics</a> <a href="{root}infrastructure/">Infrastructure</a> <a href="{root}software/">Software</a> <a href="{root}books/">Books</a> <a href="{root}projects/">All projects</a> <a href="{GITHUB}">GitHub</a></p>
    </div>
  </footer>
</body>
</html>
'''
    out = Path(__file__).parent / path
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(html, encoding="utf-8")


def front():
    doors = "\n".join(
        f'''          <li class="tile" id="{anchor}">
            {picture(image, "", "")}
            <h2><a href="{path}/">{escape(title)}</a></h2>
            <p class="tile__line">{escape(line)}</p>
          </li>'''
        for anchor, (path, title, line, image, _) in zip(("security", "bio", "tools", "software"), ROLES))
    page("", "Murat Can Ozdemir: security, bioinformatics, infrastructure and software",
         "AI security architecture, bioinformatics, infrastructure and software work by Murat Can Ozdemir.",
         f'''    <section class="hero">
      <div class="container hero__in">
        <h1>Working toward secure AI and infrastructure for regulated science</h1>
        <p class="lead">Security architecture, bioinformatics, platform and software engineering. Start with the question closest to yours.</p>
      </div>
    </section>

    <section class="section section--first" aria-label="Where to start">
      <div class="container">
        <ul class="doors">
{doors}
        </ul>
        <p class="more"><a class="key" href="projects/">All projects</a></p>
      </div>
    </section>

    <section class="section band" aria-labelledby="shelf-h">
      <div class="container">
        <h2 id="shelf-h">Books you can run</h2>
        <ul class="shelf">
{shelf()}
        </ul>
        <p class="more"><a class="key key--primary" href="books/">Browse the books</a></p>
      </div>
    </section>''')


def role(path, title, intro, _, cases):
    body = "\n".join(
        f'''        <article class="case">
          <a href="../images/{image if "." in image else image + ".webp"}">{picture(image, alt)}</a>
          <div class="case__text">
            <h2>{escape(question)}</h2>
            <p><b>What I did.</b> {escape(did)}</p>
            <p><b>{label}.</b> {escape(found)}</p>
            <p class="row__links">{" ".join(f'<a href="{url}">{escape(text)}</a>' for url, text in links)}</p>
          </div>
        </article>'''
        for question, did, label, found, image, alt, links in cases)
    page(path, f"{title}: Murat Can Ozdemir", intro,
         f'''    <section class="section section--first">
      <div class="container">
        <h1>{escape(title)}</h1>
        <p class="lead intro">{escape(intro)}</p>
{body}
      </div>
    </section>''')


front()
books_page()
for r in ROLES:
    role(*r)

tools = "\n".join(tile(*t) for t in TOOLS)
books = "\n".join(tile(*b) for b in BOOKS)
bio = rows(BIO)
other = rows(OTHER)
security = rows(SECURITY)
more_tools = group(*SONARQUBE) + "\n" + rows(MORE_TOOLS)


page("projects", "All projects: Murat Can Ozdemir", "Every project by Murat Can Ozdemir, by subject.",
     f'''    <section class="section section--first">
      <div class="container">
        <h1>All projects</h1>
      </div>
    </section>

    <section class="section" id="security" aria-labelledby="security-h">
      <div class="container">
        <h2 id="security-h">Security and architecture</h2>
        <div class="split">
          <figure class="showcase">
            <a href="{BASE}/agent-security-architecture/"><img class="figure-plot" src="../images/security.webp" width="1104" height="1152" alt="Three zones: an untrusted agent runtime, a control zone with guardrails, a tool gateway and human approval, and a data zone with business systems and regulated records"></a>
            <figcaption>
              <h3><a href="{BASE}/agent-security-architecture/">Where the controls sit</a></h3>
              <p>Outside the agent, where a prompt cannot change them. A design for a fictional company.</p>{tags("Where the controls sit")}
            </figcaption>
          </figure>
          <ul class="rows">
{security}
          </ul>
        </div>
      </div>
    </section>

    <section class="section" id="bio" aria-labelledby="bio-h">
      <div class="container">
        <h2 id="bio-h">Bioinformatics</h2>
        <div class="split">
          <figure class="showcase">
            <a href="{BASE}/cell-sift/"><img class="figure-plot" src="../images/cell-sift.webp" width="1104" height="1152" alt="Map of single cells as a neural network sees them: cells carrying a pair of proteins form separate islands, with many three-protein cells scattered between"></a>
            <figcaption>
              <h3><a href="{BASE}/cell-sift/">cell-sift</a></h3>
              <p>Which flow cytometry barcodes stay distinct, and which get confused. Exploratory, on public data.</p>{tags("cell-sift")}
            </figcaption>
          </figure>
          <ul class="rows">
{bio}
          </ul>
        </div>
      </div>
    </section>

    <section class="section" id="tools" aria-labelledby="tools-h">
      <div class="container">
        <h2 id="tools-h">Tools</h2>
        <ul class="bento">
{tools}
        </ul>
        <ul class="rows">
{more_tools}
        </ul>
      </div>
    </section>

    <section class="section band" id="books" aria-labelledby="books-h">
      <div class="container">
        <h2 id="books-h"><a href="../books/">Books and references</a></h2>
        <ul class="pairs">
{books}
        </ul>
      </div>
    </section>

    <section class="section" id="other" aria-labelledby="other-h">
      <div class="container">
        <h2 id="other-h">Other research and experiments</h2>
        <ul class="rows">
{other}
        </ul>
      </div>
    </section>''', "filter.js")
