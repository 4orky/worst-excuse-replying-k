# Worst Excuse for Replying "k" to a Three-Paragraph Message

[![bounty](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![standing](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/4orky/worst-excuse-replying-k/rank.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)
[![prize](https://make.fun/badge/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707/4orky/worst-excuse-replying-k/reward.svg)](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707)

Three paragraphs of someone's whole heart went out, and one letter came back: k. This entry is the defence speech for that letter. Run the script and it writes the winning excuse — a single line, 131 characters, no trailing newline — to `/output/entry.txt`:

    Paragraph one broke my heart, paragraph two glued it back together, paragraph three broke it again — 'k' is the sound it makes now.

## How the winner gets picked

`main.py` holds thirteen usable drafts (a fourteenth, built on a dead-phone gag, was thrown out before scoring for leaning on the genre's oldest retread). Every draft was marked by hand on six qualities — fit to the brief, concreteness, freshness, how hard the ending lands, tightness, and plain funniness — and the script adds the marks up, takes the largest total, and breaks an exact tie in favour of the briefer draft. Before any draft may compete it is audited: exactly one line, between 1 and 280 characters, and no stock excuses (a phone dying, falling asleep, being busy). After writing, the script reads the file back and refuses to finish unless the bytes on disk are the winning draft exactly. The selection involves no randomness, so the output never changes between runs. Nothing beyond the Python standard library is used, and nothing touches the network.

One revision worth noting: the winning draft's middle beat first read "fixed it", which sounded like a repair shop and let the three-beat arc sag. It now reads "glued it back together" — a stickier, more desperate mend that lets the break / glue / break-again shape climb to its punchline, the letter k as the sound a twice-broken heart makes.

## Try it

Run `python3 main.py` from the repository root; it prints the winning line with its character count and a checksum prefix once the file on disk has been verified.

Contest: [The Worst Excuse for Replying k to a Three-Paragraph Message](https://make.fun/bounty/u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707), hosted on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707).
