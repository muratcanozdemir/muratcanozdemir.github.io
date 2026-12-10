#!/usr/bin/env python3
"""Writes index.html from the project list below. Run: python3 build.py"""
from html import escape
from pathlib import Path

BASE = "https://muratcanozdemir.github.io"
GITHUB = "https://github.com/muratcanozdemir"

# (path of the Pages site, screenshot, title, one line, tile class)
TOOLS = [
    ("nf-doctor", "nf-doctor", "nf-doctor", "Checks a Slurm site before a Nextflow run, and explains failures after one.", "tile--lead"),
    ("Terraform-visualizer", "terraform-visualizer", "Terraform State Visualizer", "State, diffs and plans, viewed in your browser.", "tile--side"),
    ("cert-checker", "cert-checker", "cert-checker", "Finds TLS hosts affected by Chrome’s planned distrust of P-256 CA keys.", ""),
    ("lattice", "lattice", "lattice", "Semantic dataframe operations over Polars, as a library.", ""),
    ("grease", "grease", "grease", "Drafts outreach emails from a job posting. You send them.", ""),
    ("notecast-py", "notecast-py", "notecast", "Turns a folder of notes into a knowledge graph with a local model.", "tile--wide"),
]
BOOKS = [
    ("data_structures", "data-structures", "Data Structures", "Data structures and distributed-systems algorithms, with systems built from them."),
    ("pythonings", "pythonings", "pythonings", "Rustlings-style exercises for advanced Python."),
    ("Python-Data-Science", "python-data-science", "Python Data Science", "Machine-learning projects from 2019, revised for current libraries."),
    ("white-hacker-tools", "white-hacker-tools", "ops://cheatsheets", "Command references for security, infrastructure and platform work."),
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


tools = "\n".join(tile(*t, eager=(i == 0)) for i, t in enumerate(TOOLS))
books = "\n".join(tile(*b) for b in BOOKS)

page = f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Murat Can Ozdemir: tools, books and research</title>
  <meta name="description" content="Infrastructure, software and bioinformatics work by Murat Can Ozdemir.">
  <meta property="og:title" content="Murat Can Ozdemir">
  <meta property="og:description" content="Infrastructure, software and bioinformatics work.">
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
      <a class="pill__jump" href="#tools">Tools</a>
      <a class="pill__jump" href="#books">Books</a>
      <a class="pill__jump" href="#research">Research</a>
      <a href="{GITHUB}">GitHub</a>
    </nav>
  </header>

  <main id="main">
    <section class="hero">
      <div class="container hero__in">
        <h1>Tools, books and research</h1>
        <p class="lead">Infrastructure, software and bioinformatics work by Murat Can Ozdemir.</p>
        <p class="hero__actions">
          <a class="key key--primary" href="#tools">See the work</a>
          <a class="key" href="{GITHUB}">GitHub profile</a>
        </p>
      </div>
    </section>

    <section class="section section--first" id="tools" aria-labelledby="tools-h">
      <div class="container">
        <h2 id="tools-h">Tools</h2>
        <ul class="bento">
{tools}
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

    <section class="section" id="research" aria-labelledby="research-h">
      <div class="container">
        <h2 id="research-h">Research</h2>
        <figure class="showcase">
          <img class="shot shot--show" src="images/chess-endgames.webp" width="1280" height="800" alt="A chessboard showing a rook and pawn endgame beside its tablebase verdict" loading="lazy">
          <figcaption>
            <h3><a href="{BASE}/chess-endgames/">Endgame position classes</a></h3>
            <p>How players rated 2000 and up scored, next to what the tablebase says.</p>
          </figcaption>
        </figure>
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
