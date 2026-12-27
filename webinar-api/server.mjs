import http from "node:http";
import { DatabaseSync } from "node:sqlite";
import { mkdirSync } from "node:fs";
import { dirname, resolve } from "node:path";

const dbPath = resolve(process.env.WEBINAR_DB || "./data/registrations.sqlite3");
process.umask(0o077);
mkdirSync(dirname(dbPath), { recursive: true, mode: 0o700 });
const db = new DatabaseSync(dbPath);
db.exec("PRAGMA journal_mode = WAL; PRAGMA busy_timeout = 5000; CREATE TABLE IF NOT EXISTS registrations (email TEXT PRIMARY KEY, created_at TEXT NOT NULL) STRICT;");
const insert = db.prepare("INSERT INTO registrations (email, created_at) VALUES (?, ?) ON CONFLICT(email) DO NOTHING");
const origins = new Set((process.env.WEBINAR_ORIGINS || "https://www.yigitunlu.tr,https://yigitunlu.tr").split(",").map(s => s.trim()));
const rate = new Map();
let windowStart = Date.now();
let windowCount = 0;
function allowed(address) {
  const now = Date.now();
  if (now - windowStart >= 60000) { windowStart = now; windowCount = 0; rate.clear(); }
  const count = (rate.get(address) || 0) + 1;
  rate.set(address, count);
  return ++windowCount <= 120 && count <= 30;
}
const send = (res, status, obj) => {
  res.writeHead(status, { "Content-Type": "application/json; charset=utf-8", "Cache-Control": "no-store", "X-Content-Type-Options": "nosniff" });
  res.end(JSON.stringify(obj));
};
const server = http.createServer(async (req, res) => {
  if (req.method === "GET" && req.url === "/health") return send(res, 200, {status: "ok"});
  if (req.url !== "/api/webinar/register") return send(res, 404, {error: "not_found"});
  if (req.method !== "POST") return send(res, 405, {error: "method_not_allowed"});
  if (!origins.has(req.headers.origin)) return send(res, 403, {error: "origin_not_allowed"});
  if (!allowed(req.socket.remoteAddress)) return send(res, 429, {error: "try_later"});
  if (!String(req.headers["content-type"]).toLowerCase().startsWith("application/json")) return send(res, 415, {error: "invalid_content_type"});
  if (Number(req.headers["content-length"] || 0) > 2048) return send(res, 413, {error: "too_large"});
  try {
    let size = 0;
    const chunks = [];
    for await (const chunk of req) {
      size += chunk.length;
      if (size > 2048) { send(res, 413, {error: "too_large"}); return; }
      chunks.push(chunk);
    }
    const body = JSON.parse(Buffer.concat(chunks).toString("utf8"));
    const email = typeof body?.email === "string" ? body.email.trim().toLowerCase() : "";
    if (typeof body?.website === "string" && body.website) return send(res, 400, {error: "invalid_request"});
    if (email.length > 254 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || /[\u0000-\u001f\u007f]/.test(email)) return send(res, 400, {error: "invalid_email"});
    insert.run(email, new Date().toISOString());
    return send(res, 200, {accepted: true});
  } catch (error) {
    if (error instanceof SyntaxError) return send(res, 400, {error: "invalid_json"});
    console.error("Registration failed:", error.code || error.name);
    return send(res, 503, {error: "unavailable"});
  }
});
server.requestTimeout = 10000;
server.headersTimeout = 5000;
server.listen(Number(process.env.PORT || "8090"), process.env.HOST || "127.0.0.1", () => console.log("Webinar registration API ready"));
for (const signal of ["SIGINT", "SIGTERM"]) process.on(signal, () => server.close(() => { db.close(); process.exit(0); }));
