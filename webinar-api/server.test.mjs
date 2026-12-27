import test from "node:test";
import assert from "node:assert/strict";
import { spawn } from "node:child_process";
import { mkdtemp, rm } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { DatabaseSync } from "node:sqlite";
import { once } from "node:events";
import { createServer } from "node:net";

test("registration accepts one email, blocks unauthorized and duplicate records", async () => {
  const temp = await mkdtemp(join(tmpdir(), "webinar-test-"));
  const dbFile = join(temp, "test.sqlite3");
  const socket = createServer();
  socket.listen(0, "127.0.0.1"); await once(socket, "listening");
  const port = socket.address().port; await new Promise(resolve => socket.close(resolve));
  const proc = spawn(process.execPath, [new URL("./server.mjs", import.meta.url).pathname.replace(/^\/(?=[A-Za-z]:)/, "")], {
    env: {...process.env, PORT: String(port), WEBINAR_DB: dbFile, WEBINAR_ORIGINS:"https://www.yigitunlu.tr"},
    stdio: ["ignore", "pipe", "pipe"]
  });
  try {
    const base = "http://127.0.0.1:" + port;
    await new Promise((resolve, reject) => {
      const timer = setTimeout(() => reject(new Error("startup timeout")), 5000);
      proc.stdout.on("data", data => { if (String(data).includes("ready")) { clearTimeout(timer); resolve(); } });
      proc.on("exit", code => { clearTimeout(timer); reject(new Error("failed to start " + code)); });
    });
    const post = (data, origin="https://www.yigitunlu.tr") => fetch(base+"/api/webinar/register", {
      method:"POST", headers:{"Content-Type":"application/json", Origin:origin}, body:JSON.stringify(data)
    });
    assert.equal((await fetch(base+"/health")).status, 200);
    assert.equal((await post({email:"bad"})).status, 400);
    assert.equal((await post({email:"any@example.test"},"https://other.test")).status, 403);
    assert.equal((await post({email:"test@example.test",website:"spam"})).status, 400);
    assert.deepEqual(await (await post({email:"Test@Example.test"})).json(), {accepted:true});
    assert.deepEqual(await (await post({email:"test@example.test"})).json(), {accepted:true});
    assert.equal((await fetch(base+"/api/webinar/register")).status, 405);
    assert.equal((await fetch(base+"/registrations")).status, 404);
    const db = new DatabaseSync(dbFile, {readOnly:true});
    assert.deepEqual(db.prepare("SELECT email FROM registrations").all().map(row=>row.email), ["test@example.test"]);
    db.close();
  } finally { proc.kill(); await once(proc, "exit").catch(()=>{}); await rm(temp,{recursive:true,force:true}); }
});
