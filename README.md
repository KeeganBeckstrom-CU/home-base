# Home Base

Keegan's private home base: https://keeganbeckstrom-cu.github.io/home-base/

The page is public but its contents are locked. It opens with an unlock code, once per device.

- `index.html`, `style.css`, `app.js`: the site. Plain files, no build step. After a change, raise `?v=` in `index.html`.
- `data/stats.json`: edit counts from public repos, refreshed by the "Count edits" action.
- `data/*.lock.json`: locked. `base` is the apps, goals and ideas. `audit` is the checkup. `cal` is the calendar.
- `data/skills.lock.json`: locked. The Skills tab: a copy of Keegan's own Claude skills, `[{id, n: name, w: when to use, x: full SKILL.md, files: extra files that can't be pasted}]`. Skills he adds himself on the page save with his notes, not here.
- `library.js`, `library.css`, `fonts/`: the library inside the Skills tab: native feel (phone fixes), animations with working demos, fonts, design rules and tools. General reference, so it isn't locked. To add one, add a row to `LN`, `LM`, `LF`, `LW` or `LT` (an animation also needs a demo in `LD`).
- `review.js`: new ideas waiting in the Review tab, same shapes as the lists in `library.js`. Answers save with Keegan's notes as `rev` (`{"n:undo": "keep"}`, where n is native, m animation, w design rule, s skill). Kept ones show in their own section. Never reuse or rename an id. Add a new batch to the end of each list; new skills go in the `review` list of `learned.lock.json`.
- `fixlist.js`: the Fix list tab. Its contents are only in `data/fixes.lock.json` (locked), never in this file or a commit message. Check-offs save with Keegan's notes as `fx_<app id>`. Never reuse or rename a fix id.
- `data/learned.lock.json`: locked. Skills made from videos, and the video list: `{skills: [same shape as skills.lock.json], review: [skills waiting for a yes, same shape], videos: [{n, by, w: what it teaches, l: link, c: caution, go: [button, tab, card id]}]}`. Kept apart from `skills.lock.json` so a refresh of one can't wipe the other. It can't be read back without the unlock code, so for a new batch lock a second file and load it in `app.js`.
- On each device, Keegan's notes (`hb2`) and sync token (`hbTok2`) are stored locked with a key made from the private key. The unlocked key handle is kept in IndexedDB so the page opens without the code, so another page on the same web address could still use it. Only a separate web address closes that.
- `keys/`: the public key locks files. The private key is wrapped with the unlock code, which is not stored here.
- `tools/lock.py` locks a file. `tools/scan.py` tests every app. `tools/CHECKUP.md` and `tools/EVENING.md` are the steps for the scheduled jobs.

Never commit unlocked calendar, checkup or app-note data. This repo is public.
