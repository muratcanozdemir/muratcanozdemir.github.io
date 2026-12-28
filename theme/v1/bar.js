/* Adds the shared site bar. Use: <script src="/theme/v1/bar.js" defer></script> and link bar.css. */
(() => {
  if (document.querySelector(".mco-bar")) return;
  const sections = [
    ["security/", "Security", ["agent-security-architecture", "cert-checker"]],
    ["bioinformatics/", "Bioinformatics", ["cell-sift", "nf-doctor"]],
    ["infrastructure/", "Infrastructure", ["Terraform-visualizer"]],
    ["software/", "Software", ["morpha"]],
    ["books/", "Books", ["data_structures", "beyond-coverage", "pythonings", "Python-Data-Science", "white-hacker-tools", "waveguide", "underkube", "first-watch", "continuum", "signalforge"]],
    ["projects/", "All projects", ["lattice", "grease", "notecast-py", "msc-thesis-demo"]],
  ];
  const site = location.pathname.split("/")[1];
  const link = (href, text) => Object.assign(document.createElement("a"), { href, textContent: text });
  const bar = document.createElement("nav");
  bar.className = "mco-bar";
  bar.setAttribute("aria-label", "All projects");
  const name = link("/", "Murat Can Ozdemir");
  name.className = "mco-bar__name";
  bar.append(name);
  for (const [id, label, sites] of sections) {
    const a = link("/" + id, label);
    if (sites.includes(site)) a.setAttribute("aria-current", "true");
    bar.append(a);
  }
  bar.append(link("https://github.com/muratcanozdemir", "GitHub"));
  // mdBook's sidebar is fixed to the left edge, so there the bar belongs inside the page column.
  (document.getElementById("mdbook-page-wrapper") || document.body).prepend(bar);
})();
