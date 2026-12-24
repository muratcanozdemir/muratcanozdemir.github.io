/* Topic filters for the list of all projects. Without this script every project shows and there are no buttons. */
(() => {
  const main = document.getElementById("main");
  const entries = [...main.querySelectorAll(".tile, .row, .showcase")];
  const topicsOf = (el) => [...el.querySelectorAll(".tags li")].map((li) => li.textContent);
  const topics = [...new Set(entries.flatMap(topicsOf))].sort();
  if (!topics.length) return;

  const chosen = new Set();
  const bar = document.createElement("div");
  bar.className = "filters container";
  bar.setAttribute("role", "group");
  bar.setAttribute("aria-label", "Filter by topic");
  const status = document.createElement("p");
  status.setAttribute("role", "status");

  const button = (label, press) => {
    const b = Object.assign(document.createElement("button"), { type: "button", textContent: label });
    b.addEventListener("click", () => { press(); show(); });
    bar.append(b);
    return b;
  };
  const all = button("All", () => chosen.clear());
  const buttons = topics.map((t) => [t, button(t, () => (chosen.delete(t) || chosen.add(t)))]);
  bar.append(status);

  // A project shows if it has any of the chosen topics; a section shows if any of its projects does.
  function show() {
    let count = 0;
    for (const el of entries) {
      el.hidden = chosen.size > 0 && !topicsOf(el).some((t) => chosen.has(t));
      if (!el.hidden && chosen.size) count++;
    }
    for (const section of main.querySelectorAll(".section")) {
      const inside = entries.filter((el) => section.contains(el));
      section.hidden = inside.length > 0 && inside.every((el) => el.hidden);
    }
    main.classList.toggle("filtering", chosen.size > 0);
    all.setAttribute("aria-pressed", String(!chosen.size));
    for (const [t, b] of buttons) b.setAttribute("aria-pressed", String(chosen.has(t)));
    status.textContent = chosen.size ? `${count} ${count === 1 ? "project" : "projects"}` : "";
  }

  main.querySelector(".section").after(bar);
  show();
})();
