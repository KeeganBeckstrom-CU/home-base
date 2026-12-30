# App checkup (Monday, Wednesday, Friday)

This repo is public. Never commit or put in a commit message: findings, security problems, calendar items or notes. They go only inside `data/audit.lock.json`.

1. Clone each repo in `tools/apps.json` into one folder, named exactly as `repo`, with `git clone --shallow-since="40 days ago"`. Public ones need no access. For `card-desk`, attach it with add_repo (read) first.
2. `python3 tools/scan.py <folder> scan.json` opens every app at phone size and runs the checks.
3. `INCLUDE_PRIVATE=1 python3 tools/stats.py pstats.json` counts edits in private repos. Skip it if card-desk could not be attached.
4. Read what changed in each repo since the last checkup, then look for: bugs the changes brought in, unfinished or placeholder text, data that has gone stale, anything a new user would trip on, private or kids' information that isn't protected, and what is still missing before it could be shared. Confirm each one in the code before you write it down. If you can't confirm it, leave it out.
5. Write `audit.json` outside the repo:
   `{"at": "<ISO time now with offset>", "note": "<one plain sentence on what changed since last time>", "apps": {"<app id>": {"checks": <that app's checks from scan.json, or []>, "finds": [{"id": "short-slug", "sev": "fix|soon|idea", "t": "headline", "why": "one sentence", "fix": "one sentence", "top": false}]}}, "priv": <pstats.json apps, or {}>}`
   - Every app id must be present. Keep the same `id` for a finding that is still true. Drop it once it's fixed.
   - `fix` = would hurt him or a user if shared today. `soon` = someone will notice. `idea` = optional. `top` is only for private information that's exposed.
   - Plain words, short sentences, no code terms. At most 4 per app.
6. `python3 tools/lock.py audit.json data/audit.lock.json`, commit only that file as "Checkup", pull --rebase, push to main.
7. Don't change any app. Keegan decides what gets fixed.
