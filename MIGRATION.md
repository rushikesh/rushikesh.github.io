# Moving rushis.com from WordPress to Jekyll

Status (22 Dec 2026): built, checked and committed locally on `master`, on top of the history of
`rushikesh/rushikesh.github.io`. **Not pushed yet.** The live WordPress site has not been changed.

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
9. **Added the deploy workflow** `.github/workflows/pages.yml`. It has not been run yet.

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

The order matters. If you push before step 1, GitHub's old builder ignores the custom plugin and the homepage breaks.

1. On GitHub, open the `rushikesh.github.io` repository, then Settings > Pages, and set **Source** to **GitHub Actions**.
   The current portfolio stays online until the first new deployment.
2. Push (about 115 MB). Git asks for your GitHub username and a personal access token with `repo` and `workflow` scopes:

   ```bash
   git push origin master
   ```

3. Watch the Actions tab, then check <https://rushikesh.github.io/> and <https://rushikesh.github.io/legacy-portfolio/>.

To undo it, set Source back to "Deploy from a branch" and revert the blog commits.

**Never commit `rushis.xml`.** It contains commenters' email and IP addresses. `.gitignore` excludes it.

### Moving www.rushis.com later (optional)

Until then the same posts are online at both addresses, so search engines may treat one as a duplicate.
To move the domain: change `url` in `_config.yml` to `https://www.rushis.com`, set the custom domain in
Settings > Pages, then point DNS `www` to `rushikesh.github.io` as a CNAME (leave email records alone).
Keep the WordPress hosting for a few weeks as a fallback, and check it first for files that no post links to.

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
