# Stage 3: how short can Kempe-chain certificates get?

Date: 2026-12-07. This note collects three measurements and one literature
check. Together they answer the question Stage 2 left open: can the
reducibility proofs for the 633 RSST configurations be *reorganised* into
something a person can check?

**Answer: no, not by reorganising.** Every way of sharing work that we could
define and measure leaves at least a hundred thousand statements, and the
realistic ones leave tens of millions of lines. A human-checkable proof of
reducibility needs a different kind of argument.

Nothing here is a proof. The numbers are measurements on the RSST list, made
with the scripts named below; bounds are bounds for the stated kind of
statement only.

## Vocabulary

- A *ring colouring* is a 4-colouring of the ring of a configuration, up to
  renaming colours. It is *good* once we know it cannot be the colouring a
  minimal counterexample induces on the ring.
- Good colourings come in *rounds* (Stage 2). Round 0: the colouring extends
  into the configuration. Round t: a Kempe-chain argument turns it into
  colourings of earlier rounds. A colouring of round t ≥ 1 is *removed*.
  Across the 633 configurations 29,991,189 colourings are removed and
  4,806,391 are of round 0.
- A *split* divides the four colours into two pairs. The *change edges* of a
  colouring are the ring edges whose ends lie in different pairs; they cut the
  ring into *arcs*. A *chain pattern* says which arcs are joined by Kempe
  chains outside the ring. A *swap set* is a union of arcs.
- A *step* settles one colouring: a split, and for every chain pattern a swap
  set that is allowed for that pattern and leads to a colouring already good.

## The ladder

| How the proof is organised | What is counted | All 633 | Compared with the line above |
|---|---|---|---|
| One line per colouring and chain pattern (Stage 2) | lines | 1,275,265,015 | |
| Patterns with the same swap grouped into one line | lines | about 161.6 million | 7.9× shorter |
| ... and identical steps shared between colourings | lines | about 116.5 million | 1.4× shorter |
| Floor for any proof with one step per colouring | lines | 59,982,378 | |
| One statement per *stretch family* (optimistic) | statements | 10.7 to 14.2 million | |
| One statement per *swap family* (very optimistic) | statements | 133,000 to 279,000 | |

The first three rows are real certificate formats or close to it. The last two
are thought experiments that count statements without asking how long the
proof of each statement would be.

## 1. Grouped lines

`src/stage3_grouping.py` → `results/stage3_grouping.csv`. Details in the log
entry "Grouped lines measured".

One line names a swap set and stands for every pattern that allows it. A
colouring then needs 2.3 lines (ring size 6) to 5.7 lines (ring size 14) on
average, where it needed up to 50. No colouring can do with fewer than 2,
which gives the floor in the table: two lines for each removed colouring.

## 2. Shared steps

`src/stage3_shared_steps.py` → `results/stage3_shared_steps.csv`

Two colourings with the same change edges have the same arcs and the same
chain patterns, so a step written for one can be read as a step for the other.
It is valid for the other if its swaps lead to good colourings there too. The
*reach* of a step is the number of colourings of the same round it settles.

| Ring size | Removed colourings | Reach (mean) | Colourings whose step settles nothing else | Lines if steps are shared | Gain over grouped lines |
|---|---|---|---|---|---|
| 6 | 15 | 1.5 | 73% | 27 | 1.3× |
| 8 | 725 | 1.4 | 68% | 1,726 | 1.2× |
| 10 | 52,570 | 1.7 | 56% | 147,311 | 1.3× |
| 12 | 2,758,115 | 2.0 | 50% | 9.0 million | 1.4× |
| 14 | 18,240,670 | 2.1 | 52% | 74.2 million | 1.4× |
| all | 29,991,189 | 2.0 | 52% | 116.5 million | 1.4× |

Exact for 51 configurations (ring size up to 10 and five of size 11); the rest
are estimates from 400 sampled colourings per configuration, scaled up as
(removed colourings) × mean(lines / reach). They are estimates, not bounds.

- **Half of all steps are one-offs.** The step that settles a colouring
  settles, on average, one other colouring of its round.
- Choosing the swaps to maximise the reach instead of minimising lines raises
  the reach only to 2.2 and costs twice the lines (237 million in all), so it
  does not pay.
- A step is usually also valid for colourings of *earlier* rounds: 22 on
  average, 26 at ring size 14. Those were settled before, by other steps. A
  different order of removal might use this. Even if it worked perfectly it
  would divide the count by about 20, leaving millions of lines. Not pursued.

## 3. Stretch families

`src/stage3_families.py` → `results/stage3_families.csv`

Fix the colours on a stretch of consecutive ring vertices. The *stretch
family* is every ring colouring that agrees with them there, whatever it does
elsewhere. This is the natural "if these ring vertices are coloured so, then
..." statement. The statement "every member is good" is available in the round
of its last member, and we let it settle those last members. A family
containing a colouring that is never good is unusable.

| | Colourings | Statements needed (lower bound to greedy cover) | Gain |
|---|---|---|---|
| Removed colourings (rounds ≥ 1) | 29,991,189 | 10,661,163 to 14,215,259 | 2.1× to 2.8× |
| Extendable colourings (round 0) | 4,806,391 | 1,786,932 to 2,407,699 | 2.0× to 2.7× |

The gain does not grow with ring size (1.9× to 2.2× from ring size 8 on).
The lower bound holds for *every* cover by stretch families under this rule:
it is the sum over colourings of 1 / (largest family that could settle it).

**Reading.** Knowing the colours on part of the ring almost never decides
when, or whether, a colouring is good. The rest of the ring matters. Stretch
families are a dead end.

## 4. Swap families

Same script. Fix a set E of ring edges. The *swap family* of E is every
colouring that has its change edges exactly at E for one of its three splits.
Kempe swaps never leave a swap family, so this is the largest set of
colourings that one self-contained chain argument can talk about.

Here we drop the rounds and ask only: how many swap families are needed to
contain every removed colouring?

| Ring size | Configurations | Removed colourings | Swap families needed | Per configuration (median of greedy cover) |
|---|---|---|---|---|
| 10 | 31 | 52,570 | 1,066 to 1,432 | |
| 12 | 175 | 2,758,115 | 23,587 to 68,420 | 412 |
| 13 | 194 | 8,509,696 | 41,208 to 58,099 | 299 |
| 14 | 137 | 18,240,670 | 61,010 to 137,637 | 1,012 |
| all | 633 | 29,991,189 | 133,194 to 279,234 | |

**Reading.** Suppose a whole swap family could be settled by one statement.
That is far more than we know how to do: the largest families hold over 3,500
removed colourings, removed over many rounds, each needing colourings from
*other* families to be good first. Even so, the 633 configurations would need
at least 133,194 statements, and a typical ring-14 configuration several
hundred. The lower bound holds for any proof in which each statement stays
inside one swap family.

## 5. A different list would not help

`notes/literature-ring-size.md`. No unavoidable set with largest ring below 14
is known, every unavoidable set must reach ring size 12, and ring-12
configurations already cost tens of thousands of grouped lines each.

## What this rules out, and what it does not

Ruled out, as far as measurement can rule anything out: a human-checkable
reducibility proof for the RSST list that consists of Kempe-chain steps on
ring colourings, however the steps are grouped, shared, or indexed by
stretches of the ring or by change edges.

Not ruled out:

- **Arguments that are not chain steps on single colourings.** For example
  counting arguments: the numbers of colourings of the outside graph, indexed
  by ring colouring, satisfy linear relations (Birkhoff and Lewis; Tutte), and
  a configuration might be reducible "because of one identity". Whether such
  identities exist in a short, structured form for these configurations is
  unknown to me. *Tested the same day: see `lemmas/L004-counting-relations.md`; small identities and the first two lemmas from them: `lemmas/L005-ring-8-by-identity.md`.
  It works for 30 of the 127 configurations with ring size at most 11, with
  large certificates, and gives a six-term proof for the Birkhoff diamond.*
- **Families that cut across both ring position and chain structure** in some
  way we did not think of.
- **A different order of removal** that lets steps reach further (§2). The
  ceiling of about 20× does not change the conclusion.
- **Statements about many configurations at once.** Everything here is per
  configuration. Stage 2 found 140 shapes and a degree-lowering pattern; a
  lemma covering a whole shape would divide the count by at most 633 / 140.

## Checks

- Grouped lines: see the log entry. Plain counts match Stage 2 exactly;
  greedy is within about 4% of the best possible for ring sizes 6 to 9.
- Stretch covers for configurations 1, 2, 3, 4 and 6 were re-derived from the
  definition on plain tuples: no chosen family contains a bad colouring, every
  good colouring is covered. The fast cover is within 6% of a one-at-a-time
  greedy cover (22 / 22, 55 / 54, 156 / 147, 86 / 82, 394 / 372).
- Shared steps for configurations 1, 2, 3 and (sampled) 6 were re-derived from
  the definition: 770 steps, each checked to cover every chain pattern, and
  each reach recounted by listing the whole swap family.
- The first two checks, for configurations 1 and 2, are part of
  `src/test_reducibility.py`.
- Not checked independently: the covers and reaches for ring sizes 10 to 14.
  They come from the same code as the small cases.
