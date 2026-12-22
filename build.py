#!/usr/bin/env python3
"""Writes index.html from the project list below. Run: python3 build.py"""
from html import escape
from pathlib import Path

BASE = "https://muratcanozdemir.github.io"
GITHUB = "https://github.com/muratcanozdemir"

# (path of the Pages site, screenshot, title, one line, tile class)
TOOLS = [
    ("lattice", "lattice", "lattice", "Semantic dataframe operations over Polars, as a library.", "tile--lead"),
    ("Terraform-visualizer", "terraform-visualizer", "Terraform State Visualizer", "State, diffs and plans, viewed in your browser.", "tile--side"),
    ("cert-checker", "cert-checker", "cert-checker", "Finds TLS hosts affected by Chrome\u2019s planned distrust of P-256 CA keys.", ""),
    ("grease", "grease", "grease", "Drafts outreach emails from a job posting. You send them.", ""),
    ("notecast-py", "notecast-py", "notecast", "Turns a folder of notes into a knowledge graph with a local model.", ""),
]
# Text rows under the Tools tiles
MORE_TOOLS = [
    (f"{GITHUB}/terraform-provider-sonarqube", "terraform-provider-sonarqube", "Manages SonarQube projects, quality gates, permissions and more with Terraform."),
    (f"{GITHUB}/sonarqube-go-client", "sonarqube-go-client", "A Go client and CLI for the SonarQube Server web APIs."),
    (f"{GITHUB}/sonar-shell-ci-plugin", "sonar-shell-ci-plugin", "SonarQube rules for shell scripts and CI pipelines, built on ShellCheck."),
    (f"{GITHUB}/anypoint-go-client", "anypoint-go-client", "A Go library and single-binary CLI for the MuleSoft Anypoint Platform."),
    (f"{GITHUB}/s3-vectors-at-home", "s3-vectors-at-home", "A self-hosted vector store on MinIO and FAISS that speaks the Amazon S3 Vectors API."),
    (f"{BASE}/pr-drift/", "pr-drift", "Scores how far a pull request departs from a repository\u2019s history, using compression."),
    (f"{GITHUB}/codegraph-lsp", "codegraph-lsp", "Network analysis of a codebase, built from language server output."),
    (f"{BASE}/morpha/", "morpha", "Mathematical morphology and component trees for images, in Python with Rust hot loops."),
]
BOOKS = [
    ("data_structures", "data-structures", "Data Structures", "Data structures and distributed-systems algorithms, with systems built from them."),
    ("pythonings", "pythonings", "pythonings", "Rustlings-style exercises for advanced Python."),
    ("Python-Data-Science", "python-data-science", "Python Data Science", "Machine-learning projects from 2019, revised for current libraries."),
    ("white-hacker-tools", "white-hacker-tools", "ops://cheatsheets", "Command references for security, infrastructure and platform work."),
    ("waveguide", "waveguide", "waveguide", "Signals and wireless communications, as a book with demos that run in your browser."),
]
# Text rows: (link, title, one line)
BIO = [
    (f"{GITHUB}/assay", "assay", "Tests whether a pre-trained biological model beats a tuned baseline on identical splits."),
    (f"{GITHUB}/somabench", "somabench", "How two somatic variant callers degrade as tumour purity and depth fall. Early, research use only."),
    (f"{BASE}/nf-doctor/", "nf-doctor", "Checks a Slurm site before a Nextflow run, and explains failures after one."),
    (f"{GITHUB}/advanced-nn", "advanced-nn", "Feed-forward and attention layers as one similarity-weighted memory read."),
    (f"{GITHUB}/mlops-demo", "mlops-demo", "A local, closed MLOps loop with DVC, Nextflow, MLflow and Grafana."),
]
SECURITY = [
    (f"{BASE}/agent-security-architecture/ciso-summary/", "CISO summary", "AI agents in a fictional regulated lab company: decisions, risks and trade-offs on one page."),
    (f"{BASE}/agent-security-architecture/", "Agent security architecture", "Reference architecture, control mapping, risk assessment and roadmap. Study work."),
    (f"{GITHUB}/gated", "gated", "Scans packages as they are installed and blocks those that break policy."),
]
OTHER = [
    (f"{BASE}/claude-code-reality-check/", "Claude Code reality check", "Do popular Claude Code tips contradict each other? A Lean 4 check with an interactive dashboard."),
    (f"{BASE}/chess-endgames/", "chess-endgames", "How strong players scored in endgames, next to what the tablebase says."),
    (f"{BASE}/RSA/", "RSA padding demo", "Textbook RSA repeats itself and forges a signature; OAEP beside it. Rust, run in your browser."),
    (f"{BASE}/no-sacred-cows/", "No sacred cows", "Philosophical arguments taken apart in Lean 4."),
    (f"{BASE}/culinaria/", "Culinaria", "What sets cuisines apart, as a family tree built from their ingredients."),
    (f"{GITHUB}/webapp-govsc", "webapp-govsc", "One SQLite-backed web app served from C, Go and CGI, benchmarked."),
]


def shot(image, eager=False):
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    return f'<img class="shot" src="images/{image}.webp" width="1280" height="800" alt="" {load}>'


def tile(path, image, title, line, extra="", eager=False):
    return f'''        <li class="tile {extra}">
          {shot(image, eager)}
          <h3><a href="{BASE}/{path}/">{escape(title)}</a></h3>
          <p class="tile__line">{escape(line)}</p>
        </li>'''


def rows(items):
    return "\n".join(
        f'''          <li class="row">
            <h3><a href="{url}">{escape(title)}</a></h3>
            <p class="tile__line">{escape(line)}</p>
          </li>'''
        for url, title, line in items
    )


tools = "\n".join(tile(*t) for t in TOOLS)
books = "\n".join(tile(*b) for b in BOOKS)
bio = rows(BIO)
other = rows(OTHER)
security = rows(SECURITY)
more_tools = rows(MORE_TOOLS)

page = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Murat Can Ozdemir: bioinformatics, security and infrastructure</title>
  <meta name="description" content="Bioinformatics, security architecture, infrastructure and software work by Murat Can Ozdemir.">
  <meta property="og:title" content="Murat Can Ozdemir">
  <meta property="og:description" content="Bioinformatics, security architecture, infrastructure and software work.">
  <meta property="og:url" content="{BASE}/">
  <link rel="canonical" href="{BASE}/">
  <link rel="icon" href="favicon.svg" type="image/svg+xml">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <a class="skip" href="#main">Skip to content</a>
  <header class="top">
    <nav class="pill" aria-label="Site">
      <a class="pill__name" href="./">Murat Can Ozdemir</a>
      <a class="pill__jump" href="#security">Security</a>
      <a class="pill__jump" href="#bio">Bioinformatics</a>
      <a class="pill__jump" href="#tools">Tools</a>
      <a class="pill__jump" href="#books">Books</a>
      <a href="{GITHUB}">GitHub</a>
    </nav>
  </header>

  <main id="main">
    <section class="hero">
      <div class="container hero__in">
        <h1>Bioinformatics, security and infrastructure</h1>
        <p class="lead">Architecture studies, benchmarks, pipeline tools and software by Murat Can Ozdemir.</p>
        <p class="hero__actions">
          <a class="key key--primary" href="#security">See the work</a>
          <a class="key" href="{GITHUB}">GitHub profile</a>
        </p>
      </div>
    </section>

    <section class="section section--first" id="security" aria-labelledby="security-h">
      <div class="container">
        <h2 id="security-h">Security and architecture</h2>
        <ul class="rows">
{security}
        </ul>
      </div>
    </section>

    <section class="section" id="bio" aria-labelledby="bio-h">
      <div class="container">
        <h2 id="bio-h">Bioinformatics</h2>
        <div class="split">
          <figure class="showcase">
            <a href="{BASE}/cell-sift/"><img class="figure-plot" src="images/cell-sift.webp" width="1104" height="1152" alt="Map of single cells as a neural network sees them: cells carrying a pair of proteins form separate islands, with many three-protein cells scattered between"></a>
            <figcaption>
              <h3><a href="{BASE}/cell-sift/">cell-sift</a></h3>
              <p>Which flow cytometry barcodes stay distinct, and which get confused. Exploratory, on public data.</p>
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
        <h2 id="books-h">Books and references</h2>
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
    </section>
  </main>

  <footer class="foot">
    <div class="container">
      <p class="foot__name">Murat Can Ozdemir</p>
      <p class="foot__links"><a href="{GITHUB}">GitHub</a> <a href="{GITHUB}?tab=repositories">All repositories</a></p>
    </div>
  </footer>
</body>
</html>
'''
Path(__file__).with_name("index.html").write_text(page, encoding="utf-8")
