import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import test from "node:test";

const templateRoot = new URL("../", import.meta.url);

async function render() {
  const workerUrl = new URL("../dist/server/index.js", import.meta.url);
  workerUrl.searchParams.set("test", `${process.pid}-${Date.now()}`);
  const { default: worker } = await import(workerUrl.href);

  return worker.fetch(
    new Request("http://localhost/", { headers: { accept: "text/html" } }),
    { ASSETS: { fetch: async () => new Response("Not found", { status: 404 }) } },
    { waitUntil() {}, passThroughOnException() {} },
  );
}

test("server-renders the portfolio shell", async () => {
  const response = await render();
  assert.equal(response.status, 200);
  assert.match(response.headers.get("content-type") ?? "", /^text\/html\b/i);

  const html = await response.text();
  assert.match(html, /Nguyễn Tuấn Dũng \| Software Engineering Portfolio/i);
  assert.match(html, /Shoe E-commerce Platform/);
  assert.match(html, /DERMORA/);
  assert.match(html, /Life Skills Management/);
  assert.match(html, /ChainStoresSalesManagement/);
  assert.match(html, /ARROW/);
  assert.match(html, /Kì 4/);
  assert.match(html, /Kì 9/);
  assert.doesNotMatch(html, /<h[1-6][^>]*>(?:PRN232 Lab 2\.2|ManagerClinic|LibraryApi_4Layers|Herflow|NutriChek|StyleLoop|agone-paper-lite|AgoneTest|FuO)<\/h[1-6]>/i);
  assert.doesNotMatch(html, /placeholder|your-username|your\.email@example\.com|source\/demo/i);
});

test("static export is ready for GitHub Pages", async () => {
  const html = await readFile(new URL("../dist/client/index.html", import.meta.url), "utf8");
  assert.match(html, /DERMORA/);
  assert.match(html, /ChainStoresSalesManagement/);
  assert.match(html, /Shoe E-commerce Platform/);
  assert.match(html, /ARROW/);
  assert.match(html, /\/assets\//);
});

test("portfolio files keep the project shortlist", async () => {
  const [page, layout, css] = await Promise.all([
    readFile(new URL("../app/page.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/layout.tsx", import.meta.url), "utf8"),
    readFile(new URL("../app/globals.css", import.meta.url), "utf8"),
  ]);

  assert.match(page, /useState/);
  assert.match(page, /activeProject/);
  assert.match(page, /role="dialog"/);
  assert.match(page, /Escape/);
  assert.match(layout, /lang="vi"/);
  assert.match(layout, /Nguyễn Tuấn Dũng \| Software Engineering Portfolio/);
  assert.match(css, /\.projects-grid/);
  assert.match(css, /@media \(max-width:800px\)/);
  assert.match(css, /prefers/); // keeps this assertion intentionally broad for future accessibility styles
  assert.doesNotMatch(page, /codex-preview|SkeletonPreview|_sites-preview|placeholder|your-username|example\.com|source\/demo/i);
});

test("portfolio has no starter preview files", async () => {
  await assert.rejects(readFile(new URL("app/_sites-preview/SkeletonPreview.tsx", templateRoot)));
});
