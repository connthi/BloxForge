# Publishing this as a website

Four minutes, free, no build step. The site is plain HTML and CSS.

**Target repo:** [github.com/connthi/BloxForge](https://github.com/connthi/BloxForge) (public)
**Site will be at:** `https://connthi.github.io/BloxForge/`

---

## Option A — the script (recommended)

From inside this folder:

```bash
bash push-to-github.sh
```

It clears the stale lock files, commits anything outstanding, points the remote
at `connthi/BloxForge`, signs you in via browser if needed, pushes, and switches
on GitHub Pages.

---

## Option B — by hand

```bash
cd roblox-master-guide
find .git -name "*.lock" -type f -delete   # clears sandbox leftovers
git remote add origin https://github.com/connthi/BloxForge.git
git branch -M main
git add -A
git commit -m "docs: BLOXFORGE master guide v1"
git push -u origin main
```

Then: repo → **Settings** → **Pages** → Source: **Deploy from a branch** →
Branch: `main`, folder: `/ (root)` → **Save**.

Live at `https://connthi.github.io/BloxForge/` a minute or two later.

> Without the GitHub CLI installed, `git push` will ask for a username and a
> **Personal Access Token** — not your account password. `brew install gh` then
> `gh auth login` avoids that entirely by authenticating through the browser.

### `.nojekyll`

Already included. It stops GitHub processing the site with Jekyll, which would
otherwise break files and folders beginning with an underscore.

---

## Option B — Cloudflare Pages / Netlify / Vercel

All three deploy a static folder for free, work with private repos, and give you
a custom domain without a paid tier.

1. Sign in with GitHub.
2. Create a new project, select the repo.
3. Build command: **none**. Output directory: **`/`** (repo root).
4. Deploy.

---

## Option C — Just open it

Double-click `index.html`. Everything works locally, including navigation. No
server required.

---

## Custom domain (optional)

1. Buy a domain (~$12/year).
2. **GitHub Pages:** Settings → Pages → Custom domain. Add a `CNAME` file at the
   repo root containing your domain, and point a CNAME DNS record at
   `connthi.github.io`.
3. **Cloudflare/Netlify/Vercel:** add the domain in the dashboard and follow the
   DNS instructions.

---

## Making parts of it public later

Chapter 09 describes selling the prompt playbook and course. If you want a free
public tier and a paid private tier:

- **Free/public:** keep Chapters 01, 05, 11, 12 in the public repo — genuinely
  useful, and they demonstrate quality.
- **Paid:** move Chapters 03, 04 and 06 (the playbook, the prompts, the timeline)
  into a separate private repo delivered via Gumroad, Whop or a private GitHub
  invite on purchase.

The public half markets the paid half. That's the same structure as the free
module → paid kit ladder in Chapter 09.

---

## Updating it

```bash
# edit whatever changed
git add .
git commit -m "docs: update DevEx rate"
git push
```

Pages redeploys automatically within a minute or two.

Have Claude Code maintain it alongside the game — "the DevEx rate changed to X,
update every reference in the guide and note the date" is a thirty-second task
for an agent that has the repo in context.
