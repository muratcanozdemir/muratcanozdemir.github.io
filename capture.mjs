// usage: node capture.mjs <out-dir> [name]   Screenshots each project site (or one) at 1280x800 as WebP.
// An entry with a selector list is cropped to those elements instead.
// Entries under figures/ are drawn from local files at their own size, doubled for sharpness.
import { spawn } from "node:child_process";
import { mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
const [out, only] = process.argv.slice(2);
const sites = [...["lattice", "cert-checker", "grease", "notecast-py", "gated", "assay", "s3-vectors", "sonarqube", "door-security", "door-software", "anypoint"].map((n) => [`figures/${n}.html`, n, "true", null, [640, 400]]),
  ["figures/security.html", "security", "true", null, [552, 576]],
  ["data_structures", "data-structures"], ["beyond-coverage"], ["pythonings"],
  ["Python-Data-Science", "python-data-science"], ["white-hacker-tools"], ["waveguide"], ["underkube"], ["first-watch"], ["continuum"], ["signalforge"],
  ["morpha/demos/watershed", "morpha", "[...document.images].length === 2 && [...document.images].every((i) => i.complete && i.naturalWidth)", ["[data-demo] figure:nth-of-type(1)", "[data-demo] figure:nth-of-type(2)"]],
  ["cell-sift", "cell-sift", "document.querySelector('#map')?.width > 300 && !!document.querySelector('#mapKey span')", ["#mapKey span", "#map"]]];
const profile = mkdtempSync(join(tmpdir(), "shots-"));
const chrome = spawn("google-chrome", ["--headless=new", "--disable-gpu", "--hide-scrollbars", "--remote-debugging-port=0", "--user-data-dir=" + profile, "about:blank"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let port;
for (let i = 0; i < 100 && !port; i++) { await sleep(100); try { port = readFileSync(join(profile, "DevToolsActivePort"), "utf8").split("\n")[0]; } catch {} }
try {
  for (const [path, name = path, ready = "true", crop, size] of sites.filter(([p, n = p]) => !only || n === only)) {
    const target = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: "PUT" })).json();
    const ws = new WebSocket(target.webSocketDebuggerUrl);
    await new Promise((r) => (ws.onopen = r));
    let id = 0; const waiting = new Map();
    ws.onmessage = (e) => { const m = JSON.parse(e.data); waiting.get(m.id)?.(m.result); };
    const send = (method, params = {}) => new Promise((r) => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
    const js = async (expression) => (await send("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true }))?.result?.value;
    await send("Emulation.setDeviceMetricsOverride", { width: size?.[0] ?? 1280, height: size?.[1] ?? 800, deviceScaleFactor: size ? 2 : 1, mobile: false });
    await send("Page.navigate", { url: size ? new URL(path, import.meta.url).href : `https://muratcanozdemir.github.io/${path}/` });
    let ok = false;
    for (let i = 0; i < 240 && !ok; i++) { await sleep(500); ok = await js(`document.readyState === 'complete' && !!document.querySelector('body') && (${ready})`); }
    await js("document.fonts.ready.then(() => true)");
    await sleep(2500);
    const bar = await js("!!document.querySelector('.mco-bar, .home')");
    let area = {};
    if (crop) {
      // the box around the listed elements, in page coordinates, at 1.5 times the size for sharpness
      const clip = await js(`(() => { const r = ${JSON.stringify(crop)}.map((s) => document.querySelector(s).getBoundingClientRect());
        const x = Math.min(...r.map((q) => q.left)) - 8, y = Math.min(...r.map((q) => q.top)) - 6;
        return { x: x + scrollX, y: y + scrollY, width: Math.max(...r.map((q) => q.right)) + 8 - x, height: Math.max(...r.map((q) => q.bottom)) + 8 - y, scale: 1.5 }; })()`);
      area = { clip, captureBeyondViewport: true };
    }
    const shot = await send("Page.captureScreenshot", { format: "webp", quality: 82, ...area });
    writeFileSync(join(out, name + ".webp"), Buffer.from(shot.data, "base64"));
    console.log(name, "ready=" + ok, "bar=" + bar);
    ws.close();
    await fetch(`http://127.0.0.1:${port}/json/close/${target.id}`);
  }
} finally { chrome.kill(); }
