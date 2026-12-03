"""One-letter replies, defended badly: an excuse picker for a make.fun bounty.

Bounty: u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707

The setup is a small tragedy of modern texting. One person typed three
full paragraphs, feelings and all, and the answer that came back was a
single character: k. This program's job is to stand up for that character
by choosing the funniest possible excuse for it, then writing the chosen
excuse, alone on one line, to /output/entry.txt.

How the choice gets made
------------------------
Every draft in DRAFTS is an excuse aimed at the "k" itself; the three
paragraphs are the situation each excuse has to answer for. Each draft
carries six marks, awarded by hand while the drafts were being written:

    brief_fit   does the excuse defend the k, with the paragraphs as cause?
    concrete    is there a real picture or mechanism, not a shrug?
    fresh       does it dodge the dead retreads (dead phone, dozed off,
                swamped at work)?
    landing     does the final clause turn the joke instead of trailing?
    tightness   could any word be cut without losing anything?
    laughs      would a pairwise judge pick it over a rival?

The marks are added up, the largest total wins, and an exact tie goes to
the briefer draft. Nothing here is random, timed or machine-dependent,
so the file on disk comes out identical on every run.

Second look at the winner
-------------------------
The winning draft originally read "...paragraph two fixed it..." in its
middle beat. "Fixed" is a repair-shop word, abstract and flat, and it let
the middle of the three-beat arc sag. It now reads "...paragraph two
glued it back together...": glue is sticky, desperate and visible, which
is exactly how a heart gets mended mid-conversation, and the arc
break / glue / break-again climbs instead of dipping. The last clause,
"'k' is the sound it makes now", survived the rewrite word for word,
because it is the joke: the letter stops being a reply and becomes the
noise a twice-broken heart emits.

Drafts, with marks (brief_fit, concrete, fresh, landing, tightness,
laughs) and the reasoning that went with them:

  * Heartbeat draft, marks (10, 9, 9, 9, 9, 8), total 54. Its three
    beats copy the three paragraphs one for one, so the shape of the
    message becomes the shape of the excuse. Winner; see the second
    look above for its one revision.
  * Four-paragraph reply draft, (9, 8, 8, 8, 8, 8), total 49. A whole
    reply written then deleted is a strong confession, and "brave
    enough to send" turns nicely, but the image stays abstract next
    to the winner's heartbeat.
  * Emotional budget draft, (9, 8, 8, 8, 9, 8), total 50. One letter
    as a whole day's allowance is tight and painfully plausible; it
    loses points because the three paragraphs never actually appear.
  * Traffic draft, (9, 8, 8, 7, 7, 8), total 47. Feelings stuck in
    traffic behind the paragraphs is a good picture, yet the sentence
    runs long and the laugh arrives a moment after it should.
  * Acronym draft, (10, 8, 8, 8, 7, 7), total 48. Reading "k" as
    "knew I couldn't top that" is as on-brief as it gets; the back
    half then explains the gag, which always costs more than it earns.
  * Strike draft, (8, 8, 8, 8, 7, 8), total 47. Thumbs on strike, a
    replacement worker with no experience and no feelings: fresh
    machinery, but the picket line takes a clause to set up.
  * Goldfish draft, (8, 9, 9, 8, 8, 9), total 51. The single funniest
    picture in the pool, a second opinion that dies mid-paragraph;
    held back only because the fish never quite explains the letter.
  * Autocorrect draft, (8, 7, 7, 8, 8, 8), total 46. A court-ordered
    downgrade to one-letter replies lands well; the machinery could
    excuse any short answer, not specifically this one.
  * Future-self draft, (8, 8, 8, 7, 8, 7), total 46. Outsourcing the
    reply to a panicking future self is clean nonsense; the 2027 tag
    is a single-use laugh.
  * Bath draft, (8, 8, 6, 7, 8, 7), total 44. A phone typing while it
    drowns is vivid, but a wet phone is a known retread and it makes
    the "k" an accident rather than a choice.
  * Security-clearance draft, (9, 8, 8, 8, 8, 8), total 49. "Too real
    to answer" is honest and the clearance closer is strong; it just
    cannot out-shape the winner's three beats.
  * Tissue-box draft, (8, 7, 7, 6, 8, 6), total 42. Crying through
    all three paragraphs sets up a receipt joke that never pays out.
  * Skywriter draft, (8, 9, 9, 8, 8, 8), total 50. One letter's worth
    of smoke is grand, absurd and precise; it loses because the
    skywriter has nothing to do with the three paragraphs at all.

One further draft was written and then thrown out of the pool before
scoring: a phone that died at 1% and resurrected only the "k", leaving
the rest of the reply in "phone heaven". The picture charms, but a dead
phone is the oldest excuse in this genre, so it is kept in DISCARDED
below as a record and is never allowed to win.
"""

from hashlib import sha256
from pathlib import Path

GATE_MIN = 1
GATE_MAX = 280
DESTINATION = Path("/output/entry.txt")

# Stock phrases that disqualify a draft on sight, however it scores.
STOCK_PHRASES = ("phone died", "fell asleep", "i was busy", "i was so busy")

# Each entry: the excuse text, then its six marks in the order
# (brief_fit, concrete, fresh, landing, tightness, laughs).
DRAFTS = (
    (
        "Paragraph one broke my heart, paragraph two glued it back "
        "together, paragraph three broke it again — 'k' is the "
        "sound it makes now.",
        (10, 9, 9, 9, 9, 8),
    ),
    (
        "I read all three paragraphs twice, drafted a four-paragraph "
        "reply, deleted it, and 'k' is the only sentence brave "
        "enough to send.",
        (9, 8, 8, 8, 8, 8),
    ),
    (
        "My emotional budget for the day was exactly one letter, "
        "and 'k' spent the whole allowance in one place.",
        (9, 8, 8, 8, 9, 8),
    ),
    (
        "I tried to match your energy, but my feelings got stuck in "
        "traffic behind your three paragraphs and 'k' was the only "
        "one that arrived on time.",
        (9, 8, 8, 7, 7, 8),
    ),
    (
        "The 'k' stands for 'knew I couldn't top that' — your three "
        "paragraphs said everything, and my reply would only have "
        "been a downgrade.",
        (10, 8, 8, 8, 7, 7),
    ),
    (
        "My thumbs went on strike after paragraph two, so 'k' is "
        "the replacement worker they sent in — it has no "
        "experience and no feelings.",
        (8, 8, 8, 8, 7, 8),
    ),
    (
        "I read your message out loud to my goldfish for a second "
        "opinion; he died halfway through paragraph two, and 'k' "
        "is his last word.",
        (8, 9, 9, 8, 8, 9),
    ),
    (
        "My autocorrect has reviewed my texting history and legally "
        "downgraded me to one-letter replies — the 'k' was "
        "court-ordered.",
        (8, 7, 7, 8, 8, 8),
    ),
    (
        "I outsourced my reply to my future self; he read three "
        "paragraphs, panicked, and sent 'k' from the year 2027.",
        (8, 8, 8, 7, 8, 7),
    ),
    (
        "I read it in the bath, dropped my phone in paragraph two, "
        "and 'k' is what it typed while drowning.",
        (8, 8, 6, 7, 8, 7),
    ),
    (
        "My brain filed your message under 'too real to answer', "
        "and 'k' is the only letter that passed security clearance.",
        (9, 8, 8, 8, 8, 8),
    ),
    (
        "I started crying in paragraph one, finished crying in "
        "paragraph three, and 'k' is the receipt the tissue box "
        "gave me.",
        (8, 7, 7, 6, 8, 6),
    ),
    (
        "I hired a skywriter to answer properly, but he only had "
        "one letter's worth of smoke left, so here we are.",
        (8, 9, 9, 8, 8, 8),
    ),
)

# Written, weighed (8, 7, 6, 7, 7, 7) = 42, then discarded: a dead
# phone is a banned retread, so this draft is a record, never a choice.
DISCARDED = (
    "I was mid-reply when my phone died at 1% and resurrected only "
    "the 'k' — the rest of my feelings are in phone heaven now.",
)


def inspect_draft(text, marks):
    """Refuse any draft that breaks the gate or leans on a stock phrase."""
    if len(marks) != 6:
        raise ValueError(f"draft needs exactly six marks: {text!r}")
    for mark in marks:
        if not 0 <= mark <= 10:
            raise ValueError(f"mark outside 0-10 for draft: {text!r}")
    if not GATE_MIN <= len(text) <= GATE_MAX:
        raise ValueError(f"draft length {len(text)} breaks the gate: {text!r}")
    if text != text.strip() or "\n" in text:
        raise ValueError(f"draft is not one clean line: {text!r}")
    folded = text.casefold()
    for phrase in STOCK_PHRASES:
        if phrase in folded:
            raise ValueError(f"draft leans on a stock phrase: {text!r}")


def choose_winner(pool):
    """Return the highest-scoring draft; exact ties go to the briefer one."""
    champion = None
    champion_rank = None
    for text, marks in pool:
        inspect_draft(text, marks)
        rank = (sum(marks), -len(text))
        if champion_rank is None or rank > champion_rank:
            champion = text
            champion_rank = rank
    return champion


def verify_written(expected_text):
    """Re-read the entry file and demand it match the winner byte for byte."""
    raw = DESTINATION.read_bytes()
    if raw != expected_text.encode("utf-8"):
        raise ValueError("entry.txt on disk is not the winning draft, byte for byte")
    decoded = raw.decode("utf-8")
    if decoded.splitlines() != [decoded]:
        raise ValueError("entry.txt must hold exactly one line")
    if not GATE_MIN <= len(decoded) <= GATE_MAX:
        raise ValueError(f"entry length {len(decoded)} breaks the gate")
    return decoded


def run():
    line = choose_winner(DRAFTS)
    digest = sha256(line.encode("utf-8")).hexdigest()
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_bytes(line.encode("utf-8"))
    written = verify_written(line)
    print(f"{line} ({len(written)} chars, sha256 {digest[:16]}…)")


if __name__ == "__main__": run()
