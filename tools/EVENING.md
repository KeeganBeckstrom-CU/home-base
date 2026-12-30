# Evening look-ahead (daily)

This repo is public. Calendar items go only inside `data/cal.lock.json`, never in a commit message.

1. With Google Calendar, list events from today through 40 days out on: kbeckstrom@cleary.edu, keeganbeckstrom@gmail.com, "Cleary Baseball 2026-27'" and "Baseball Recruiting Calendar". Follow every page of results. Skip cancelled ones and exact repeats (same title and start).
2. Write `cal.json` outside the repo:
   `{"at": "<ISO time now with offset>", "to": "<last day covered, YYYY-MM-DD>", "events": [{"t": "title", "s": "YYYY-MM-DDTHH:MM", "e": "YYYY-MM-DDTHH:MM", "all": false, "loc": "place name only", "c": "BigDawgz|Cleary|Yours"}]}`
   Times are Michigan local, no offset. All-day events use plain dates with `"all": true`, and `e` is the day after the last day. `c`: BigDawgz if the title starts with BD or names BigDawgz or KVBSA; Cleary for the two shared calendars and anything else for Cleary; Yours for the rest. Sort by start.
3. `python3 tools/lock.py cal.json data/cal.lock.json`, commit only that file as "Calendar", pull --rebase, push to main.
4. If a calendar can't be read, don't replace the file. Say so.
