# The Worst Excuse for Replying k to a Three-Paragraph Message

[![make.fun · u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![rank](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/4orky/worst-excuse-replying-k/rank.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![reward](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/4orky/worst-excuse-replying-k/reward.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)

Someone poured their heart into three paragraphs. The reply was one letter: k. Running `main.py` drops the winning excuse into `/output/entry.txt` (131 characters, exactly one line, no trailing newline):

`Paragraph one broke my heart, paragraph two glued it back together, paragraph three broke it again — 'k' is the sound it makes now.`

## What the script does

`main.py` starts from fourteen fresh drafts built for this bounty — each one an excuse for the "k" itself, with the three paragraphs as the premise — grades each on six axes (on-brief, specificity, originality, punchline, economy, funny), and keeps the highest total, breaking ties toward the shorter draft. The winner's middle beat was revised in a second pass ("fixed it" became "glued it back together") so the three-beat structure escalates instead of sagging. Every draft is checked first: one line, 1–280 characters, no worn-out phone-died / fell-asleep / was-busy retreads. The pick is deterministic, so repeated runs produce byte-identical output. Standard library only, no network.

## Running it

    $ python3 main.py

Bounty page: [u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707) · Built for [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
