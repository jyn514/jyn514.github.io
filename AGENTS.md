# AGENTS.md

This repository contains **jyn.dev**, Jynn Nelson's personal blog.

## Editing

DO NOT EDIT MY PROSE.
You are not allowed to write posts, you are not allowed to edit prose, and you are not even allowed to suggest phrases or wording in chat.
You may change CSS, HTML templates, etc., but you may not edit code snippets that are publicly shown in blog posts.
You may add links, HTML comments, or Markdown formatting, and upon request you may reorder existing sentences and paragraphs.

Do not omit factual links just because you think my wording is inaccurate.
If my wording would cause significant misunderstanding for a reader, add the link along with an HTML comment containing your caveat.

I extensively cross-reference other posts when I write, including my own.
When reviewing my prose and you see a dense concept that is not cross-linked, suggest a link to one or two pages that explain it in more detail.

## Reviewing

I extensively cross-reference other posts when I write, including my own.
When reviewing my prose and you see a dense concept that is not cross-linked, suggest a link to one or two pages that explain it in more detail.

Preserve the argument before improving its surface. Prioritize:

1. clarity;
1. whether important distinctions are visible;
1. whether the argument follows;
1. whether concrete examples carry enough weight;
1. factual correctness;
1. concision;
1. rhythm.

Flag logical gaps and unstated premises.
Do not collapse paragraphs that make subtly different claims, sacrifice an interesting thought to concision, or cut a fun and thematically useful digression.

## Site development workflow

This is a Zola site; see [the README](readme.md#building) for setup.
Zola renders Markdown from `content/` using `templates/`, compiles Sass from `sass/`, and copies files from `static/`.
[Site configuration](config.toml) sets `build/` as the output directory; it is generated and ignored.

Run local checks in a disposable copy so Zola can regenerate `build/` without replacing existing output.

- **Preview:** [`./run`](run) from the site root with Fish and Zola installed, then open `http://127.0.0.1:1111/`.
  The script serves drafts, live-reloads changes, and uses site-relative URLs.
- **Verify:** Open a page that exercises your template or style change in the local preview.
  Use `zola build` for a production-style build check; it writes to `build/` and excludes Zola drafts by default.
- **Bibliographies:** [`./bib`](bib) runs a [Rust helper](data/bib/main.rs) separately from Zola.
  From the site root, pass it one or more post paths to print bibliography Markdown to stdout.
  It uses existing bibliography entries and may fetch linked pages for titles and authors.
  It rewrites the local cache at `data/links.bin` but does not edit posts.
- **Publish:** You are not allowed to publish or deploy this site.
