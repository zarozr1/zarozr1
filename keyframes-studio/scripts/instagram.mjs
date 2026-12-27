#!/usr/bin/env node
// Publishes finished reels to Instagram and ranks the ones already posted.
//
//   npm run post <slug>                    preview only, nothing is sent
//   npm run post <slug> -- --confirm       publish as a trial reel (non-followers first)
//   npm run post <slug> -- --confirm --public        publish to everyone
//   npm run post <slug> -- --confirm --auto-graduate trial reel; Instagram may share it
//                                                    with followers if it does well
//   npm run learn                          rank posted reels -> data/insights.json
//
// The caption is read from src/videos/<slug>/caption.txt.
import { execFileSync } from "node:child_process";
import { existsSync, mkdirSync, readFileSync, statSync, writeFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { loadEnv } from "./env.mjs";

const root = process.env.STUDIO_ROOT || join(dirname(fileURLToPath(import.meta.url)), "..");
const MATURE_DAYS = 3; // younger reels are still collecting views
const MIN_SAMPLE = 6; // fewer mature reels than this is not evidence of a pattern
const METRICS = ["views", "reach", "likes", "comments", "saved", "shares", "ig_reels_avg_watch_time"];

const readJson = (file, fallback) =>
  existsSync(file) ? JSON.parse(readFileSync(file, "utf8")) : fallback;
const writeJson = (file, value) => {
  mkdirSync(dirname(file), { recursive: true });
  writeFileSync(file, JSON.stringify(value, null, 2) + "\n");
};

class ApiError extends Error {}

function client() {
  const token = process.env.IG_ACCESS_TOKEN;
  const user = process.env.IG_USER_ID;
  if (!token || !user) throw new Error("Set IG_ACCESS_TOKEN and IG_USER_ID in .env (see .env.example).");
  // Uploading a local file only works through Facebook Login, hence this host:
  // developers.facebook.com/documentation/instagram-platform/content-publishing
  const base = process.env.IG_API_BASE || "https://graph.facebook.com/v27.0";
  const call = async (url, init = {}) => {
    const res = await fetch(url, init);
    const text = await res.text();
    let body;
    try {
      body = JSON.parse(text);
    } catch {
      throw new ApiError(`Instagram returned HTTP ${res.status} with a non-JSON body`);
    }
    if (!res.ok || body.error || body.debug_info) {
      const e = body.error ?? body.debug_info ?? {};
      throw new ApiError(`Instagram HTTP ${res.status}: ${e.message ?? text.slice(0, 200)}`);
    }
    return body;
  };
  const auth = { Authorization: `Bearer ${token}` };
  return {
    user,
    get: (path, params = {}) => call(`${base}/${path}?${new URLSearchParams(params)}`, { headers: auth }),
    post: (path, params) =>
      call(`${base}/${path}`, { method: "POST", headers: auth, body: new URLSearchParams(params) }),
    upload: (uri, bytes) => {
      // The upload address comes from the API; only ever send the token to Meta.
      const { protocol, hostname } = new URL(uri);
      const isMeta = protocol === "https:" && /(^|\.)(facebook|instagram)\.com$/.test(hostname);
      if (!isMeta && !process.env.IG_API_BASE) throw new Error(`Unexpected upload host ${hostname}`);
      return call(uri, {
        method: "POST",
        headers: { Authorization: `OAuth ${token}`, offset: "0", file_size: String(bytes.length) },
        body: bytes,
      });
    },
  };
}

// ---------------------------------------------------------------- post

async function post(args) {
  const known = new Set(["--confirm", "--public", "--auto-graduate", "--again"]);
  const flags = new Set(args.filter((a) => a.startsWith("--")));
  for (const f of flags) if (!known.has(f)) throw new Error(`Unknown option ${f}`);
  if (flags.has("--public") && flags.has("--auto-graduate")) {
    throw new Error("--auto-graduate only applies to trial reels; drop --public.");
  }
  const slug = args.find((a) => !a.startsWith("--"));
  if (!slug || !/^[a-z][a-z0-9-]*$/.test(slug)) throw new Error("Usage: npm run post <slug> [-- --confirm]");

  const video = join(root, "out", `${slug}.mp4`);
  const captionFile = join(root, "src/videos", slug, "caption.txt");
  if (!existsSync(video)) throw new Error(`Missing ${video}. Run: npm run review ${slug}`);
  if (!existsSync(captionFile)) throw new Error(`Missing ${captionFile}. Write the caption there first.`);
  const caption = readFileSync(captionFile, "utf8").trim();
  if (!caption) throw new Error("caption.txt is empty.");
  if (caption.length > 2200) throw new Error(`Caption is ${caption.length} characters; Instagram allows 2200.`);
  const tags = caption.match(/#[\p{L}\p{N}_]+/gu)?.length ?? 0;
  if (tags > 30) throw new Error(`Caption has ${tags} hashtags; Instagram allows 30.`);

  const streams = execFileSync("ffprobe", [
    "-v", "error", "-show_entries", "stream=codec_type", "-of", "csv=p=0", video,
  ]).toString();
  if (!streams.includes("audio")) throw new Error("The video has no audio track. Run npm run voice first.");

  const logFile = join(root, "data/posts.json");
  const log = readJson(logFile, []);
  const earlier = log.find((p) => p.slug === slug);
  if (earlier && !flags.has("--again")) {
    throw new Error(`${slug} was already sent on ${earlier.postedAt} (media ${earlier.mediaId ?? "unconfirmed"}). Use --again to repeat.`);
  }

  const audience = flags.has("--public") ? "everyone" : "trial (non-followers)";
  const size = statSync(video).size;
  console.log(`Video:    out/${slug}.mp4 (${(size / 1e6).toFixed(1)} MB)\nAudience: ${audience}\nCaption:\n${caption}\n`);
  if (!flags.has("--confirm")) {
    console.log("Preview only. Nothing was sent. Add -- --confirm to publish.");
    return;
  }

  const ig = client();
  const params = { media_type: "REELS", upload_type: "resumable", caption };
  if (!flags.has("--public")) {
    params.trial_params = JSON.stringify({
      graduation_strategy: flags.has("--auto-graduate") ? "SS_PERFORMANCE" : "MANUAL",
    });
  }
  const container = await ig.post(`${ig.user}/media`, params);
  if (!container.uri) throw new Error("Instagram did not return an upload address.");
  await ig.upload(container.uri, readFileSync(video));
  await waitUntilReady(ig, container.id);

  // Logged before publishing: if the reply is lost, a rerun must not post twice.
  const entry = { slug, mediaId: null, audience, postedAt: new Date().toISOString() };
  log.push(entry);
  writeJson(logFile, log);
  try {
    entry.mediaId = (await ig.post(`${ig.user}/media_publish`, { creation_id: container.id })).id;
  } catch (err) {
    if (err instanceof ApiError) {
      throw new Error(`${err.message}\nCheck the Instagram app before using --again; the reel may be live.`);
    }
    throw err;
  }
  writeJson(logFile, log);
  console.log(`Published to ${audience}. Media id ${entry.mediaId}`);
}

async function waitUntilReady(ig, id) {
  // Meta asks for at most one check a minute, for up to five minutes.
  const pollMs = Number(process.env.IG_POLL_MS || 60_000);
  for (let i = 0; i < 6; i++) {
    if (i > 0) await new Promise((r) => setTimeout(r, pollMs));
    const { status_code, status } = await ig.get(id, { fields: "status_code,status" });
    if (status_code === "FINISHED") return;
    if (status_code === "ERROR" || status_code === "EXPIRED") {
      throw new Error(`Instagram could not process the video: ${status ?? status_code}`);
    }
  }
  throw new Error("Instagram is still processing the video. Nothing was published.");
}

// --------------------------------------------------------------- learn

async function learn() {
  const ig = client();
  const media = [];
  let after;
  do {
    const page = await ig.get(`${ig.user}/media`, {
      fields: "id,caption,media_product_type,timestamp,permalink",
      limit: "50",
      ...(after ? { after } : {}),
    });
    media.push(...page.data);
    after = page.paging?.next ? page.paging.cursors?.after : undefined;
  } while (after && media.length < 500);

  const slugs = new Map(readJson(join(root, "data/posts.json"), []).map((p) => [p.mediaId, p.slug]));
  const reels = [];
  for (const m of media.filter((x) => x.media_product_type === "REELS")) {
    try {
      reels.push({
        id: m.id,
        slug: slugs.get(m.id) ?? null,
        permalink: m.permalink,
        postedAt: m.timestamp,
        caption: (m.caption ?? "").slice(0, 200),
        ...(await insights(ig, m.id)),
      });
    } catch (err) {
      if (!(err instanceof ApiError)) throw err;
      console.log(`  WARN skipped ${m.permalink ?? m.id}: ${err.message}`);
    }
  }

  const result = rank(reels);
  writeJson(join(root, "data/insights.json"), { fetchedAt: new Date().toISOString(), ...result });
  console.log(`${reels.length} reels, ${result.ranked.length} old enough to rank (${MATURE_DAYS}+ days).`);
  result.ranked.forEach((r, i) =>
    console.log(
      `${String(i + 1).padStart(3)}. ${r.score.toFixed(2)}  views ${r.views}  skip ${r.skipRate ?? "n/a"}  ` +
        `comments ${r.comments ?? "n/a"}  ${r.slug ?? r.caption.split("\n")[0].slice(0, 50)}`,
    ),
  );
  if (!result.enoughData) console.log(`Fewer than ${MIN_SAMPLE} ranked reels: treat this as a hint, not a pattern.`);
}

async function insights(ig, id) {
  const fetchMetrics = async (names) =>
    Object.fromEntries(
      (await ig.get(`${id}/insights`, { metric: names.join(",") })).data.map((d) => [d.name, d.values?.[0]?.value ?? null]),
    );
  const base = await fetchMetrics(METRICS);
  let skipRate = null;
  try {
    skipRate = (await fetchMetrics(["reels_skip_rate"])).reels_skip_rate ?? null;
  } catch (err) {
    if (!(err instanceof ApiError)) throw err; // older reels may not have it
  }
  return { ...base, skipRate };
}

// Score 0-1 from each reel's position among the others: views 50%, low skip
// rate 30%, comments per view 20%. A missing skip rate is left out, not guessed.
export function rank(reels, now = Date.now()) {
  const mature = reels.filter((r) => now - Date.parse(r.postedAt) >= MATURE_DAYS * 864e5 && r.views != null);
  const signals = [
    { weight: 0.5, of: (r) => r.views },
    { weight: 0.3, of: (r) => (r.skipRate == null ? null : -r.skipRate) },
    { weight: 0.2, of: (r) => (r.comments == null ? null : r.comments / Math.max(1, r.views)) },
  ].map((s) => ({ ...s, all: mature.map(s.of).filter((v) => v != null) }));

  const percentile = (v, all) => {
    if (all.length < 2) return 0.5;
    const below = all.filter((x) => x < v).length;
    const ties = all.filter((x) => x === v).length - 1;
    return (below + ties / 2) / (all.length - 1);
  };
  const ranked = mature
    .map((r) => {
      const used = signals.filter((s) => s.of(r) != null);
      const total = used.reduce((sum, s) => sum + s.weight, 0);
      return { ...r, score: used.reduce((sum, s) => sum + s.weight * percentile(s.of(r), s.all), 0) / total };
    })
    .sort((a, b) => b.score - a.score);
  return {
    enoughData: ranked.length >= MIN_SAMPLE,
    ranked,
    tooNew: reels.filter((r) => !mature.includes(r)),
  };
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? "").href) {
  loadEnv(join(root, ".env"));
  const [command, ...args] = process.argv.slice(2);
  const run = { post, learn }[command];
  try {
    if (!run) throw new Error("Usage: npm run post <slug> | npm run learn");
    await run(args);
  } catch (err) {
    console.error(err.message);
    process.exit(1);
  }
}
