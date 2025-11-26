#!/usr/bin/env -S cargo -Z script
---
package.edition="2024"
dependencies.scraper="*"
---
use scraper::{Html as H,Selector as S};
fn main(){let h=H::parse_document("<head><meta name=author content=jyn></head>");
	dbg!(h.select(&S::parse("meta[name=author]").unwrap()).next().unwrap().attr("content"));}
