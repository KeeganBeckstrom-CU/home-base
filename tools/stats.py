"""Counts edits for every app from git history. No API key needed. Usage: python3 tools/stats.py [out.json]
Merges and score/price bots are left out. Private repos are skipped (the checkup counts those)."""
import json, os, subprocess, sys, tempfile, datetime as D, urllib.request
OWNER = "https://github.com/KeeganBeckstrom-CU/"; SITE = "https://keeganbeckstrom-cu.github.io/"
here = os.path.dirname(os.path.abspath(__file__)); apps = json.load(open(here + "/apps.json"))
now = D.datetime.now(D.timezone.utc); since = (now - D.timedelta(days=36)).strftime("%Y-%m-%d")
run = lambda *a: subprocess.run(a, capture_output=True, text=True, timeout=400)
work = tempfile.mkdtemp(); got = {}; out = {"asOf": now.isoformat(timespec="seconds"), "apps": {}}
want_private = os.environ.get("INCLUDE_PRIVATE")
def up(u):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "home-base-check"}), timeout=25) as r: return r.status == 200
    except urllib.error.HTTPError as e: return True if e.code in (401, 403) else False
    except Exception: return None
for a in apps:
    if a.get("private") and not want_private: continue
    r = a["repo"]; d = f"{work}/{r}"
    if r not in got:
        c = run("git", "clone", "-q", "--bare", "--filter=blob:none", "--shallow-since=" + since, OWNER + r, d)
        if c.returncode: c = run("git", "clone", "-q", "--bare", "--filter=blob:none", "--depth=1", OWNER + r, d)
        got[r] = c.returncode == 0
    if not got[r]: out["apps"][a["id"]] = {"error": True}; continue
    q = ["git", "-C", d, "log", "--no-merges", "--perl-regexp", "--author=^(?!.*(bot|github-actions)).*$", "--since=" + since, "--format=%cI%x09%s"]
    if a.get("path"): q += ["--", a["path"]]
    L = [x.split("\t", 1) for x in run(*q).stdout.splitlines() if "\t" in x]
    ts = [D.datetime.fromisoformat(x[0]) for x in L]
    age = [(now - t).total_seconds() / 86400 for t in ts]
    if not L:
        q2 = [x for x in q if not x.startswith("--since")]; q2.insert(4, "-1"); L = [x.split("\t", 1) for x in run(*q2).stdout.splitlines() if "\t" in x]
    out["apps"][a["id"]] = {"week": sum(x < 7 for x in age), "month": sum(x < 30 for x in age),
        "days": [sum(i <= x < i + 1 for x in age) for i in range(27, -1, -1)],
        "last": L[0][0] if L else None, "recent": [{"d": t[:10], "m": m[:140]} for t, m in L[:6]],
        "up": up(a["url"] if a["url"].startswith("http") else SITE + a["url"]) if os.environ.get("CHECK_UP") else None}
if want_private: out = {"asOf": out["asOf"], "apps": {a["id"]: out["apps"][a["id"]] for a in apps if a.get("private")}}
json.dump(out, open(sys.argv[1] if len(sys.argv) > 1 else here + "/../data/stats.json", "w"), separators=(",", ":"))
print({k: (v.get("week"), v.get("month")) for k, v in out["apps"].items()})
