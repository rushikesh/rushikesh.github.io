---
title: "Goodbye WordPress: how I moved this blog to GitHub Pages with Claude"
date: 2026-12-24 09:00:00 -0800
categories: ["tech"]
tags: ["wordpress", "jekyll", "GitHub Pages", "dreamhost", "Claude Code", "migration", "static site", "blogging"]
description: "I moved 532 posts from self-hosted WordPress to Jekyll and GitHub Pages in just over a day. What Claude did, what broke, and what I gave up."
render_with_liquid: false
---
If you're reading this, the move worked. This blog has posts going back to 2009, and until this week it ran on WordPress, on hosting I paid for at DreamHost. It's now a folder of text files, built by Jekyll and served for free by GitHub Pages. Claude did most of the heavy lifting, and I made the decisions. Here's how it went, including the parts that broke.

## Table of Contents
{:.no_toc}

* TOC
{:toc}

## Thirteen years of meaning to do this

I've known about GitHub Pages since 2013, the year its sites moved to github.io addresses, and I've wanted to move this blog there ever since. I even put [my portfolio](/legacy-portfolio/) on it in 2014. The blog stayed where it was, because life happens and the hosting bill was still manageable.

In 2022, GitHub Pages [started building sites with GitHub Actions](https://github.blog/news-insights/product-news/github-pages-now-uses-actions-by-default/), and that pushed me a notch closer. Then life events took center stage again, and side projects like this one took a back seat.

Two things changed this year. The hosting cost got out of control, and a personal blog doesn't warrant that sort of money. The holidays also came around, which is when I almost always do something major with my side projects. This time I was determined. With Claude by my side, I figured it was 20 to 30 minutes of work.

## Why Jekyll

A blog like mine is mostly words and pictures that rarely change after I publish them. It doesn't need a database and a PHP server to show them to you. With Jekyll, each post is a file. I write it, push it to GitHub, and the site rebuilds itself in about two minutes.

WordPress and DreamHost did serve me well. Back in 2017 I [moved the site to HTTPS](/rushis-com-now-serves-https-everywhere/), and that post thanks DreamHost for making it painless. It also describes the SQL update I ran on my own database to fix image links. There's no database to look after now.

## How it started

On Monday evening I put my WordPress export in a folder, opened Claude Code, and typed this:

> there is a rushis.xml file in the folder, it is an export of the wordpress blog site that I have, I intend to use gitpages to host, as part of that I want you to do everything in jekyll locally and have me verify it before we host it on gitpages.

I also asked it to document every step. About 15 minutes later I had a working copy of my blog on my laptop, so my estimate held up for the conversion.

Reviewing it, merging it with my portfolio and switching the domain took a second sitting. By Tuesday evening it was live at www.rushis.com, just over 25 hours after that first message.

## What Claude did

- **Converted 532 posts** and kept every one at its original address, so old links still work.
- **Fetched the images.** A WordPress export only contains links to them, so they had to be downloaded from the live site.
- **Found pages I hadn't mentioned.** My resume and a few side projects lived outside WordPress. They weren't in the export and would have been left behind.
- **Repaired old posts.** Code samples that WordPress had been garbling now show up properly, and dead Flash players became normal video players.
- **Rebuilt the look of the site**, with search that runs entirely in your browser.
- **Checked its own work.** It compared the text of all 532 posts with the live site. Five differed, and it could explain each one.

It also warned me that the export contains commenters' email and IP addresses, and made sure that file could never be committed to a public repository.

## What I did

I made the calls. I dropped the old photo gallery, moved [my old portfolio](/legacy-portfolio/) to its own folder and kept the social links. I also did the jobs that needed my logins, such as signing in to GitHub and changing the DNS records at DreamHost.

Nothing went public until I'd looked at it on my own machine and said go.

## What went wrong

**The first deployment failed.** Claude had picked an exact Ruby version that GitHub no longer offers. The fix was one line, and the old site stayed up in the meantime.

**The DNS records weren't all there.** I said I was done and asked Claude to check. The `www` address worked, but plain rushis.com didn't load, because four records were missing. I added them and asked it to check again.

**My analytics disappeared.** The tracking code lived in my WordPress theme, so it wasn't in the export, and Claude didn't notice until I asked the next morning. It also turned out that the code was for a version of Google Analytics that shut down in 2023, so it hadn't counted a visit since. The site now has a current version, along with a cookie banner that keeps it off until you accept.

All three turned up because somebody checked. I wrote about that habit in [When an AI agent says it's done, ask for evidence](/when-an-ai-agent-says-its-done-ask-for-evidence/).

## What I gave up

- **New comments.** The 116 old ones are still here, but you can't add to them. A static site needs an outside service for that.
- **The contact form.** The [contact page](/contact/) points to my social accounts instead.
- **A few old videos.** Of 70 old YouTube embeds, 26 have since been removed or restricted on YouTube. No migration could bring those back.

DreamHost still looks after my domain and email. The website itself no longer needs it.

## If you're planning the same move

1. **List what lives outside WordPress** before you start. The export won't include it.
2. **Keep your old addresses.** Years of links and search results depend on them.
3. **Build it locally first**, and compare it with the live site.
4. **Look inside the export** before you put anything in a public repository.
5. **Check your theme** for tracking codes and other extras you've forgotten about.
6. **Keep the old files** for a few weeks after you switch.

## The bottom line

Claude turned a 17-year-old blog into a static site in about a day. It worked because I could check each step before the next one, and because I kept the decisions. It's still helping: it drafted this post from the record of our sessions, and I reviewed it before it went up.

If you have a side project you've been putting off for years, the holidays are a good time to try it. Start with the export and see how far the first 30 minutes get you.

<div id="quoteOfthePost" style="border: 2px solid grey; width: 100%; font-style: italic; display: block;">“Our life is frittered away by detail… Simplify, simplify.” -Henry David Thoreau</div>
