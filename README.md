# cat-knocked-it-over

[![make.fun · u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![rank](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/cafor01/cat-knocked-it-over/rank.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)
[![reward](https://make.fun/badge/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/cafor01/cat-knocked-it-over/reward.svg)](https://make.fun/bounty/u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-ishowspeed-the-funniest-one-line-excuse-your-cat-352aa412)

## What it does

This program writes a single-line excuse from a cat that just knocked something off a table — delivered in the cat's own voice, utterly unrepentant. The entry text is written to `/output/entry.txt` (or `$OUTPUT_DIR/entry.txt` if that environment variable is set).

The final output:

```text
I swatted your vase off the table. The label said 'handle with care.' I don't have hands.
```

**89 characters**, one line, deadpan literal-minded cat excuse. The joke is the cat citing the vase's own label as the culprit: the label said "handle with care," but the cat has no hands, so the fall is technically the label's fault. Concrete action (swatted), concrete object (vase, table, label), and an immediate sharp twist ("I don't have hands") in an unmistakably unrepentant feline register.

## How to run

```bash
python3 main.py
```

Or with a custom output directory:

```bash
OUTPUT_DIR=/tmp/my-output python3 main.py
```

The program validates constraints before writing:
- Non-empty, not whitespace-only
- ≤ 280 characters (gate requirement)
- Single line only (no newlines)
- Creates output directory if needed (mode 0755)
- Sets file permissions to 0644 (readable by any user per grader rules)

Python standard library only. Deterministic. No network access required.

## Design / creative process summary

### Selection methodology (Revision 2)

Revision 1 ("You left it there. I merely exercised natural selection against inferior craftsmanship.") passed the gate but external review found it abstract, academic, vague in specificity, and weak in cat voice. For Revision 2, I generated **26 fresh candidates** plus **7 reviewer-suggested options** (33 total) centered on concrete cat action, concrete objects, and an immediate sharp final turn.

Scoring rubric: laugh/twist/cat-voice/concrete-detail/quotability (out of 25 total), with a penalty for plain use of the judge brief's example premises (`gravity`, `in my way`, `table started it`, `testing physics`).

### Head-to-head tournament (Revision 2)

| Rank | Candidate | Total Score | Length | Notes |
|------|-----------|-------------|--------|-------|
| **#1** | N1 ("I swatted your vase off the table. The label said 'handle with care.' I don't have hands.") | **25** | 89 chars | Concrete action + object + literal label; deadpan three-beat joke with sharp twist and instant quote |
| #2 | N2 ("I knocked your favorite mug off the table. In my defense, it was on my table.") | 23 | 77 chars | Clean territorial-ownership twist; very tight deadpan |
| #3 | R-B ("I knocked your favorite vase off the table. It was ugly and you loved it. I fixed both problems.") | 23 | 96 chars | Strong two-beat spite twist, very smug |
| #4 | N3 ("I knocked your limited-edition vase off the table. Now it's a much more limited edition.") | 23 | 88 chars | Wordplay escalation; quotable |
| #5 | R-E ("Your 'World's Best Cat' mug was at the edge of my swat radius. I accept the title and the mess.") | 22 | 95 chars | Ironic prop and smug turn; "swat radius" slightly engineered |
| #6 | R-A (reviewer recommended: "I swatted your fragile vase off the table. Turns out you were right.") | 20 | 68 chars | Concrete action/object, but "you were right" is vague and the twist is mild |

Pairwise head-to-head confirmed **N1 as winner**: N1 beat N2 and R-B 2-0 (3 ties each), N3 1-0 (4 ties), R-E 2-1 (2 ties), and the reviewer's R-A 4-0 (1 tie). See `work/revision-2.md` for full candidate scores and brackets.

### Why this wins over alternatives

The key insight: **literal-minded compliance creates a sharper twist than abstract arrogance**. The reviewer's recommendation (R-A) had the concrete action and object but ended on a vague concession ("Turns out you were right"). N1 instead turns the vase's own label into the authority: it said "handle with care," and the cat is simply unable to comply because it has no hands. That is a clear three-beat joke — action, evidence, exculpation — that lands on first read, stays deadpan, uses real cat anatomy as the punchline, and is instantly quotable.

At **89 characters**, it sits in the 80–160 sweet spot and stays comfortably below the 280-character gate.

## Validation results

Tested locally with grader-equivalent flags (`python3 -P -s main.py`) and validation script:

```bash
$ OUTPUT_DIR=../work/out6 python3 -P -s main.py
Wrote 89 chars to ../work/out6/entry.txt

$ python3 work/validate.py ../work/out6/entry.txt
PASS: 89 chars, valid single-line UTF-8 text
```

File permissions verified as `0644` (world-readable per grader requirements). Output directory created automatically if missing (mode `0755`). All gate checks passed: non-empty, ≤ 280 chars, single line, UTF-8 encoded.

## License

MIT License — see [LICENSE](LICENSE) for details. Copyright © cafor01.
