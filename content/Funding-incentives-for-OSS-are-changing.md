---
title: "Funding incentives for OSS are changing"
date: 2026-12-10
description: "LLMs are making software cheap, but not hardware"
#taxonomies:
#  tags: []
#  computer-of-the-future: ["0"]
extra:
  toc: 2
  fedi: https://tech.lgbt/@jyn/117779248098800826
  bsky: https://bsky.app/profile/jyn.dev/post/3n4kjskgybs2p
#  category: "tools"
#  audience: "everyone"
#  unlisted: true
#  stub: true
---

{% quote(author="Ashley Williams", url="https://youtu.be/UC4QblJaMUc?si=qcg9TCi8LfwTrDSA&t=2228") %}

You can’t sell software, the only thing you can sell is infrastructure.
I'm going to have to take the software and figure out infrastructure that's really hard for people to build, and then sell them that, and then we'll run our code on it.

{% end %}

Previously, I talked about how OSS projects need to consider the needs of companies, even if only for their own self-interest. Now, I want to talk about how those needs are changing.

## Show me the incentives and I'll show you the outcomes

In order for us to talk about why funding is changing, we have to talk about how funding works today.

For companies to *use* open-source, it has to be worth more to them than just rebuilding the software internally.
A few years ago, the tradeoffs here were relatively clear:
Building software is hard, the open-source software exists already, why bother rewriting your own thing when you can use curl for free?

But *using* free software is different from *paying* for it.
Some companies will pay the maintainer of curl, Daniel Stenberg, a pittance, but most of them will just ship a GPL license and call it a day.
If Daniel actually wants to make money, he has three main choices:
- Run hosted infrastructure, a.k.a. the AWS model.
- Sell feature development, a.k.a. the Igalia model.
- Sell a support contract, a.k.a. the Red Hat model. [Daniel does in fact do this][wolfSSL].

Often these are combined in a single company, or paired with donations.

[wolfSSL]: https://www.wolfssl.com/products/curl/
[workerd]: https://github.com/cloudflare/workerd

### Hosted infrastructure

Some hosted infrastructure is essentially "you can self-host this, or you can pay us to host it for you".
Confluent, Bitwarden, Zulip, and other medium-sized companies tend to work this way.
The problem with this is that it's really really easy for AWS to build Amazon Managed Streaming for Apache Kafka and shoot your margins down to a razor's edge.
They have the compute, they have the economies of scale, and they have the engineers.
As Evan Czaplicki says, [“Jeff Bezos is out there. He's looking for you.”][jeff-problem].

[jeff-problem]: https://youtu.be/XZ3w_jec1v8?si=vLedLvd4WvzaBEez&t=1705
[sell-infra]: https://youtu.be/UC4QblJaMUc?si=qcg9TCi8LfwTrDSA&t=2228

This is how we get "open-core" software, like Cloudflare Workers.
You can look at [workerd] on GitHub, but you can't run it, not really.
It's not useful unless it's running on [Cloudflare's edge], or testing a program meant to run on Cloudflare's edge, because it's too interwoven with the rest of their product suite.
So workerd is Open Source, in the sense of an open community, OSS license, and source-available, but it's not **free software** in the "libre" sense; you can't change it in any meaningful sense without Cloudflare's approval.
This means that AWS can reuse ideas, by noticing new features from Workers and rebuilding them in AWS Lambda, but they can't reuse the code itself, it's just not useful to them.

[Cloudflare's edge]: https://www.cloudflare.com/network/

We'll come back to how workerd is interesting later.

## LLMs are changing incentives

LLMs, love 'em or hate 'em, are changing the software industry.
In particular, if you look at our three models—hosted infra, feature development, and support contracts—LLMs are *really good* at those things.
They can help you [self-host the homelab of your dreams][kordik].
They can build features in hours, not days.
They can't be legally responsible for bugs in the way that Red Hat can, but they sure can fix the bugs for you, [even when paid support gives up][big-walk].

[kordik]: https://samuelkordik.com/guides/homelab-development-system/
[big-walk]: https://bigwalk.game/faq/#ai

How does this affect what open-source *is*?

### Devtools are becoming situated

If you want to build, for example, [a tool that searches Bluesky posts][bsky-cli], there's not really much point in reusing the code anymore because people can just [vibe-code up something similar][search-bsky-likes] in a few minutes.
Small devtools, as a category, are generally either going to date to before the LLM era, or be relegated to [situated] use only.

[situated]: https://gwern.net/doc/technology/2004-03-30-shirky-situatedsoftware.html
[bsky-cli]: https://www.reddit.com/r/commandline/comments/1rnrl3r/bskycli_a_fullfeatured_cli_client_for_bluesky/
[search-bsky-likes]: https://github.com/jyn514/dotfiles/tree/dev/tools/search-bsky-likes/src

### Forks are becoming cheaper—but also less destructive

Large projects are affected too.
It used to be that maintaining a fork was quite expensive.
Libav, Waterfox, and io.js all eventually died or merged back into mainline because it was just too hard to keep them up-to-date.
BoringSSL survived, but only because Google dedicated a team to working on it.
"Soft-forks" were more often things like [KLEE]:
research projects that rebase only once every few years, and are accepted to be massively out of date if necessary.

The forks that did survive turned into "hard-forks", which gathered their own community.
We can see this in the "lineage" of software programs:
We talk about Linux and BSD "deriving" from Unix, Rust being "descended" from C++ and OCaml, and rewrites like Mozilla's Quantum and Fission.
Some of these aren't literally forked from the same code, but we can trace their ideas back to earlier projects, we can follow ideas as they spread through a community.
Notably, these new projects tend to divert funding from the old ones.

[KLEE]: https://klee-se.org/

With LLMs, forking isn't so expensive anymore.
You can literally tell an LLM to fix all the merge conflicts for you (including semantic conflicts!) and it will go and do it.
People have used LLMs to soft-fork [Forgejo][codefloe], [vLLM][cohere], [Godot][2dog], and [Immich][open-noodle].
These are not trivial projects!

What's interesting is that these aren't "sucking the energy out of the room" in the way that forks used to.
There's not a giant community split between 2dog and Godot, like there was for BoringSSL and OpenSSL.
Instead, LLMs make it so that there are "fuzzy clusters" of projects around a core: interacting, rather than competing.
Even "semi-hostile" projects, like the [Relax] compiler (a rewrite of Rust that changes the language, not just the toolchain that implements it), can serve to show the main project what's possible if we give up on backwards- and forwards-compatibility [^7].
Previously, this only tended to happen through entirely new projects, such as when Python added pattern matching in response to Rust/Haskell/OCaml; but now experiments can be done on the original codebase itself.

These experiments and interactions can happen intentionally, through issues and discussions, but they can also happen unintentionally.
Take for example Pi, a minimal open-source agent harness.
If you tell an agent to build a Pi extension, the first thing it does is to search online for examples that other LLMs have built.
In a way, this is a total rejection of the idea of copyright:
Not only have the LLMs trained on every text a human has created, but now they go out and read the text that other LLMs have created, which [cannot be copyrighted][wiki-copyright].
There's "tacit knowledge", spread through GitHub and forum posts and agent sessions, that isn't documented anywhere.
Sometimes there aren't even humans involved!
It's as-if for decades programming has been *invented*, but all of a sudden, it's instead being *discovered*. [^5]

[wiki-copyright]: https://en.wikipedia.org/wiki/Wikipedia:Large_language_models_and_copyright
[2dog]: https://github.com/outfox/2dog
[codefloe]: https://codefloe.com/
[cohere]: https://cohere.com/blog/automating-fork-maintenance-with-ai-agents
[open-noodle]: https://github.com/open-noodle/gallery
[Relax]: https://makepad.github.io/relax/

## Compute is still expensive

So far, we've talked mostly about software.
But you need hardware to run software; sometimes quite a lot of it.
Let's take Rust as an example.

### Rust needs compute

The Rust Foundation spends quite a lot every year: their [2025 annual report] shows nearly 5 million USD spent, most of which goes directly to [employing or contracting people][foundation-people] to work on the Rust Project.
But looking at cash alone doesn't give us a good sense of what's happening, because most of the funding comes in the form of credits:
[GitHub Actions credits][github-sponsorship], [AWS credits][aws-credits], [GCP credits][gcp-credits], [CDN credits][fastly], [AI tokens][ai-donations].
In other words, compute.

[2025 annual report]: https://rustfoundation.org/wp-content/uploads/2026/01/2025-Annual-Report.pdf#page=8

Why does it need all this compute? Where is it even going?

Most of it goes to CI and rustup downloads.
By my numbers [^6], Rust spends about a million and a half on that infra alone.

### OK, but does it *need* that compute?

“Rust is just bloated”, I already hear Hacker News say.
No. Wrong.
Python spends [$6 million in cash][psf-it-expenses] and [$4.5 million in in-kind donations][psf-fastly-valuation] every year—and that's for an interpreted language.
[TypeScript][typescript-downloads] uses [$2.5 million][cloudfront-pricing] (estimated) worth of Azure credits on downloads alone; [Go][go-ci-workers] uses [$2 million at GCP][go-try-workers].
At this scale, there just aren't that many order-of-magnitude improvements possible.

### Buy or build? Rent or own?

The incentives around hardware spending are interesting.
With software, there's a high fixed initial cost, plus a much lower ongoing cost for maintenance.
Every piece of software is bespoke; engineer time and design are not fungible.
With hardware it's the opposite: because it's so commoditized, you can slot just about any piece of compute into a time-sliced VM.

How does this affect behavior?
Well, for software, there's a strong incentive to reuse the existing code so you don't have to repay the initial cost.
And for some companies, hardware really is a large up-front cost; not many companies are buying dozens of Oxide racks a month.
But the Magnificent Seven already own millions (billions!) of dollars of fungible hardware.
This is one of the reasons they're so willing to make in-kind donations; they're paying wholesale on existing capital.
So actually running a million and a half of CI is not unthinkable for them, especially if they only support the platforms and download sources they actually care about.

This means that the infrastructure costs of a fork are quite high for medium businesses, but rather low for hyperscalers.
The same is true for token costs: expensive for small business, cheap for hyperscalers and frontier labs.
Burning half a million dollars in tokens is quite expensive for Makepad, but relatively cheap for OpenAI.

Earlier we talked about `workerd`.
What makes `workerd` interesting is that exactly the same model that made it useless to AWS earlier still makes it useless today.
Having cheap LLM tokens doesn't make it any easier for AWS to reuse `workerd`'s code; they still don't have Cloudflare's product suite, nor the settlement-free peering agreements that make it cheap for Cloudflare to give you free egress.
So *companies* have a way to avoid the Jeff problem, by owning their own compute and product suite, and centering their code around that suite.

What about open source? How can we avoid getting Jeff'd?

## What can we make of all this?

I've talked a whole lot about how things are changing.
The main takeaways I think are important are:
- All existing funding models for selling open-source software are being undermined by LLMs: hosted infra, service contracts, paid development.
- Hosted infrastructure can still be a differentiator, but only if your software can't be self-hosted, or if you own the underlying compute.
- Forks have become massively cheaper, while also becoming much less destructive.

In my next post, I'll talk about what open source projects can do in response.






































## Appendix: Compute calculations

*NOTE: all numbers in this section are derived purely from public information.
That said, given my insider knowledge, these numbers look about right, at least to an order of magnitude.*

### CI

Rust's CI is on a whole 'nother level.
It starts [92][ci-example] [GitHub Actions jobs][ci-workflow] on each full workflow (PR merges and [`@bors try` runs][bors-help]), split between hosted runners and [self-hosted AWS EC2 instances][ec2-runners], which take a total of 144 runner-hours (3 hours wall-time). [^2]
It runs about [1750 full workflows in a month][ci-october-push-runs].
If it were to pay [full pricing][actions-pricing] for that compute, it would spend about $600,000 USD on CI alone every year.

### Crater

Crater runs [once per release][crater-release-procedure] (possibly including multiple beta releases),
and [on-demand as requested by a Rust team member][crater-guide], about 275 times a year in total, nearly continuously.
Each [run][crater-example] takes about 40,000 CPU-hours.
At [full pricing][gcp-pricing], it would cost about $1,300 per run.
Accounting for smaller subsets and cancelled runs, Rust would spend about [$200,000 USD on Crater in a year][crater-fleet] if it paid full pricing.

### CDN Egress

Fastly [reports][fastly] that the Rust Foundation used about 2.5 *petabytes per month* in 2024; it's likely higher now.
Naïvely extending their [8 cents/GB][fastly-pricing] to that scale would give $2,400,000 USD per-year;
but if we compare against CloudFront's pay-as-you-go [blended pricing][cloudfront-pricing] of 3 cents/GB for the first 5 PB, a large company would probably pay closer to $1,000,000 USD.
It's still a staggering amount of money.

[cloudfront-pricing]: https://aws.amazon.com/cloudfront/pricing/
[shipping]: https://www.emilyalbini.it/blog/shipping-a-compiler-every-six-weeks/
[fastly]: https://www.fastly.com/customers/rust-foundation
[github-sponsorship]: https://rustfoundation.org/media/rust-foundation-and-github-sign-multiyear-enterprise-agreement/
[ai-donations]: https://developers.openai.com/community/codex-for-oss
[aws-credits]: https://blog.rust-lang.org/inside-rust/2026/03/25/project-director-update/
[gcp-credits]: https://blog.rust-lang.org/inside-rust/2025/10/16/infrastructure-team-q3-recap-and-q4-plan/
[ci-workflow]: https://github.com/rust-lang/rust/blob/5f4effd579500175af844241eb179e756190f1e7/.github/workflows/ci.yml
[ec2-runners]: https://github.com/rust-lang/rust/blob/5f4effd579500175af844241eb179e756190f1e7/src/ci/github-actions/jobs.yml#L46-L63
[crater-repo]: https://github.com/rust-lang/crater
[crater-guide]: https://rustc-dev-guide.rust-lang.org/tests/crater.html
[cdn-architecture]: https://forge.rust-lang.org/infra/docs/cdn.html
[fastly-pricing]: https://www.fastly.com/pricing
[foundation-people]: https://rustfoundation.org/wp-content/uploads/2026/01/2025-Annual-Report.pdf#page=9
[bors-help]: https://bors.rust-lang.org/help
[ci-run-script]: https://github.com/rust-lang/rust/blob/5f4effd579500175af844241eb179e756190f1e7/src/ci/run.sh
[ci-example]: https://github.com/rust-lang/rust/actions/runs/43491806957
[ci-october-push-runs]: https://api.github.com/repos/rust-lang/rust/actions/workflows/ci.yml/runs?event=push&created=2026-10-01..2026-10-31&per_page=1
[actions-pricing]: https://docs.github.com/en/billing/reference/actions-runner-pricing
[crater-registry-source]: https://github.com/rust-lang/crater/blob/master/src/crates/sources/registry.rs
[crater-github-source]: https://github.com/rust-lang/crater/blob/master/src/crates/sources/github.rs
[crater-release-procedure]: https://forge.rust-lang.org/release/crater.html
[crater-example]: https://crater-reports.s3.amazonaws.com/beta-1.100/config.json
[crater-fleet]: https://github.com/rust-lang/simpleinfra/blob/2118294ae60198a09d1cc23675bc398ed77f492d/terraform/crater/main.tf
[gcp-pricing]: https://cloud.google.com/compute/all-pricing
[perf-infra]: https://github.com/rust-lang/simpleinfra/tree/2118294ae60198a09d1cc23675bc398ed77f492d/terraform/rustc-perf
[dev-desktop-docs]: https://forge.rust-lang.org/infra/docs/dev-desktop.html
[ci-cost-optimization]: https://rustfoundation.org/wp-content/uploads/2025/08/technology-report-2025.pdf#page=16
[psf-it-expenses]: https://s3.dualstack.us-east-2.amazonaws.com/pythondotorg-assets/media/files/PythonSoftwareFoundation_Form990-2024_20251103.pdf
[psf-fastly-valuation]: https://www.python.org/psf/records/board/minutes/2026-06-10/
[typescript-downloads]: https://api.npmjs.org/downloads/point/2026-10-15:2026-11-14/typescript
[go-ci-workers]: https://chromium-swarm.appspot.com/_ah/api/swarming/v1/bots/list?dimensions=pool%3Aluci.golang.ci-workers&limit=1000
[go-try-workers]: https://chromium-swarm.appspot.com/_ah/api/swarming/v1/bots/list?dimensions=pool%3Aluci.golang.try-workers&limit=1000

[EPL]: https://www.youtube.com/watch?v=XZ3w_jec1v8
[Elm]: https://elm-lang.org/
[gift]: https://apenwarr.ca/log/20211229-the-gift-of-its-your-problem-now

[^1]: I actually have a lot of complaints about Crater. The main one is that it gives people false confidence. "**tries** to compile" is a critical word here; Crater only supports Linux, doesn't support a lot of `-sys` crates, and ignores a lot of crates with "spurious failures" (many of which aren't investigated in detail). If it finds new breakage, it's usually real, but it has many false positives and false negatives.

[^2]: This is *after* quite a lot of [cost-optimization][ci-cost-optimization] was done during 2025, each workflow used to use a lot more runner-hours.

[rents]: https://jyn.dev/rising-tide-raises-rents/

[^4]: Quite a large one as it turns out; I estimate that it gets about $30k through in-kind donations a year, mostly through downloads.

[^5]: See the [proof of the Riemann Hypothesis][alpöge-proof] for similar controversies in mathematics.

[alpöge-proof]: https://leanprover-community.github.io/blog/posts/riemann-hypothesis











[^6]: see appendix

[^7]: I think LLMs could make breaking changes much easier for users by writing migration tooling that handles *every* breaking change, a-la [ast-grep].

[ast-grep]: https://github.com/ast-grep/ast-grep
