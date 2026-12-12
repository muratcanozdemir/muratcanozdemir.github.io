// usage: node capture.mjs <out-dir>   Screenshots each project site at 1280x800 as WebP.
import { spawn } from "node:child_process";
import { mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
const out = process.argv[2];
const sites = [["lattice"], ["Terraform-visualizer", "terraform-visualizer", "document.getElementById('status').textContent.startsWith('Choose')"],
  ["cert-checker"], ["grease"], ["notecast-py"], ["data_structures", "data-structures"], ["pythonings"],
  ["Python-Data-Science", "python-data-science"], ["white-hacker-tools"]];
const profile = mkdtempSync(join(tmpdir(), "shots-"));
const chrome = spawn("google-chrome", ["--headless=new", "--disable-gpu", "--hide-scrollbars", "--remote-debugging-port=0", "--user-data-dir=" + profile, "about:blank"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let port;
for (let i = 0; i < 100 && !port; i++) { await sleep(100); try { port = readFileSync(join(profile, "DevToolsActivePort"), "utf8").split("\n")[0]; } catch {} }
try {
  for (const [path, name = path, ready = "true"] of sites) {
    const target = await (await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: "PUT" })).json();
    const ws = new WebSocket(target.webSocketDebuggerUrl);
    await new Promise((r) => (ws.onopen = r));
    let id = 0; const waiting = new Map();
    ws.onmessage = (e) => { const m = JSON.parse(e.data); waiting.get(m.id)?.(m.result); };
    const send = (method, params = {}) => new Promise((r) => { waiting.set(++id, r); ws.send(JSON.stringify({ id, method, params })); });
    const js = async (expression) => (await send("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true }))?.result?.value;
    await send("Emulation.setDeviceMetricsOverride", { width: 1280, height: 800, deviceScaleFactor: 1, mobile: false });
    await send("Page.navigate", { url: `https://muratcanozdemir.github.io/${path}/` });
    let ok = false;
    for (let i = 0; i < 240 && !ok; i++) { await sleep(500); ok = await js(`document.readyState === 'complete' && !!document.querySelector('body') && (${ready})`); }
    await js("document.fonts.ready.then(() => true)");
    await sleep(2500);
    const bar = await js("!!document.querySelector('.mco-bar, .home')");
    const shot = await send("Page.captureScreenshot", { format: "webp", quality: 82 });
    writeFileSync(join(out, name + ".webp"), Buffer.from(shot.data, "base64"));
    console.log(name, "ready=" + ok, "bar=" + bar);
    ws.close();
    await fetch(`http://127.0.0.1:${port}/json/close/${target.id}`);
  }
} finally { chrome.kill(); }
