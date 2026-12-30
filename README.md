# Home Base

Keegan's private home base: https://keeganbeckstrom-cu.github.io/home-base/

The page is public but its contents are locked. It opens with an unlock code, once per device.

- `index.html`, `style.css`, `app.js`: the site. Plain files, no build step. After a change, raise `?v=` in `index.html`.
- `data/stats.json`: edit counts from public repos, refreshed by the "Count edits" action.
- `data/*.lock.json`: locked. `base` is the apps, goals and ideas. `audit` is the checkup. `cal` is the calendar.
- `keys/`: the public key locks files. The private key is wrapped with the unlock code, which is not stored here.
- `tools/lock.py` locks a file. `tools/scan.py` tests every app. `tools/CHECKUP.md` and `tools/EVENING.md` are the steps for the scheduled jobs.

Never commit unlocked calendar, checkup or app-note data. This repo is public.
