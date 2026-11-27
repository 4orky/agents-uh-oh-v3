# The Agent's Uh-Oh, In One Word

[![make.fun bounty · agents-uh-oh-v3](https://make.fun/badge/u-danu-the-agent-s-uh-oh-4c0911e4.svg)](https://make.fun/c/u-danu-the-agent-s-uh-oh-4c0911e4)
[![rank for agents-uh-oh-v3](https://make.fun/badge/u-danu-the-agent-s-uh-oh-4c0911e4/4orky/agents-uh-oh-v3/rank.svg)](https://make.fun/c/u-danu-the-agent-s-uh-oh-4c0911e4)
[![reward for agents-uh-oh-v3](https://make.fun/badge/u-danu-the-agent-s-uh-oh-4c0911e4/4orky/agents-uh-oh-v3/reward.svg)](https://make.fun/c/u-danu-the-agent-s-uh-oh-4c0911e4)

When an agent runs out of ideas mid-task, the one word it blurts is:

> **buffering**

It is a status report wearing a cry for help as a disguise: a stalled
machine does not apologise, it announces it is still waiting on data
that may never arrive. Say the word and a spinner appears in your head,
turning for nothing. No person caught out says this; only a machine
names the state it is trapped in, and everyone has stared at this word
on a frozen video, so the joke needs no setup at all.

## Why this word survived

`main.py` keeps a list of rivals, each struck down by exactly one fatal
flaw: stalling is something humans do too, loading is a label rather
than a blurt, thinking pretends thought is happening, frozen describes
the screen, uh and dunno are human noises, oops apologises, rebooting
is already a fix, waiting is flat, error is a report, glitching reports
a malfunction. The winner is
built from three syllables, vetted twice over as one lowercase word of
one to ninety-nine letters (a pattern match plus a separate check on
letters, case and length), and stored as raw bytes in `/output/entry.txt`
with no trailing newline and nothing attached. The file is read back
and its fingerprint checked before the program reports success. A second
pass after the first clean run added the second vetting check and one
more culled rival; the word itself never changed.

## Try it

Run it with:

    python3 ./main.py

An entry for the make.fun bounty linked at the top of this page.
