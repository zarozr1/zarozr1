// Runs the Instagram script against a local stand-in for the API. No real posts.
import assert from "node:assert/strict";
import { execFile, execFileSync } from "node:child_process";
import { existsSync, mkdirSync, mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { createServer } from "node:http";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { after, before, beforeEach, test } from "node:test";
import { fileURLToPath } from "node:url";
import { rank } from "./instagram.mjs";

const script = fileURLToPath(new URL("./instagram.mjs", import.meta.url));
let server, base, root, calls, failPublish;

before(async () => {
  server = createServer((req, res) => {
    const chunks = [];
    req.on("data", (c) => chunks.push(c));
    req.on("end", () => {
      const url = new URL(req.url, base);
      const body = Buffer.concat(chunks);
      calls.push({ method: req.method, path: url.pathname, query: url.searchParams, headers: req.headers, body });
      const send = (value, code = 200) => res.writeHead(code).end(JSON.stringify(value));
      const metric = url.searchParams.get("metric");
      if (req.method === "POST" && url.pathname === "/u1/media") return send({ id: "c1", uri: `${base}/upload/c1` });
      if (url.pathname === "/upload/c1") return send({ success: true });
      if (url.pathname === "/c1") {
        const polls = calls.filter((c) => c.path === "/c1").length;
        return send({ status_code: polls < 2 ? "IN_PROGRESS" : "FINISHED" });
      }
      if (url.pathname === "/u1/media_publish") {
        return failPublish ? send({ error: { message: "boom" } }, 500) : send({ id: "m1" });
      }
      if (url.pathname === "/u1/media") {
        const reel = (id) => ({ id, caption: id, media_product_type: "REELS", timestamp: "2026-01-01T00:00:00Z" });
        return url.searchParams.get("after")
          ? send({ data: [reel("m2")] })
          : send({
              data: [reel("m1"), { id: "photo", media_product_type: "FEED" }],
              paging: { next: "x", cursors: { after: "p2" } },
            });
      }
      if (metric === "reels_skip_rate" && url.pathname.startsWith("/m2")) return send({ error: { message: "n/a" } }, 400);
      if (metric) return send({ data: metric.split(",").map((name) => ({ name, values: [{ value: 10 }] })) });
      send({ error: { message: "unexpected" } }, 404);
    });
  });
  await new Promise((r) => server.listen(0, "127.0.0.1", r));
  base = `http://127.0.0.1:${server.address().port}`;
});
after(() => server.close());

beforeEach(() => {
  calls = [];
  failPublish = false;
  root = mkdtempSync(join(tmpdir(), "studio-"));
  mkdirSync(join(root, "out"));
  mkdirSync(join(root, "src/videos/demo"), { recursive: true });
  writeFileSync(join(root, "src/videos/demo/caption.txt"), "Hello #reels\n");
  execFileSync("ffmpeg", ["-v", "error", "-f", "lavfi", "-i", "color=s=108x192:d=0.5", "-f", "lavfi", "-i",
    "sine=d=0.5", "-shortest", join(root, "out/demo.mp4")]);
});

const run = (...args) =>
  new Promise((resolve) =>
    execFile(process.execPath, [script, ...args], {
      env: { PATH: process.env.PATH, STUDIO_ROOT: root, IG_API_BASE: base, IG_ACCESS_TOKEN: "t", IG_USER_ID: "u1", IG_POLL_MS: "5" },
    }, (err, stdout, stderr) => resolve({ code: err?.code ?? 0, out: stdout + stderr })),
  );

test("without --confirm nothing is sent", async () => {
  const r = await run("post", "demo");
  assert.equal(r.code, 0, r.out);
  assert.match(r.out, /Nothing was sent/);
  assert.equal(calls.length, 0);
});

test("confirmed post is a manual trial reel, and is not repeated", async () => {
  const r = await run("post", "demo", "--confirm");
  assert.equal(r.code, 0, r.out);
  const form = new URLSearchParams(calls[0].body.toString());
  assert.deepEqual(JSON.parse(form.get("trial_params")), { graduation_strategy: "MANUAL" });
  const upload = calls.find((c) => c.path === "/upload/c1");
  assert.deepEqual(upload.body, readFileSync(join(root, "out/demo.mp4")));
  assert.equal(upload.headers.file_size, String(upload.body.length));
  assert.equal(calls.at(-1).path, "/u1/media_publish");

  const count = calls.length;
  const again = await run("post", "demo", "--confirm");
  assert.equal(again.code, 1);
  assert.match(again.out, /already sent/);
  assert.equal(calls.length, count);
});

test("--public leaves out trial_params", async () => {
  await run("post", "demo", "--confirm", "--public");
  assert.equal(new URLSearchParams(calls[0].body.toString()).has("trial_params"), false);
});

test("a failed publish still blocks an accidental second post", async () => {
  failPublish = true;
  assert.equal((await run("post", "demo", "--confirm")).code, 1);
  assert.match((await run("post", "demo", "--confirm")).out, /already sent/);
});

test("learn reads every page, keeps reels only, tolerates a missing skip rate", async () => {
  const r = await run("learn");
  assert.equal(r.code, 0, r.out);
  const file = join(root, "data/insights.json");
  assert.ok(existsSync(file));
  const data = JSON.parse(readFileSync(file, "utf8"));
  assert.deepEqual(data.ranked.map((x) => x.id).sort(), ["m1", "m2"]);
  assert.equal(data.ranked.find((x) => x.id === "m2").skipRate, null);
  assert.equal(data.enoughData, false);
});

test("rank rewards views, low skips and comments, and holds back new reels", () => {
  const now = Date.parse("2026-02-01");
  const reel = (id, views, skipRate, comments, postedAt = "2026-01-01") => ({ id, views, skipRate, comments, postedAt });
  const r = rank([reel("bad", 100, 80, 0), reel("good", 1000, 20, 50), reel("new", 9999, 1, 99, "2026-01-31")], now);
  assert.deepEqual(r.ranked.map((x) => x.id), ["good", "bad"]);
  assert.equal(r.ranked[0].score, 1);
  assert.deepEqual(r.tooNew.map((x) => x.id), ["new"]);
});
