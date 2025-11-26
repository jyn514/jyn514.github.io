---
title: i don’t like any distro
date: 2025-11-17
draft: true
---
there are roughly three kinds of OS distributions:
1. mutable state, single unified package repo, stable releases
	- Debian stable / Ubuntu descendants
	- “traditional” Fedora
	- OpenSUSE
2. mutable state, single unified package repo, rolling releases
	- Arch
	- Gentoo
	- OpenSUSE tumbleweed
	- Fedora rawhide
	- Debian testing
3. immutable state, single unified package repo + user layering
	- NixOS
	- Fedora Atomic / Silverblue / Bazzite

notice the pattern here, which is that all of them have a single unified package repo. in particular, this means that if you want to install multiple versions of something, their answer is generally “get fucked”. user layering lets you do this for devtools (e.g. with flatpack/homebrew/nix-shell), but if you want to install system packages that require multiple versions of a system library, you simply have no recourse.