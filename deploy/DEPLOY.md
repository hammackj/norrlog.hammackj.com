# Deploying norrlog.hammackj.com

A static page (`index.html`, `robots.txt`, `images/`) served by Caddy from
`/srv/norrlog.hammackj.com` on the droplet that serves hammackj.com, eqdb and
eqldb.

## How it deploys

Push to `main`. `.github/workflows/deploy.yml` copies the site's files with
rsync over SSH, then fetches the live page to check it. It runs only when a
site file changes, and can be run by hand from the Actions tab
(**Deploy > Run workflow**).

The workflow's SSH key can do one thing on the server: write into
`/srv/norrlog.hammackj.com`. Its `authorized_keys` line forces `rrsync` and
`restrict`, so a leaked key gives no shell, no port forwarding and no other
path. `-munge` defuses any symlink it uploads, so a link cannot make Caddy
serve a file from outside the site (another site's config, say). The server's
host key is pinned in a secret rather than accepted on first use.

## One-time setup

1. **DNS.** In DigitalOcean (Networking > Domains > hammackj.com), add an A record
   `norrlog` > `143.198.186.103`.

2. **Caddy.** On the droplet, add the site block and reload:

   ```sh
   sudo sh -c 'cat /srv/norrlog.hammackj.com.Caddyfile.snippet >> /etc/caddy/Caddyfile'
   sudo caddy validate --config /etc/caddy/Caddyfile && sudo systemctl reload caddy
   ```

   The snippet is `deploy/Caddyfile.snippet`; `deploy/deploy.sh` copies it to
   the server. Caddy gets the certificate on the first request.

3. **A deploy key for GitHub**, used for nothing else:

   ```sh
   ssh-keygen -t ed25519 -N '' -C 'github-actions norrlog.hammackj.com' -f norrlog-deploy
   ```

   On the droplet, append to `~deploy/.ssh/authorized_keys` (one line):

   ```
   command="/usr/bin/rrsync -wo -munge /srv/norrlog.hammackj.com",restrict ssh-ed25519 AAAA... github-actions norrlog.hammackj.com
   ```

4. **Secrets and a variable** in the GitHub repo:

   ```sh
   gh secret set DEPLOY_SSH_KEY -R hammackj/norrlog.hammackj.com < norrlog-deploy
   ssh-keyscan -t ed25519 143.198.186.103 | gh secret set DEPLOY_KNOWN_HOSTS -R hammackj/norrlog.hammackj.com
   gh variable set DEPLOY_HOST -R hammackj/norrlog.hammackj.com -b deploy@143.198.186.103
   rm norrlog-deploy norrlog-deploy.pub
   ```

   Check the keyscan's fingerprint against `ssh-keygen -lf
   /etc/ssh/ssh_host_ed25519_key.pub` on the droplet before trusting it.

The workflow names a `production` environment. Under
**Settings > Environments > production** you can require an approval before
each deploy, or limit it to `main`; neither is needed.

## Deploying by hand

`deploy/deploy.sh` does the same upload from your machine with your own SSH
access, and also copies the Caddy snippet. Copy `deploy/deploy.env.example` to
`deploy/deploy.env` first. `deploy/deploy.sh --dry-run` shows what would
change.

## Taking a key away

Delete its line from `~deploy/.ssh/authorized_keys` on the droplet and the
`DEPLOY_SSH_KEY` secret from the repo.
