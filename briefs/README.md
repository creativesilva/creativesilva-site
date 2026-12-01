# briefs/

The bridge from **R.I.V.A. PV CHAT** (quarterback) to **R.I.V.A. PV CODE** (builder).

Each heavy build starts as one approved brief here, named `YYYY-MM-DD_Feature_Name.md`. The builder reads the brief plus `CLAUDE.md`, builds on a branch `feature/<name>`, runs tests, pushes, and writes its Build report at the bottom of the same brief. The builder never deploys; the quarterback reviews, gets owner approval, then merges and deploys.

See `../QUARTERBACK_WORKFLOW.md` section 6a for the brief template, and the Council Log for the decision each brief implements.
