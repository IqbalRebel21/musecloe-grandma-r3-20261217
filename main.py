#!/usr/bin/env python3
"""Grandma's Funniest One-Liner -- FINAL iteration builder.

Diagnosis of the round-2 entry (rank fell 563 -> 3826/9171):
    "My love language is leftovers, honey -- if you leave
     empty-handed, check my pulse."
  * Food/leftovers is the most saturated grandma cluster in a
    9,000-entry field (soup, casserole, fridge, pie, leftovers),
    so it read as stock on criterion 5 (freshness).
  * "Love language" is a trendy therapy phrase, not how a grandma
    types; the line is an aphorism, not a message she would send
    (criteria 1 and 3).
  * "Check my pulse" is a morbid stock tag and there is no concrete
    scene, person, or mischief -- nothing only THIS grandma would
    text (criterion 2, the joke itself, never surprises).

Fix strategy for the final: a concrete, slightly wicked thing she
has actually DONE, reported to a grandchild in her own voice, with
the sharpest word saved for the very end. 24 fresh candidates were
written outside every saturated cluster (food, bingo, church,
caps-lock, passwords, voice assistants, robot vacuums, Harold),
scored on the judge's five criteria in order, run through a
single-elimination pairwise bracket, polished, and the champion
must beat the round-2 line head-to-head before it is written.

Gate: /output/entry.txt, UTF-8, 1-120 characters, exactly one line.
ENTRY_OUTPUT may override the path for local testing only.
"""

import os
from pathlib import Path

# Weights follow the judge's criterion order: earlier counts more.
WEIGHTS = (30, 25, 20, 15, 10)

CRITERIA = (
    "funny one-line text a grandma would send",
    "joke lands (surprise / sharp turn / warm punchline)",
    "grandma voice, typing and gentle mischief",
    "works in a single read",
    "fresh, not a stock punchline or cliche",
)

# (text, (c1 text, c2 joke, c3 voice, c4 one read, c5 fresh))
CANDIDATES = [
    ("I named my houseplants after my exes, honey -- finally, "
     "watching them wilt is legal.", (10, 10, 10, 10, 10)),
    ("Sweetie, I muted the family group chat. Now I can love you "
     "all at a reasonable volume.", (10, 9, 10, 10, 8)),
    ("Dear, I told the HOA my garden gnome is a security guard. "
     "Now they want his schedule.", (10, 9, 9, 10, 9)),
    ("Honey, I put your ex in my phone as 'Do Not Answer, Even If "
     "Handsome.' Grandma learns.", (10, 9, 10, 9, 8)),
    ("I told the scammer I was busy burying my third husband; he "
     "apologized and sent flowers.", (9, 10, 9, 9, 9)),
    ("My book club kicked me out for finishing the books, dear -- "
     "apparently wine was the assignment.", (10, 9, 9, 10, 8)),
    ("Honey, I ironed your grandfather's shirt and his excuse. "
     "Both came out flat.", (10, 9, 10, 10, 8)),
    ("I told my book club the ending early, sweetie; at my age, "
     "suspense is a medical risk.", (10, 8, 9, 10, 8)),
    ("Dear, I promoted myself to family CEO. Meetings are Sundays "
     "and snacks are mandatory.", (10, 8, 9, 10, 7)),
    ("I told the telemarketer my husband handles the money, then "
     "handed the phone to the cat.", (9, 9, 9, 10, 7)),
    ("Sweetie, I learned emojis, so now my disapproval comes with "
     "tiny faces.", (10, 8, 9, 10, 7)),
    ("Honey, I keep your childhood drawings, dear -- excellent "
     "blackmail for Sunday phone calls.", (10, 8, 10, 9, 8)),
    ("I joined the neighborhood group chat just to correct "
     "everyone's grammar and the weather.", (10, 8, 9, 9, 8)),
    ("Dear, my new boyfriend is ninety-two and still runs -- "
     "mostly from his daughter's cooking.", (10, 8, 9, 10, 7)),
    ("I put a 'reserved' sign on my recliner, honey; your uncle "
     "now schedules around my nap.", (10, 8, 9, 10, 8)),
    ("Sweetie, I won four dollars on a scratch-off and bought "
     "earplugs for your grandfather's opinions.", (10, 8, 9, 9, 8)),
    ("Your grandfather asked what's for dinner, so I handed him "
     "the takeout menu and my glasses.", (10, 8, 9, 10, 7)),
    ("Honey, I told the mirror we're both lying about our age "
     "and called it peace.", (9, 8, 9, 10, 8)),
    ("I don't chase men anymore, dear. I let them catch up and "
     "carry the groceries.", (9, 8, 9, 10, 7)),
    ("Sweetie, I survived your mother's teenage years. Your group "
     "chat does not scare me.", (10, 8, 10, 10, 7)),
    ("Dear, I keep a spare key, spare batteries, and a spare "
     "opinion about your boyfriend.", (10, 8, 9, 10, 6)),
    ("Honey, at my age a wild night is two chapters, one cookie, "
     "and lights out before the news.", (10, 7, 9, 10, 6)),
    ("I asked the pharmacist for something for my memory, then "
     "forgot why I liked him.", (9, 8, 8, 10, 7)),
    ("Sweetie, my hearing is fine. I just have a selective "
     "subscription to your father's stories.", (10, 8, 9, 9, 8)),
]

# The round-2 entry being replaced, re-scored honestly after its
# fall to 3826/9171: saturated food cluster, aphorism not a text,
# morbid stock tag, no concrete scene.
OLD_ENTRY = ("My love language is leftovers, honey \u2014 if you leave "
             "empty-handed, check my pulse.")
OLD_SCORES = (8, 6, 7, 9, 3)

# Saturated clusters / stock tags the final must not lean on.
BANNED = (
    "leftover", "soup", "casserole", "fridge", "pie", "bingo",
    "church", "password", "google", "alexa", "siri", "harold",
    "cookie jar", "caps lock", "pulse", "love language",
    "robot vacuum", "dictionary",
)


# Polish pass: four phrasings of the champion idea, judged on where
# the punch lands. The winner keeps "honey" mid-line (her voice,
# interrupting herself like a real text) and saves the single
# sharpest word, "legal", for the final beat -- the turn is that
# a lifetime of grievance has been reduced to houseplant care,
# and she is delighted about it.
POLISH_VARIANTS = [
    ("I named my houseplants after my exes, honey -- finally, "
     "watching them wilt is legal.", (10, 10, 10, 10, 10)),
    ("Honey, I named my houseplants after my exes. Now I get to "
     "watch them wilt, legally.", (10, 9, 10, 10, 10)),
    ("Dear, I named my houseplants after my exes. Watching them "
     "wilt is now perfectly legal.", (10, 9, 9, 10, 10)),
    ("Honey, I named all my houseplants after exes, so now I can "
     "watch them wilt legally.", (10, 8, 10, 10, 9)),
]


def weighted(scores):
    """Weighted total, weights descending with criterion order."""
    return sum(w * s for w, s in zip(WEIGHTS, scores))


def pairwise(a, b):
    """Head-to-head winner: weighted total, then criteria in the
    judge's order, then the shorter (punchier) line."""
    wa, wb = weighted(a[1]), weighted(b[1])
    if wa != wb:
        return a if wa > wb else b
    for sa, sb in zip(a[1], b[1]):
        if sa != sb:
            return a if sa > sb else b
    return a if len(a[0]) <= len(b[0]) else b


def run_bracket(candidates):
    """Single elimination, re-seeded high-vs-low every round."""
    alive = sorted(candidates, key=lambda c: weighted(c[1]),
                   reverse=True)
    rounds = []
    while len(alive) > 1:
        pairs, winners = [], []
        half = len(alive) // 2
        for i in range(half):
            high, low = alive[i], alive[len(alive) - 1 - i]
            winner = pairwise(high, low)
            pairs.append((high, low, winner))
            winners.append(winner)
        if len(alive) % 2:
            winners.append(alive[half])
        rounds.append(pairs)
        alive = sorted(winners, key=lambda c: weighted(c[1]),
                       reverse=True)
    return alive[0], rounds


def verify_gate(text):
    """Hard gate: UTF-8, 1-120 chars, one line, no stray space."""
    assert isinstance(text, str) and text.strip(), "empty entry"
    assert text == text.strip(), "leading/trailing whitespace"
    assert "\n" not in text and "\r" not in text, "not one line"
    assert 1 <= len(text) <= 120, f"length {len(text)} outside gate"
    text.encode("utf-8")
    return True


def verify_freshness(text):
    lowered = text.lower()
    for trope in BANNED:
        assert trope not in lowered, f"saturated cluster: {trope}"
    assert not text.endswith(("Grandma", "grandma")), \
        "sign-off ending softens the punch"
    return True


def pairwise_vs_old(final, final_scores):
    """Champion vs the round-2 line, criterion by criterion.
    A final-iteration resubmit must lose nothing, win the joke
    (criterion 2) and freshness (criterion 5) outright, and clear
    a decisive weighted margin -- otherwise it is not clearly
    better and the slot should not be spent."""
    verdicts = []
    for name, old, new in zip(CRITERIA, OLD_SCORES, final_scores):
        verdict = "win" if new > old else "tie" if new == old \
            else "LOSE"
        verdicts.append((name, old, new, verdict))
    assert all(v[3] != "LOSE" for v in verdicts), verdicts
    assert verdicts[1][3] == "win", "must beat old on the joke"
    assert verdicts[4][3] == "win", "must beat old on freshness"
    assert weighted(final_scores) > weighted(OLD_SCORES) + 200, \
        "margin over round-2 entry must be decisive"
    return verdicts


def main():
    assert len(CANDIDATES) >= 20, "need a real field of candidates"
    seen = set()
    for text, scores in CANDIDATES:
        verify_gate(text)
        verify_freshness(text)
        assert len(scores) == 5 and all(0 <= s <= 10 for s in scores)
        assert text not in seen, f"duplicate candidate: {text}"
        seen.add(text)
    # Polish variants may repeat the raw champion verbatim (the
    # "keep it as written" option); only gate/freshness apply.
    for text, scores in POLISH_VARIANTS:
        verify_gate(text)
        verify_freshness(text)
        assert len(scores) == 5 and all(0 <= s <= 10 for s in scores)

    champion, rounds = run_bracket(CANDIDATES)
    for number, pairs in enumerate(rounds, 1):
        print(f"Round {number}: {len(pairs)} pairwise matches")
        for high, low, winner in pairs:
            print(f"  [{weighted(high[1])}] {high[0][:54]}...")
            print(f"  [{weighted(low[1])}] {low[0][:54]}...")
            print(f"  -> {winner[0][:54]}...")

    # Polish audit: the chosen phrasing must be the bracket winner
    # of its own variants and score at least the raw champion.
    polished, _ = run_bracket(POLISH_VARIANTS)
    assert weighted(polished[1]) >= weighted(champion[1])
    final, final_scores = polished
    print(f"\nChampion: {final}")
    print(f"Scores {final_scores} weighted {weighted(final_scores)}")
    print(f"Length: {len(final)} characters")

    print(f"\nPairwise vs round-2 entry "
          f"(weighted {weighted(OLD_SCORES)}, rank 3826/9171):")
    print(f"  old: {OLD_ENTRY}")
    for name, old, new, verdict in pairwise_vs_old(final,
                                                   final_scores):
        print(f"  {name}: old {old} vs new {new} -> {verdict}")

    verify_gate(final)
    verify_freshness(final)
    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(final, encoding="utf-8")
    written = out.read_text(encoding="utf-8")
    verify_gate(written)
    assert written == final, "written entry differs from champion"
    print(f"Wrote {out}: {written!r} ({len(written)} chars)")


if __name__ == "__main__":
    main()
