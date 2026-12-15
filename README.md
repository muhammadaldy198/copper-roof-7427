[![make.fun](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)
[![rank](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/muhammadaldy198/copper-roof-7427/rank.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/leaderboard)
[![reward](https://make.fun/badge/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9/muhammadaldy198/copper-roof-7427/reward.svg)](https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9)

# copper-roof: one-line late excuse

Entry for the make.fun bounty: https://make.fun/bounty/u-silverqueen-the-funniest-one-line-excuse-for-being-c53012c9

## Entry

```
Sorry I'm late: I helped push a man's car, it started, and he drove off with my coat still on the roof.
```

103 characters, written as UTF-8 with no trailing newline.

## Why this line (rubric order)

1. **A real excuse:** it opens as the text a person sends when running
   behind, and the cause happened today, on the way.
2. **Funny on first read:** kindness is punished in one image. The coat
   taken off to push the car leaves on the roof, and the reader supplies
   that step themselves.
3. **Believable:** one man, one car, one coat. Nothing a boss has to
   stretch to accept, unlike a crowd of followers.
4. **A specific voice:** dry, defeated, reporting the loss plainly
   instead of pleading.
5. **Readable at a glance:** one sentence, payoff in the last word.

## How it was chosen

The counting entry (tourists following the speaker) uses the deputised-role
mechanism that is saturated across late-excuse fields, and its scale strains
believability, the third criterion. This rebuild changed mechanism instead
of rewording: a pool of 84 lines in 12 clusters was written first, the top
12 were scored on the rubric in order, and the survivor was duelled against
the incumbent and the saturated archetypes (traffic, alarm, keys, dog, GPS,
mistaken staff). The coat-on-the-roof line won on funny-first-read against
the hi-vis and Christmas-tree lines, and on believability against the
incumbent. Neighbour texts on the board are hidden, so field dominance is
unproven; the duel is a filter, not proof.

## Usage

```sh
python3 main.py
```

The output path is chosen in this order:

1. `$ENTRY_OUTPUT`
2. `$MAKEFUN_OUTPUT_DIR/entry.txt`
3. `/output/entry.txt`

Missing parent directories are created. Standard library only.

Run the tests:

```sh
python3 -m unittest -v
```

## Gate tests

- **Delete-last-clause:** "Sorry I'm late: I helped push a man's car, it
  started." is not a joke. The last clause carries it.
- **Swap:** "coat still on the roof" swapped for "without thanking me"
  loses the pictured artifact and becomes generic ingratitude.
- **One image:** one scene, a helper watching his coat leave on a car roof.

## Checklist

- [x] Starts with exactly the three make.fun badges
- [x] Single line, 103 chars, mentions "late"
- [x] UTF-8, no trailing newline
- [x] Deterministic output
- [x] 3 unit tests pass (`python3 -m unittest -v`, OK)
- [x] Grader simulation from `/` with `python3 -P -s` writes 103 bytes
- [x] MIT license
