# Moving rushis.com from WordPress to Jekyll

Status (22 Dec 2026): **live at <https://www.rushis.com/>**, hosted on GitHub Pages, with the old portfolio at
`/legacy-portfolio/`. DreamHost now only provides DNS and email for the domain.

## Preview it

```bash
tools/serve.sh
```

Open <http://localhost:4000>. Press Ctrl+C to stop. Edits to posts rebuild automatically;
restart after changing `_config.yml` or `_plugins/`.

## What was migrated

| Item | Result |
|---|---|
| Published posts | 532, all at their original URLs (`/post-name/`) |
| Pages | About, Contact. `/home/` redirects to `/` |
| Comments | 116 approved, read-only (the other 5 were on the Images page) |
| Category and tag pages | Same URLs as WordPress, including `/page/2/` |
| Uploads | Every upload that exists on the server, same `/wp-content/uploads/...` paths |
| Old portfolio | Unchanged, now at `/legacy-portfolio/`; its old page URLs redirect there |
| Non-WordPress pages | `/resume/`, `/color/`, `/laws-of-software-engineering/`, `/iphone/`, `/userscripts/` |

Not migrated: the Images page and its photo gallery (removed on request), the empty draft "test", 18 unapproved comments, two empty placeholder pages
(`/category%2ftech/`, `/category%2fnontech/`), and month archives such as `/2026/10/`
(replaced by `/archive/`).

## Steps taken

1. **Inspected the export** (`rushis.xml`) and the live site, including its REST API.
2. **Installed the tools.** Homebrew Ruby 3.4.1 was already installed. `tools/setup.sh` installs Jekyll 4.4
   and its plugins into `vendor/bundle`, not system-wide. Xcode on this Mac is only partly updated and could
   not compile gems, so the script uses Apple's Command Line Tools instead.
3. **Downloaded media** from the live site, because the export only contains links to it. The gallery and the
   non-WordPress pages are not in the export at all; they were found through links in posts.
4. **Removed the Images section**: page, menu item, photos and its comments. The 500 downloaded photos are kept
   only on this Mac in `_originals/`, which git ignores.
5. **Converted the content** with `tools/wp_import.py`:
   - WordPress paragraphs, captions, video links and block markup became plain HTML.
   - Links to rushis.com became relative; old dated links now point to the right post.
   - Flash players became normal YouTube/Vimeo players. Three with no replacement show a short note.
   - Code samples are escaped and highlighted. On the live site many are interpreted as HTML.
   - Three links that were already broken in the posts were repaired.
6. **Built the theme** to resemble the current one, with search, a mobile layout, RSS, a sitemap and SEO tags.
7. **Recreated WordPress listing URLs** with `_plugins/archives.rb`.
8. **Combined it with the portfolio repository**: portfolio files moved to `legacy-portfolio/`, blog at the root.
9. **Added the deploy workflow** `.github/workflows/pages.yml`.

## Checks

- Text of all 532 posts compared with the live site: 5 differ, all expected (three Flash notes, one video link
  that became a player, one capital letter WordPress changes automatically).
- Every highlighted code sample matches the export.
- `python3 tools/check_links.py`: 0 broken internal links across about 8,320 pages.
- Of the 70 old Flash YouTube videos, 44 are still available. The other 26 were removed or restricted on YouTube.
- Links to other websites were not checked. Many from 2009-2015 are probably dead.

## What is different from WordPress

- **Contact form:** a static site cannot process forms. The page links to LinkedIn and Twitter for now.
  A service such as Formspree can bring a form back.
- **New comments:** not possible without a service such as giscus (GitHub Discussions).
- **RSS:** the feed is now `/feed.xml`. `/feed/` redirects in browsers, but some RSS readers will not follow it,
  so some subscribers may need to re-subscribe.

## Writing a new post

Create `_posts/2027-01-15-my-new-post.md`:

```markdown
---
title: "My new post"
date: 2027-01-15 09:00:00 -0800
categories: [tech]
tags: [AI agents, git]
---
Write in Markdown here.
```

It appears at `/my-new-post/`. Posts dated in the future stay hidden until a build after that date.
Imported posts are `.html` files and can be edited directly.
Re-running `tools/wp_import.py` overwrites imported posts, so don't re-run it after editing them.

## Publishing

Every push to `master` builds and deploys the site in about two minutes:

```bash
git add -A && git commit -m "New post" && git push
```

Progress is in the repository's Actions tab. If a build fails, the previous version stays online.

First deployment, 22 Dec 2026: Settings > Pages > Source was switched to **GitHub Actions** (keep it that way, the
custom plugin needs it), then the commits were pushed. The first build failed because GitHub no longer offers Ruby
3.4.1, so `.ruby-version` is now `3.4`.

To undo it, set Source back to "Deploy from a branch" and revert the blog commits.

**Never commit `rushis.xml`.** It contains commenters' email and IP addresses. `.gitignore` excludes it.

### Domain setup (completed 22 Dec 2026)

- GitHub: the Pages custom domain is `www.rushis.com` with **Enforce HTTPS** on. `rushis.com` and
  `rushikesh.github.io` redirect there. GitHub renews the certificate automatically.
- DreamHost: `rushis.com` is set to **DNS Only**, with four A records (blank host: `185.199.108.153`,
  `185.199.109.153`, `185.199.110.153`, `185.199.111.153`) and a CNAME `www` -> `rushikesh.github.io`.
- Keep the nameservers, MX records and the `v=spf1` TXT record; email depends on them. Keep the
  `_github-pages-challenge-rushikesh` TXT record, which proves domain ownership to GitHub.

To undo it: add hosting for the domain again in DreamHost, and remove the custom domain on GitHub.

## Google Analytics

Google Analytics 4 (`G-999ZLX9JNJ`) is loaded by `assets/js/analytics.js`, which only runs on `www.rushis.com`.
To change or remove it, edit that one file. The same file shows the cookie banner: Analytics is not loaded until the
visitor accepts. They can change their choice with "Cookie settings" in the footer. `/privacy/` explains what is used. The old `UA-` codes were removed; Google shut that service down in 2023.

## Files

| Path | Purpose |
|---|---|
| `_posts/`, `_data/` | Posts, comments, tag URLs |
| `_layouts/`, `_includes/`, `assets/` | Theme |
| `_plugins/archives.rb` | Listings, tag cloud, summaries, code highlighting |
| `_config.yml` | Site settings and menu |
| `legacy-portfolio/` | The old portfolio site |
| `wp-content/` | Images, at their original paths |
| `tools/` | Setup, preview, import and check scripts |

## Wedding invitation

`wedding/` is the 2015 invitation from the old DreamHost site, served at `/wedding/`. It was copied unchanged, except that
its old Google Analytics code was replaced with `/assets/js/analytics.js`, and the map,
which needed an API key, is now a plain Google Maps embed.
