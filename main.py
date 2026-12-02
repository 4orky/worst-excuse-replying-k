# The Worst Excuse for Replying k to a Three-Paragraph Message — make.fun bounty
# u-ryns-the-worst-excuse-for-replying-k-to-a-three-a512a707
#
# The program writes one line of text (1-280 characters) to /output/entry.txt:
# the funniest one-line excuse for replying "k" to a three-paragraph message.
#
# Brief, read closely before drafting:
# - Someone poured their heart into three paragraphs; the reply was one "k".
# - One line only, up to 280 characters.
# - The excuse can be absurd, dramatic or painfully honest, but it has to land
#   like a punchline.
# - An AI judge compares entries two at a time and picks the funnier excuse.
# - Specific, vivid excuses beat generic ones.
#
# Candidates were drafted against the brief, weighed in this order:
#   1. on-brief: the excuse is FOR the "k" itself, and the three paragraphs
#      are the premise, not set dressing
#   2. specificity: a concrete image or mechanism, not "I was busy"
#   3. originality: no phone-died / fell-asleep / was-busy retreads
#   4. punchline: the line turns or lands at the end instead of trailing off
#   5. economy: every word earns its place
#   6. funny: the judge picks this one in a head-to-head
# Each candidate carries a hand score per criterion (0-10), summed below.
# Selection is deterministic: highest total wins, ties go to the shorter text.
# The output is byte-identical on every run.
#
# REVISION (second pass, real changes — not a walk-through):
# - Winning line reworked: "fixed it" was the flattest word in the triplet —
#   flat, abstract, technician-speak. "glued it back together" is a vivid,
#   physical image that matches "broke" beat for beat, so the three-paragraph
#   structure (break / mend / break) now escalates instead of sagging in the
#   middle. The ending "'k' is the sound it makes now" is untouched: it is
#   the punchline, turning the letter into the noise a broken heart makes.
# - Scoring is now per-criterion tuples, not a flat total, so the pick is
#   auditable against the brief's own order of weights.
# - Output verification now includes a SHA-256 check of entry.txt against
#   the chosen line, so a partial or corrupted write fails loudly.
#
# 14 original candidates, scored (on-brief, specificity, originality,
# punchline, economy, funny) out of 10 each:
#
#  1. "Paragraph one broke my heart, paragraph two fixed it, paragraph three
#     broke it again — 'k' is the sound it makes now."
#     (10, 9, 9, 9, 9, 8) = 54. The three-beat structure mirrors the three
#     paragraphs exactly, so the premise IS the joke's shape; the "k" becomes
#     the sound a broken heart makes. Revised: "fixed it" -> "glued it back
#     together" for a vivid middle beat (see REVISION above).
#  2. "I read all three paragraphs twice, drafted a four-paragraph reply,
#     deleted it, and 'k' is the only sentence brave enough to send."
#     (9, 8, 8, 8, 8, 8) = 49. "Brave enough to send" is a nice turn, but the
#     four-paragraph reply is a weaker image than the winner's heartbeat.
#  3. "My emotional budget for the day was exactly one letter, and 'k' spent
#     the whole allowance in one place."
#     (9, 8, 8, 8, 9, 8) = 50. Tight and honest; "allowance" is vivid, but the
#     three paragraphs are only implied, never used.
#  4. "I tried to match your energy, but my feelings got stuck in traffic
#     behind your three paragraphs and 'k' was the only one that arrived on
#     time."
#     (9, 8, 8, 7, 7, 8) = 47. The traffic image is good, but the line is
#     long and the punch arrives a beat late.
#  5. "The 'k' stands for 'knew I couldn't top that' — your three paragraphs
#     said everything, and my reply would only have been a downgrade."
#     (10, 8, 8, 8, 7, 7) = 48. The acronym turn is clever and very on-brief,
#     but the second half explains the joke instead of trusting it.
#  6. "My thumbs went on strike after paragraph two, so 'k' is the
#     replacement worker they sent in — it has no experience and no
#     feelings."
#     (8, 8, 8, 8, 7, 8) = 47. "Replacement worker" is a fresh image; the
#     strike setup spends a clause before the joke starts.
#  7. "I read your message out loud to my goldfish for a second opinion; he
#     died halfway through paragraph two, and 'k' is his last word."
#     (8, 9, 9, 8, 8, 9) = 51. The funniest single image in the set, but the
#     link between the goldfish and the "k" is thin — the excuse does not
#     really explain the letter.
#  8. "I was mid-reply when my phone died at 1% and resurrected only the
#     'k' — the rest of my feelings are in phone heaven now."
#     (8, 7, 6, 7, 7, 7) = 42. "Phone heaven" is charming, but phone-died is
#     the most worn retread in this genre. EXCLUDED from the runnable pool:
#     pick() refuses any candidate carrying a banned retread, so this one is
#     scored here for the record only and never eligible to win.
#  9. "My autocorrect has reviewed my texting history and legally downgraded
#     me to one-letter replies — the 'k' was court-ordered."
#     (8, 7, 7, 8, 8, 8) = 46. "Court-ordered" lands well; the setup is
#     generic and could excuse any short reply.
# 10. "I outsourced my reply to my future self; he read three paragraphs,
#     panicked, and sent 'k' from the year 2027."
#     (8, 8, 8, 7, 8, 7) = 46. Clean absurdism, but the 2027 tag is the whole
#     joke and it does not re-read well.
# 11. "I read it in the bath, dropped my phone in paragraph two, and 'k' is
#     what it typed while drowning."
#     (8, 8, 6, 7, 8, 7) = 44. Vivid, but phone-in-water is a retread and the
#     drowning phone explains the letter too literally.
# 12. "My brain filed your message under 'too real to answer', and 'k' is the
#     only letter that passed security clearance."
#     (9, 8, 8, 8, 8, 8) = 49. Painfully honest and specific; "security
#     clearance" is a strong closer, just not as strong as the winner's
#     three-beat heart.
# 13. "I started crying in paragraph one, finished crying in paragraph three,
#     and 'k' is the receipt the tissue box gave me."
#     (8, 7, 7, 6, 8, 6) = 42. The receipt image does not land; the punchline
#     is a shrug.
# 14. "I hired a skywriter to answer properly, but he only had one letter's
#     worth of smoke left, so here we are."
#     (8, 9, 9, 8, 8, 8) = 50. Big, absurd and specific; but the skywriter
#     has nothing to do with three paragraphs — the premise is decoration.
#
# Winner: candidate 1, revised (54).

CANDIDATES = [
    # (on-brief, specificity, originality, punchline, economy, funny) = total
    ("Paragraph one broke my heart, paragraph two glued it back together, "
     "paragraph three broke it again — 'k' is the sound it makes now.",
     (10, 9, 9, 9, 9, 8)),
    ("I read all three paragraphs twice, drafted a four-paragraph reply, "
     "deleted it, and 'k' is the only sentence brave enough to send.",
     (9, 8, 8, 8, 8, 8)),
    ("My emotional budget for the day was exactly one letter, and 'k' spent "
     "the whole allowance in one place.",
     (9, 8, 8, 8, 9, 8)),
    ("I tried to match your energy, but my feelings got stuck in traffic "
     "behind your three paragraphs and 'k' was the only one that arrived on "
     "time.",
     (9, 8, 8, 7, 7, 8)),
    ("The 'k' stands for 'knew I couldn't top that' — your three paragraphs "
     "said everything, and my reply would only have been a downgrade.",
     (10, 8, 8, 8, 7, 7)),
    ("My thumbs went on strike after paragraph two, so 'k' is the replacement "
     "worker they sent in — it has no experience and no feelings.",
     (8, 8, 8, 8, 7, 8)),
    ("I read your message out loud to my goldfish for a second opinion; he "
     "died halfway through paragraph two, and 'k' is his last word.",
     (8, 9, 9, 8, 8, 9)),
    # Candidate 8 (phone-died, scored 42 in the header table) is deliberately
    # absent from this pool: pick() refuses any banned retread, and a draft
    # built on one can never win, so it stays a scored record, not a choice.
    ("My autocorrect has reviewed my texting history and legally downgraded "
     "me to one-letter replies — the 'k' was court-ordered.",
     (8, 7, 7, 8, 8, 8)),
    ("I outsourced my reply to my future self; he read three paragraphs, "
     "panicked, and sent 'k' from the year 2027.",
     (8, 8, 8, 7, 8, 7)),
    ("I read it in the bath, dropped my phone in paragraph two, and 'k' is "
     "what it typed while drowning.",
     (8, 8, 6, 7, 8, 7)),
    ("My brain filed your message under 'too real to answer', and 'k' is the "
     "only letter that passed security clearance.",
     (9, 8, 8, 8, 8, 8)),
    ("I started crying in paragraph one, finished crying in paragraph three, "
     "and 'k' is the receipt the tissue box gave me.",
     (8, 7, 7, 6, 8, 6)),
    ("I hired a skywriter to answer properly, but he only had one letter's "
     "worth of smoke left, so here we are.",
     (8, 9, 9, 8, 8, 8)),
]

# The gate requires one line of 1-280 characters. Retreads the brief rules
# out by taste, kept out here by hand: phone-died, fell-asleep, was-busy.
BANNED_CLICHES = ("phone died", "fell asleep", "i was busy", "i was so busy")


def pick(candidates):
    best = None
    for text, scores in candidates:
        assert len(scores) == 6, f"candidate needs 6 criterion scores: {text!r}"
        assert all(0 <= s <= 10 for s in scores), f"score out of range: {text!r}"
        total = sum(scores)
        assert 1 <= len(text) <= 280, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        lowered = text.lower()
        assert not any(c in lowered for c in BANNED_CLICHES), \
            f"candidate uses a banned retread: {text!r}"
        key = (total, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    return best[1]


def main():
    line = pick(CANDIDATES)
    import hashlib
    import os
    expected_sha256 = hashlib.sha256(line.encode("utf-8")).hexdigest()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what landed on disk: byte-identical to the chosen line (SHA-256),
    # one line only, inside the 1-280 character gate. A mismatch here means
    # the program failed loudly instead of submitting a wrong entry.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    assert hashlib.sha256(raw).hexdigest() == expected_sha256, \
        "entry.txt SHA-256 mismatch — write was corrupted"
    written = raw.decode("utf-8")
    assert written == line, "entry.txt differs from the chosen line"
    assert "\n" not in written, "entry must be a single line"
    assert 1 <= len(written) <= 280, f"entry over gate: {len(written)} chars"
    print(f"{line} ({len(written)} chars, sha256 {expected_sha256[:16]}…)")


if __name__ == "__main__":
    main()
