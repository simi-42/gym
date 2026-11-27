# gym

Logs [GymRadar](https://budapestgym.com/gymradar/) occupancy for all 4% Fitness gyms every 15 minutes with GitHub Actions. LOTUS and ONLYGIRLS are highlighted.

**Dashboard:** https://simi-42.github.io/gym/ ([demo with made-up data](https://simi-42.github.io/gym/?demo))

- Right now: latest % per gym compared with the usual level for this weekday and hour.
- Weekly heatmap: average % by weekday (Mon first) and time of day, one per selected gym.
- Which one is emptier: difference heatmap when exactly two gyms are selected.
- Best times to go: quietest slots for chosen days and hours.
- Typical day: average curve for a weekday, with today's readings as dots.
- Filters: gyms, period (2/4/8 weeks, all), resolution (1 h, 30 min, 15 min). Saved in your browser.

## Files

- `data/occupancy.csv`: raw log, one row per 15-min slot. Columns: `time_utc, date, weekday, time`, then one column per gym (percent). Date and time are Budapest local. Empty = no fresh reading.
- `scrape.py`: fetcher (standard library only).
- `.github/workflows/scrape.yml`: runs at :05, :20, :35, :50 (5 min after each radar refresh).
- `index.html`: the dashboard. It reads the CSV from `raw.githubusercontent.com`, so new data shows up within ~5 minutes of each run.

Source: `GET https://gymradar-display-726661334241.europe-central2.run.app/data` (JSON).

Run manually: Actions tab > "Log gym occupancy" > Run workflow.

Notes:
- GitHub cron is best-effort. Runs can be delayed or skipped at busy times, so expect some gaps.
- Opening hours for GYM, CANDY, CORNER and CRUSH are set in `index.html` (`HOURS`). Update them there if they change.
