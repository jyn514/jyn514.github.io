---
title: macOS syscall tracing with LD_PRELOAD and violence
date: 2025-10-27
draft: true
---
one may say, jyn, you’re not allowed to use DYLD_INSERT_LIBRARIES on system processes on macOS. to this i reply: have you considered *more* DYLD_INSERT_LIBRARIES? if you override execve then suddenly /usr/bin/bash can be /fuck/you/my/bash/now.