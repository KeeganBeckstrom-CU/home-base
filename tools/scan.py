"""Opens every app at phone size and checks it is fit to share.
  python3 tools/scan.py <folder of cloned repos> <out.json>
Clone each repo in tools/apps.json into that folder first (folder name = repo name)."""
import sys, os, re, json, threading, http.server, functools, urllib.parse as U
from playwright.sync_api import sync_playwright
root, outp = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
apps = json.load(open(os.path.dirname(os.path.abspath(__file__)) + "/apps.json"))
PEOPLE = {"basepaths","basepaths-next","beer","lifting","pdps","wln","juco-hub","slab-book","salary","parlay","timlin"}
class H(http.server.SimpleHTTPRequestHandler):
    def __init__(s, *a, **k): super().__init__(*a, directory=root, **k)
    def log_message(s, *a): pass
S = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H); port = S.server_address[1]
threading.Thread(target=S.serve_forever, daemon=True).start(); B = f"http://127.0.0.1:{port}/"; res = {}
def code(d):
    for p, ds, fs in os.walk(d):
        ds[:] = [x for x in ds if x not in (".git", "node_modules", "vendor", "test", "pipeline", "tools")]
        for f in fs:
            q = os.path.join(p, f)
            if f.endswith((".html", ".js")) and "min.js" not in f and "supabase" not in f and os.path.getsize(q) < 6e6: yield q, open(q, errors="ignore").read()
with sync_playwright() as p:
    b = p.chromium.launch()
    for a in apps:
        if a.get("private"): continue
        base = f"{a['repo']}/{a.get('path','')}".rstrip("/"); d = f"{root}/{base}"
        if not os.path.isdir(d): res[a["id"]] = {"error": "not cloned"}; continue
        page = a.get("page", ""); f = f"{d}/{page}"; f = f + "/index.html" if os.path.isdir(f) or not page else f
        h = open(f, errors="ignore").read(); front = open(d + "/index.html", errors="ignore").read(); allh = h + front; src = list(code(d)); C = []
        ck = lambda k, t, ok, more="": C.append({"k": k, "t": t, "ok": bool(ok), "more": more})
        g = b.new_context(viewport={"width": 390, "height": 844}).new_page(); E = []; N = []
        g.on("pageerror", lambda e: E.append(str(e)[:120])); g.on("response", lambda r: N.append(r.url.split(str(port))[-1]) if r.status == 404 and B in r.url else None)
        g.route("**/*", lambda q: q.continue_() if B in q.request.url or q.request.url.startswith(("data:", "blob:")) else q.abort())
        try:
            g.goto(B + U.quote(base + "/" + page), timeout=30000); g.wait_for_timeout(2500)
            i = g.evaluate("""()=>({over:document.documentElement.scrollWidth-innerWidth,small:[...document.querySelectorAll('button,a')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&r.height&&r.height<32}).length})""")
        except Exception as x: i = {"over": 0, "small": 0}; E.append(str(x)[:120])
        g.context.close()
        ck("opens", "Opens with no errors", not E, E[0] if E else ""); ck("files", "No missing files", not N, ", ".join(sorted(set(N))[:3]))
        ck("fits", "Fits a phone screen", i["over"] <= 1, f"{i['over']}px too wide" if i["over"] > 1 else "")
        ck("taps", "Buttons are big enough to tap", i["small"] < 6, f"{i['small']} small links on the first screen" if i["small"] >= 6 else "")
        ph = [f"{os.path.relpath(q, d)}" for q, s in src if re.search(r"\[SUPPORT EMAIL\]|\[YOUR [A-Z]|lorem ipsum", s, re.I)]; cs = [q for q, s in src if re.search(r">\s*Coming soon|'Coming soon'", s)]
        ck("done", "No unfinished text", not ph and not cs, ("Blank spot left in " + ", ".join(ph[:3])) if ph else ("Still says Coming soon" if cs else ""))
        pop = sum(len(re.findall(r"(?<![\w.])(?:confirm|alert)\((?=[`'\"\w])", s)) for q, s in src if "function confirm" not in s)
        ck("popups", "No plain browser pop-ups", pop == 0, f"{pop} pop-ups" if pop else "")
        ck("icon", "Has a home-screen icon and name", "apple-touch-icon" in allh and "manifest" in allh)
        ck("preview", "Shows a picture when you text the link", "og:image" in allh); ck("desc", "Has a short description", 'name="description"' in allh)
        if a["id"] in PEOPLE: ck("privacy", "Has a privacy page", any("privacy" in q.lower() for q, _ in src))
        res[a["id"]] = {"checks": C}; print(a["id"], sum(c["ok"] for c in C), "/", len(C), [(c["k"], c["more"]) for c in C if not c["ok"]])
    b.close()
json.dump(res, open(outp, "w"))
