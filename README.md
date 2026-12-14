# norrlog.hammackj.com

[![Deploy](https://github.com/hammackj/norrlog.hammackj.com/actions/workflows/deploy.yml/badge.svg)](https://github.com/hammackj/norrlog.hammackj.com/actions/workflows/deploy.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

The website for [Norrlog](https://github.com/hammackj/norrlog), a log parser,
DPS meter and stream overlay for EverQuest and EverQuest Legends:
**https://norrlog.hammackj.com/**

One static page, no build step and no dependencies: `index.html` with its CSS
and one script inline, and `images/`.

## What's here

| Path | What it is |
|---|---|
| `index.html` | The whole page |
| `images/` | Logo, favicons and screenshots |
| `robots.txt` | Served at the site root |
| `.github/workflows/deploy.yml` | Deploys on push to `main` |
| `deploy/` | Caddy config, a manual deploy script, and [DEPLOY.md](deploy/DEPLOY.md) |
| `tools/screenshot-log.py` | Writes the made-up log the screenshots show |

## Previewing

Open `index.html` in a browser, or serve the folder:

```sh
python3 -m http.server 8000
```

The one script asks GitHub's API for the latest Norrlog release, so the
download buttons can link to its files and the page can show its version.
Without it, or offline, the buttons go to the releases page.

## Deploying

Push to `main`. When a site file changes, the [Deploy workflow](.github/workflows/deploy.yml)
copies the site with rsync to the server, where Caddy serves it, and then
checks the live page. Its SSH key can only write into the site's folder.
[deploy/DEPLOY.md](deploy/DEPLOY.md) covers the server setup, the key, and
deploying by hand.

## Keeping it in step with Norrlog

The page describes the app, so a Norrlog release that adds or removes
something should change it too. [Norrlog's README](https://github.com/hammackj/norrlog#readme)
and [CHANGELOG](https://github.com/hammackj/norrlog/blob/main/CHANGELOG.md)
are the source of truth. Things that go stale:

- the feature cards and the "two games" table
- the overlay panels and URL options
- the network and data-location notes
- the release file names the download buttons match (`data-asset`)
- the screenshots

## Retaking the screenshots

The screenshots are 1920×1080 captures of the real app, following a log for a
made-up character, so no player's log is shown. `tools/screenshot-log.py`
writes that log. To retake them:

1. Make a folder named `EverQuest Legends` (the name tells Norrlog which game
   it is). Copy `spells_us.txt` and `spells_us_str.txt` from the game into
   it, and make a `Logs` folder inside it.
2. Write the history:
   `tools/screenshot-log.py history "<folder>/Logs/eqlog_Tharn_frostfang.txt"`
3. Run Norrlog with its own `XDG_CONFIG_HOME` and `XDG_DATA_HOME`, so your
   own setup is left alone. Point it at that log and folder with an
   `eqlparser-gui/config.json` in the config home. The 0.5.1 shots ran it under
   `Xvfb :77 -screen 0 1920x1080x24`, with Mesa's lavapipe Vulkan driver.
4. Start the live fight:
   `tools/screenshot-log.py live "<folder>/Logs/eqlog_Tharn_frostfang.txt"`
   About a minute in, capture the Dashboard and the Encounters tab. Capture
   `http://127.0.0.1:<port>/overlay` in a browser with a transparent
   background for `images/overlay.png`.

The Dashboard shot has the Shaman class module switched off (Settings >
Class modules).

## Licence

MIT, as Norrlog is. See [LICENSE](LICENSE). EverQuest is © Daybreak Game
Company; this site is not affiliated with Daybreak.
