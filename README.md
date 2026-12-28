# lab-status

One-page status dashboard for the Roberts Lab: SHORE tank room (Seneye, tankcam, water quality, logbook), computing (raven, gannet, klone), lab project dashboards and the Oyster Broodstock CAP.

Live: https://sr320.github.io/lab-status/

Everything is client-side in `index.html`. It pulls JSON at load and every 5 minutes from:

- `RobertsLab/resources` `server-status` branch (`status/external.json`, `status/internal.json`)
- `RobertsLab/shore-line` `seneye-data` branch (`seneye.json`)
- the SHORE site build (`/data/*.json` on ftr210.online or robertslab.github.io/shore-line)
- status.claude.com's public Statuspage API (`/api/v2/summary.json`) for Claude service status
- the AREE site's dashboard data (https://sr320.github.io/AREE/dashboard/data.json): the `kpis` block for study, evidence, candidate and harmonized-contrast counts, how many studies have evidence or failed QC (from `studies`), plus `commit` and `generated_at`. AREE rebuilds on every push, so the light turns amber after 7 days without a build (`AREE_STALE_D`).
- the Conditioning Atlas page itself (https://sr320.github.io/conditioning-atlas/, which allows cross-origin reads): the embedded `DATA` array for experiment, paper, species and stressor counts, the "built <date>" footer, and the `Last-Modified` header for when GitHub Pages last deployed it; plus the latest commit on `main` from the GitHub commits API. Weekly sweeps arrive as `sweep/*` pull requests; the panel lists open ones (from `watch` in `github.json`) and turns amber when two or more are waiting for review.
- the CpG O/E Atlas dashboard data (https://sr320.github.io/project-cpg-me/data/dashboard.json): species counts by group, bimodal gene body fits, GO Slim housekeeping vs. inducible support, WGBS validation count, plus `generated` and `git_commit`.
- the Project White Whale dashboard's `data.json` (https://robertslab.github.io/project-white-whale/data.json), rebuilt every 3 hours. The first tile is studies in the backlog with their FASTQ size; studies the site marks `excluded` are left out of it and of the summarized count. The light turns amber if it's more than 8 hours old or reports that branch claims or the gannet mirror couldn't be read.
- the Project Red Whale dashboard's `data.json` (https://sr320.github.io/project-red-whale/data.json), the eastern oyster counterpart built by the same tool and read by the same panel code, with the same 8-hour threshold. It also names the species and the two reference assemblies, and how many second-assembly checks are pending.
- the Project Virginica Genomics dashboard's `data.json` (https://robertslab.github.io/project-virginica-genomics/data.json), another eastern oyster dashboard built by the same whale tool (methylation, RNA-seq and WGS) and read by the same panel code, with the same 8-hour threshold.
- the Project Blue Moni dashboard's `data.json` (https://sr320.github.io/project-blue-moni/data.json), public salmonid DNA methylation built by the same whale tool and read by the same panel code, with the same 8-hour threshold. Its `species` is a list (nine salmonids, each on its own lead assembly), so the panel lists species with their study counts instead of one species and its assemblies.
- the Project Herring Copy dashboard's `data.json` (https://sr320.github.io/project-herring-copy/data.json), rebuilt on every push and every 3 hours: BioProjects and runs, how much of the planned FASTQ is mirrored to gannet (measured as the site does: planned GB already mirrored when reported, otherwise files, because size on disk runs larger than ENA's planned size), samples with copy number, the phase in progress, and the projects already on gannet; the light turns amber if it's more than 12 hours old or reports that the gannet mirror couldn't be read.
- the Project Zostera Copy dashboard's `data.json` (https://sr320.github.io/project-zostera-copy/data.json), built by the same tool as Herring Copy and read by the same panel code, with the same 12-hour threshold. It groups the JGI range-wide panel (one BioProject per plant) into a single row (`totals.rows`), so the panel's first tile and its complete count are datasets rather than BioProjects; it also shows plants with copy number.
- the Project Nama Cush dashboard's `data.json` (https://sr320.github.io/project-nama-cush/data.json), lake trout ecotypes, rebuilt on every push and every 3 hours by its own script: the eight PacBio HiFi fish and how many are on gannet, public SRA runs and how many are mirrored (by runs, as the site shows it; GB on gannet is shown alongside), the phase in progress and open decisions, and whether the Osborne et al. pangenome is public yet; the light turns amber if it's more than 12 hours old or reports that gannet couldn't be read.
- the Project Pec Pro dashboard's `data.json` (https://sr320.github.io/project-pec-pro/data.json), structural annotation of *Vibrio pectenicida* FHCF-3, rebuilt on every push and every 3 hours: proteins and how many already have a structure (capped at the proteome, with a warning, when `structures_available` counts some proteins twice), proteins with virulence hits, T6SS and toxin-keyword counts, the phase in progress and open decisions; the light turns amber if it's more than 12 hours old or reports that gannet couldn't be read.
- the Project Pink Duck dashboard's `data.json` (https://sr320.github.io/project-pink-duck/data.json), gut bacteria, DNA methylation and gene expression in twelve eastern oysters, rebuilt on every push and every 3 hours: sequencing runs mirrored to gannet, the three feasibility gates, the verdict on each hypothesis, the site's answer so far, the phase in progress and how many decisions are open; the light turns amber if it's more than 12 hours old, reports that gannet couldn't be read, or a feasibility gate has failed.
- the Project Shell Fold dashboard's `data.json` (https://sr320.github.io/project-shell-fold/data.json), folding the OsHV-1 proteome and co-folding it against a Pacific oyster immune panel, rebuilt on every push and every 3 hours: viral proteins and how many have a structure, the oyster panel size, the co-folding plan (pairs, GPU-hours, wall clock and MSA time; the site sizes it by the science rather than a GPU allowance), the phase in progress (or next) and how many decisions are open; the light turns amber if it's more than 12 hours old or reports that gannet couldn't be read.
- the Project Hos Pip dashboard's `data.json` (https://sr320.github.io/project-oshv-ppi/data.json), a Boltz-2 co-folding screen of OsHV-1 against Pacific oyster proteins, rebuilt on every push and every 3 hours: seed-1 pairs planned and folded, estimated H200-hours for seed 1 plus replication against the free allocation, seed-stable hits, each of the eight arms with its stage, the phase in progress and how many decisions are open; the light turns amber if it's more than 12 hours old, if the plan exceeds the free allocation, or if gannet can't be read once results should be there (after phase 1, as the site does).
- the AREC home page (https://sr320.github.io/AREE-co/), which has no JSON feed: the page reads the count tiles (`.stats .stat`), the "Last updated from commit" line and the Real-study progress table, and shows contrasts harmonized and every one that isn't: reanalysed and waiting, blocked (with the reason) or only registered. The light turns amber when a contrast is blocked, and goes grey if the page's layout changes and the counts can't be found.
- the two salmon WGBS dashboards ([IPNV](https://sr320.github.io/project-ssal-ipn/) and [vaccine](https://sr320.github.io/project-salmon-vaccine-wgbs/)). Both keep a hand-edited `const DATA = {...}` block (pipeline steps, findings, samples) that is JavaScript, not JSON: the IPNV site in `data.js`, the vaccine site inline in its `index.html`. The page evaluates that block in a sandboxed iframe with no access to the dashboard, and shows steps done, what's running or next, and open serious and warning findings. The light turns amber when a step is blocked or a serious finding is open.
- the Salmon_sealouse_interactome dashboard's `estado.json` (https://crisgallardo.github.io/Salmon_sealouse_interactome/estado.json), a vaccine antigen search in the sea louse *Caligus rogercresseyi* for Atlantic salmon. It's hand-edited in that repo's `dashboard/estado.json` and copied to the site by its build. The panel shows its tiles (a `null` value shows as pending), the eight phases with the current one's description, the gene synthesis order, open decisions and the compute line. Its text is in Spanish and is shown as written. `actualizado` is a date only, so the light turns amber only if it's more than 30 days old (`INTERACTOME_STALE_D`).
- the Ssal_Psal_interactome dashboard's `estado.json` (https://crisgallardo.github.io/Ssal_Psal_interactome/estado.json), the sister project screening *Piscirickettsia salmonis* surface and secreted proteins for an Atlantic salmon vaccine. It's built by the same tool with the same `estado.json` layout, so the same panel code shows its tiles, phases, open decisions and compute line, with the same 30-day rule for its light ("Psal"). Both panels are listed in `INTERACTOMES`.
- Packet Broker's public mapper record for the TTN gateway `sr320-indoor-01` (https://mapper.packetbroker.net/api/v2/gateways/netID=000013,tenantID=ttn,id=sr320-indoor-01): online flag, last update and packet rates per hour. No key is needed because the gateway's status is public in the TTN console. The record also holds the gateway's coordinates, which the page doesn't show. The console stats underneath it come from `ttn-gateway.json` (see "TTN gateway" below).
- the Oyster Broodstock CAP field-conditions site's `data/summary.json` (https://oysterseed.farm/field-conditions/data/summary.json, cross-origin readable), rebuilt every 4 to 7 hours from public stations near each grow-out site and hatchery: water temperature, salinity, air temperature and 72-hour rain per site. Water readings from satellite or more than 12 hours older than the build are marked †. The light turns amber if it's more than 8 hours old.
- `broodstock.json` on this repo's `calendar-data` branch, written by `scripts/broodstock.py` in the 15-minute Action: every public repo in the `oyster-broodstock` org with its latest non-bot commit, commits and committers in the last week, and open issues and pull requests. The light turns amber if it's more than 2 hours old.

The "Reachable?" and klone allocation panels were removed from the page, but the server-status feed is still read for the summary strip: raven, gannet and klone still get their up/down and allocation warnings, raven's daily disk snapshot shows in "raven right now", and the gannet light links to the Computing Hardware handbook page.

Thresholds (disk %, staleness hours) are constants near the top of the script.

## Who's in lab

`.github/workflows/in-lab.yml` runs every 15 minutes, at :07, :22, :37 and :52 to stay off the busy quarter-hours. It reads the lab Google Calendar's public iCal feed, keeps the next 7 days of events titled like "Sam in lab", "Derek @ lab" or "Yaamini in FTR 134" (`scripts/in_lab.py`), and force-pushes `in-lab.json` to the `calendar-data` branch, which the page reads. The browser can't fetch the calendar directly (no CORS), which is why this runs as an Action.

GitHub delays scheduled runs by hours, so raven also starts the workflow every 15 minutes. A cron in sr320's crontab on raven runs `~/lab-status-live/trigger_scrape.sh` (a copy of `scripts/trigger_scrape.sh`) at :03, :18, :33 and :48. It force-pushes an empty commit on top of `main` to the `scrape-trigger` branch with the same deploy key `raven_live.sh` uses (`~/.ssh/lab_status_deploy`), and the workflow runs on pushes to that branch. The workflow's own schedule stays on as a fallback.

To stop it: remove the `trigger_scrape.sh` line from the crontab on raven and delete the `scrape-trigger` branch.

## UW IT service status

`scripts/uw_it_status.py` runs in the same 15-minute workflow and writes `uw-it-status.json` to the `calendar-data` branch. It reads the status table on [it.uw.edu/help/servicestatus](https://it.uw.edu/help/servicestatus/) (the page has no feed or CORS headers, so the browser can't read it directly): every service with its status, and for services with a message box the last update, the message text, the ticket number and the next update time (Seattle times on the page are written out with their UTC offset).

The panel under "raven right now" shows how many services aren't Normal, a card for each active incident, and a short list of the services the lab relies on most (Hyak, Husky OnNet VPN, Duo, NetID sign-in, the wired and wireless networks, campus power, UW Google, Office 365, Zoom and cloud computing; set in `UWIT_KEY`). Any service that isn't Normal turns the "UW IT" light red for an outage and amber for anything else, and it's listed in the attention summary. The light also turns amber if the summary is more than 2 hours old (`UWIT_STALE_H`). If UW IT changes the page layout and no services are found, the script fails, the panel keeps the last good file and goes stale.

## Lab notebooks

`scripts/notebooks.py` runs in the same workflow as the calendar scrape and writes `notebooks.json` to the `calendar-data` branch. It reads the notebook list from the `var notebooks = [...]` array on [robertslab.info/notebooks.html](https://robertslab.info/notebooks.html), so adding someone there adds them to the dashboard. For each notebook it takes the newest item in its RSS/Atom feed, the newest post by that author on genefish.wordpress.com, or (with no feed) the last commit to its repo.

## raven right now

Raven isn't reachable from outside UW, so it pushes its own numbers. A cron in sr320's crontab on raven runs `~/lab-status-live/raven_live.sh` every 5 minutes (copies of `scripts/raven_live.sh` and `scripts/raven_live.py`). It samples `/proc` for 2 seconds (per-core CPU, load, memory, per-user totals, top processes by name only) and force-pushes `raven-live.json` as the only commit on the `raven-live` branch, using a deploy key (`~/.ssh/lab_status_deploy`) that can write to this repo only. The page reads it through the GitHub contents API, which caches for 60 seconds.

The JSON also has a `summary` field: one plain sentence (CPU, load, memory, busy users, top two jobs, and raven's local time) for reading aloud. A "Raven right now" Siri Shortcut needs three actions: **Get Contents of URL** `https://raw.githubusercontent.com/sr320/lab-status/raven-live/raven-live.json`, **Get Dictionary Value** `summary`, **Speak Text**. The raw URL can lag by up to about 5 minutes; for fresher numbers use `https://api.github.com/repos/sr320/lab-status/contents/raven-live.json?ref=raven-live` with the header `Accept: application/vnd.github.raw`.

To stop it: remove the `raven_live.sh` line from the crontab on raven and delete the "raven live stats" deploy key in the repo settings.

## klone by person

The daily `hyakalloc` snapshot in `RobertsLab/resources` only gives totals per account and partition (it now feeds just the klone light in the summary strip). "klone by person" adds per-user detail. Klone needs Duo for SSH, so it pushes the data itself. A `scrontab` job runs `~/lab-status-live/klone_usage.sh` every hour (copies of `scripts/klone_usage.sh` and `scripts/klone_usage.py`). It calls `sacct` once for the last 7 days and `squeue` for the reasons pending jobs are waiting, then force-pushes `klone-usage.json` as the only commit on the `klone-usage` branch. The push uses a deploy key (`~/.ssh/lab_status_klone_deploy`) that can write to this repo only.

For each person the panel shows running and pending jobs, CPUs and memory in use now, CPU-hours over the last 7 days, each split by where they ran (srlab, coenv or ckpt; klone's prefixed account names like `cpu-g2-mem2x-srlab` are folded into these), and how many jobs failed, timed out, ran out of memory, were preempted or were cancelled. Below that is a daily bar chart of lab CPU-hours stacked by the same groups, then a "Jobs now" table of lab members' running and waiting jobs (the first 15, running first): job name, ID, CPUs, partition, how long it has run, and its node or why it's waiting. At the bottom, "Disk space" shows used space and file count against the quota for `/mmfs1/home/sr320`, `/mmfs1/gscratch/srlab`, `/mmfs1/gscratch/coenv` and `/mmfs1/gscratch/scrubbed/sr320` (read with `statvfs`, the same numbers as `df`. On scrubbed, and on home, that is the whole shared filesystem rather than a lab or user quota, so those rows are labelled as such and never raise the light; set `KLONE_DISKS` to a comma-separated list to change the paths). The light turns amber at 80% of either space or files and red at 95% (`DISK_WARN`, `DISK_BAD`). Job names are cut to the last part of any path (`$HOME/bin/x.sh` → `x.sh`) and to 24 characters; paths and command lines are never recorded, and other labs' jobs aren't listed.

`coenv` is shared with other labs, so only lab members are named: anyone in `KLONE_USERS` (comma-separated NetIDs, set in `klone_usage.sh`) plus anyone who ran a job under `srlab` in the window. Everyone else is one "other coenv" row. `KLONE_ACCOUNTS` (default `srlab,coenv`), `KLONE_LAB_ACCOUNTS` (default `srlab`) and `KLONE_WINDOW_D` (default 7) are also read from the environment. Like `hyakalloc`, it only sees accounts sr320 can query. The light turns amber if the snapshot is more than 3 hours old (`KLONE_USAGE_STALE_H`).

Setup, on klone:

1. `mkdir -p ~/lab-status-live` and copy both scripts there; `chmod +x ~/lab-status-live/klone_usage.sh`.
2. `ssh-keygen -t ed25519 -N "" -f ~/.ssh/lab_status_klone_deploy`, then add the `.pub` as a deploy key named "klone usage" with write access under this repo's Settings → Deploy keys.
3. Fill in `KLONE_USERS` in `klone_usage.sh`, run it once by hand, and check that the `klone-usage` branch appears.
4. `scrontab -e` and add:

   ```
   #SCRON --account=srlab --partition=compute --time=00:10:00 --mem=1G
   7 * * * * $HOME/lab-status-live/klone_usage.sh >> $HOME/lab-status-live/klone_usage.log 2>&1
   ```

Until the branch exists, the panel says it isn't set up yet and doesn't raise a warning.

To stop it: remove the line from `scrontab -e` on klone and delete the "klone usage" deploy key in the repo settings.

## Claude

The lab is on a claude.ai Team plan, which has no usage API (Anthropic's usage and analytics APIs need a Console org or Enterprise), so token and spend numbers stay on the admin page at claude.ai/analytics/claude-code. The panel instead counts public commits carrying Claude Code's `Co-Authored-By: Claude` trailer over the last 30 days. `scripts/claude_activity.py` runs in the same Action as the calendar scrape, searches the GitHub scopes in its `SCOPES` list (`org:RobertsLab`, `user:sr320`; add `user:<login>` for others), and writes `claude.json` to the `calendar-data` branch with first names only. It retries when GitHub's search rate limit answers 403 or 429, and if it still fails the Action republishes the previous `claude.json` rather than none.

## TTN gateway

Uplink and downlink counts, last uplink, connection time, model and firmware for `sr320-indoor-01` need a TTN API key, so `scripts/ttn_gateway.py` runs in the same 15-minute Action and writes `ttn-gateway.json` to the `calendar-data` branch. It reads the key from the `TTN_API_KEY` repository secret. The key belongs to the gateway and has only "View gateway information" and "View gateway status". Because that branch is public, the script leaves out the gateway's location and IP addresses. If the secret is missing or TTN rejects it (an expired key returns HTTP 401), that step fails without stopping the job, and the panel shows the Packet Broker fields with a note that the console stats aren't being written. The panel warns if the gateway is connected but hasn't heard an uplink in 6 hours (`TTN_QUIET_H`).

To stop it: delete the key under the gateway's API keys in the TTN console and remove the `TTN_API_KEY` secret.

## TTN sensor

`little-dragon-01`, a Dragino LSN50v2-D20 temperature probe in the TTN application `my-tracker-320`, is read by `scripts/ttn_sensor.py` in the same Action. The script asks the application's Storage Integration for the last 24 hours of uplinks (the most TTN's Sandbox keeps) and writes `ttn-sensor.json` to `calendar-data`. Each reading has the decoded payload fields and the RSSI and SNR at each gateway that heard it. Gateway locations and any location fields are left out. It needs:

- the Storage Integration turned on for `my-tracker-320` (Integrations → Storage Integration in the console),
- a payload formatter on the device, so readings arrive as named fields,
- an application API key with only "Read application traffic (uplink and downlink)", saved as the `TTN_APP_API_KEY` repository secret.

The panel shows the latest numeric fields and a 24-hour temperature line. Units are guessed from the field names. It warns if the sensor hasn't reported in 2 hours (`SENSOR_QUIET_H`). If `ttn-sensor.json` is missing, the collector failed (most often TTN rejecting an expired key), and the light turns amber.
