---
title: "Open Source projects are both gifts and transactions"
date: 2026-12-09
description: "You can hate companies but you can't ignore them"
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

{% quote(author="apenwarr", username=true, url="https://apenwarr.ca/log/20211229-the-gift-of-its-your-problem-now") %}

The burning question for us today, as we enjoy the (hopefully) peak of late-stage capitalism, is: …but where will the donations come from?

{% end %}

## Being ambitious requires funding

There is a talk I absolutely adore called [“The Economics of Programming Languages”][EPL],
given by Evan Czaplicki, creator of the [Elm] programming language.
It has some great quotes. For example:
> We don't talk about the money part. [...] Because we never talk about these huge flows of money and what they're getting us, we have the same expectations [of projects developed by Google and projects developed for free] in both cases. People say to you as a language designer, “Why isn't this happening?” Well, I don't have 400 million dollars! I'm sorry! How did we get to this place where the expectations match but the situation is so different?

People who work on open source are, for the most part, volunteers.
Volunteering doesn't mean they're all poor—sometimes they work at large tech companies that pay them a handsome salary—but it does mean that they are often not getting dedicated time for their open-source work.
Their work is a gift to the open-source community, and specifically to the project they're working on.

In order to keep giving that gift, they need food and shelter. [^3]
Often this comes from the community itself.
Someone who works on Elm, or Clojure, or Rust, can often get a job applying that language to Business Purposes.
However, Business Purposes tend to not include work on the language itself.
So we have a constant tension: In order to do work on the language, people need money, but to get that money, they need to do professional work that takes up their time.

### Particularly, Rust requires funding

Some OSS projects are able to exist without dedicated funding, through 10% open-source time or other volunteer work.
Ripgrep, for example, is not funded, and yet works and works well.
Others, like dotfile repos, are not really OSS in the traditional sense but closer to "source-available"; they don't need funding either.

Rust, however, definitely does.
Allocator API, the Never type, async-fn-in-trait, the trait-solver rewrite, and many many other features would never have been stabilized without contributors being paid to work on them full-time [^4].
Matklad talks more about this in his [post on Rust in 2021][matklad-2021], where he says:
> This experience [building Rust-Analyzer] taught me that there’s a great deal of a difference between the work done by the community, and the work done during paid hours. To put it bluntly, a small team of 2-3 people working full-time on a specific project with a long time horizon can do a lot … I have a nagging feeling that the imbalance between community and paid hours can affect the quality of the technical artifact, and not just the speed of development.

Maybe an unfunded Rust could exist, as a community of hobbyist programmers.
But I don't think it would be able to create a reliable, ambitious, industrial language that continuously improves.
And *building that language* is my goal in working on Rust.
If creating a community around a high-quality technical product were my only goal, I would have kept working on [saltwater] all those years ago.
I work on Rust because I want to affect the world, because I really do believe that Rust can make people safer and help build tools that are reliable and fast.
Rust is a work of artisanship, but it is not artwork.

[matklad-2021]: https://matklad.github.io/2020/09/12/rust-in-2021.html#Funding-Teams-to-Work-on-Rust

## You cannot pay for free software

I think most people would agree that open-source projects are underfunded for the amount that the world economy depends on them.
But there's a small problem, which is that you actually *can't* fund them.
As `@apenwarr`, founder of Tailscale, [says][gift]:

> When you try to pay for gifts, it turns the whole gift process into a transaction. It stops being a gift. It becomes an inefficient, misdesigned, awkward market.
>
> [...]
>
> So it is with free software. You literally cannot pay for it. If you do, it becomes something else.
>
> This is why we have things like the Linux Foundation, where the idea is you can give a gift because you appreciate and want to support Linux (and ideally you are a rich megacorporation so your gift is very big), but it dilutes the influence of that money through an organization that supposedly will not try to influence the gift of Linux that was already happening.
> [...]
>
> If you wanted to pay someone to fix some software, you didn't want a gift. You wanted a company.

And there are such companies!
Ferrous Systems, Hexcat, and Tweede golf, as well as many teams at large tech companies, employ people to work on the Rust toolchain.
But because these are companies, their contributions are *focused*.
They do the work that a customer (external for small companies, internal for large companies) wants them to do.
Sometimes they can convince their client that a bit of open-source work is in the customer's own best long-term interests, and really the client should pay for it even if they hadn't thought of it originally.
But usually they are doing contract work specified by a customer.
Most of the maintenance work—the work that allows the project to exist in the first place—remains volunteer work.
In other words, a gift.

So, we end up in this strange world:
Rust is not a gift alone, because there are people funded to work on it.
But it's not a transaction alone, because there are people working on it without funding.

## What exactly is being transacted?

When companies pay the Foundation, or pay directly, what exactly are they paying for?
"For the gift of Rust"—but what exactly is that gift?
Well, whatever the people working on the language decide it is.

Often, those decisions align with corporate needs.
The Rust Project and various companies generally agree that memory safety and testing are important, better performance and compile times are good, and crates.io and static.rust-lang.org should be up all the time.

Sometimes, they don't.
For example, Makepad, a UI framework, very much cares about hot-reloading, and the Rust Project, as shown by its actions over the last decade, does not.
There are other examples, such as MC/DC, daemonized compilation, and a stable ABI.
For all these, the use cases are somewhat specialized, and the Project just hasn't decided it wants to work on them.

In these cases, simply donating more to the Foundation isn't going to help anything.
There's no maintainer working on these in the first place, and even if you dedicate engineer time to the work, [there's no one reviewing it on the other end][goals-post].
These are unmet needs.

[goals-post]: https://rustfoundation.org/media/goals-a-pathway-to-funding-the-rust-programming-language/#:~:text=Why%20are%20things%20bad%20for%20companies

A language can survive a few unmet needs.
[Part of the job of an open-source maintainer is to know when to say no][how-to-maintain].
But it needs to balance one kind of long-term sustainability, of the language and codebase, with long-term sustainability of the funding.
Otherwise, [companies will stop donating][why-should-we-care], because they don't like the gift they're receiving.

[why-should-we-care]: ../rust-needs-to-decentralize/#why-should-we-care
[how-to-maintain]: https://jyn.dev/how-to-maintain-an-open-source-project/

And this is one of the things that sometimes frustrates me about attitudes within the Project:
People treat feature requests from companies as demands, as attempts to turn a gift into a transaction.
But your work is not a gift if you are paid to do it!
The funding is filtered through the Foundation or through your employer or through whoever else, but it is still a transaction; you are exchanging services for wages.
Not everyone gets funding, for which I'm very sorry; and for *those* people, their work is a gift and they can have whatever attitude they like.
But Rust, as a community, cannot expect to ignore companies altogether and still get funding.

## Conclusion

So companies need Rust to accomplish their own ends.
And Rust needs companies for funding.
And contributors need funding if they want to work on ambitious projects.
And that funding, in turn, comes from meeting the needs of the language's users, from making things that are *useful* to people, not just beautiful technical artifacts.
And that all means that Rust cannot ignore industry while remaining the same community it is today.

That doesn't mean that Rust needs to embrace AI and turn the compiler into LLM slop.
It does mean that if people tell us something is wrong, we should listen.
In the next few posts, I'll talk about what I think is wrong and what we can do about it.

[saltwater]: http://github.com/jyn514/saltwater
[EPL]: https://www.youtube.com/watch?v=XZ3w_jec1v8
[Elm]: https://elm-lang.org/
[rents]: https://jyn.dev/rising-tide-raises-rents/
[gift]: https://apenwarr.ca/log/20211229-the-gift-of-its-your-problem-now

[^3]: I don't want people's food and shelter to be [dependent on the labor they do][rents] being useful to capital interests.
     But in this fallen world we live in, they are.


[^4]: Rust also needs funding for its CI and other infrastructure. I'll talk about this more in the next post.
