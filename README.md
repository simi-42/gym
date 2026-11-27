# gym

Logs [GymRadar](https://budapestgym.com/gymradar/) occupancy for **LOTUS** and **ONLYGIRLS** every 15 minutes with GitHub Actions.

- `data/occupancy.csv`: raw log. Columns: `checked_at_utc, date, weekday, time, hour, gym, percent`. Date and time are Budapest local. Open it in Excel or Google Sheets (File > Import > URL of the raw CSV).
- `summary.md`: average % per weekday x hour for each gym. Rebuilt on every run.

Source: `GET https://gymradar-display-726661334241.europe-central2.run.app/data` (JSON).

Run manually: Actions tab > "Log gym occupancy" > Run workflow.

Note: GitHub cron is best-effort. Runs can be delayed or skipped at busy times, so expect gaps.
