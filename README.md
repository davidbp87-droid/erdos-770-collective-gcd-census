# Erdős Problem #770: exact census of the collective-gcd threshold h(n) for n ≤ 100,000

> **Correction / citation update (2026-12-26).** Correction (submission lcbqyj): gap 29 occurs for the first time at n=15,695, not only at n=78,475. Any wording below giving 78,475 as the (first) occurrence is corrected. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


**Author:** David Balsa <davidbp87@gmail.com>
**Date:** 2026-12-25
**Outcome class:** PARTIAL (finite advance). This does not solve Erdős
Problem #770, does not decide any of its three questions, and is not
eligible for any prize (the problem carries no prize).

## Problem

For an integer `n ≥ 2`, let `h(n)` be the least integer `M > 2` such that
`2^n − 1, 3^n − 1, …, M^n − 1` are collectively coprime, i.e.

```
G(n, M) := gcd(2^n − 1, 3^n − 1, …, M^n − 1) = 1,   h(n) = min{ M > 2 : G(n, M) = 1 }.
```

Erdős Problem #770 asks: (i) for every prime `p`, does the density of
`{n : h(n) = p}` exist? (ii) does `liminf h(n) = ∞`? (iii) if `p` is the
greatest prime with `p − 1 | n` and `p > n^ε`, is `h(n) = p`?
Write `P(n) = max{prime p : p − 1 | n}` (so `P(n) = 2` for odd `n`).
Known elementary facts used below: `P(n) ≤ h(n)` (for `M < P(n)`, every
`i ≤ M` satisfies `i^n ≡ 1 (mod P(n))`); `h(n) = n + 1` iff `n + 1` is
prime (for `n > 2`); `h(n) ≤ n + 1` always. Recent work (2026) gives
polylogarithmic upper bounds `h(n) ≤ max{P(n), O((log n)^2)}` and answers
(iii) affirmatively in the ranges recorded in the novelty check; parts
(i) and (ii) remain open. This package is a finite census only.

## Exact result

`h770_100000.txt` lists `n, h(n), P(n)` for **every** `2 ≤ n ≤ 100,000`
(99,999 rows; SHA-256
`e708e9f37569d6dad8f2d5c60e71267bc636778aff4b5b7d4e49e55a5fcf82df`).
Headline values extracted from the table (`analysis.log`):

- `h(2..30) = 3,3,5,3,7,3,5,3,11,5,13,3,3,3,17,3,19,3,11,3,23,5,13,3,3,3,29,3,31`.
- Counts of small values over `2 ≤ n ≤ 100,000`:
  `h=3`: 39,354 (proportion 0.393544 of the range; 0.429429 up to 1,000
  and 0.408841 up to 10,000); `h=5`: 15,391; `h=7`: 5,416; `h=11`:
  2,812; `h=13`: 1,294; `h=17`: 969; `h=19`: 497; `h=23`: 841;
  `h=29`: 338; `h=31`: 158. (Every value of `h(n)` in the table is
  prime, as it must be: if `M = ab` with `2 ≤ a, b < M`, any prime
  dividing `G(n, M−1)` exceeds `M−1` and divides `M^n − 1`, so
  `G(n, M) > 1` whenever `G(n, M−1) > 1`.)
- Largest gap between consecutive `n` with `h(n) = 3` in the range: 18,
  from `n = 83,409` to `n = 83,427`.
- **Exceptions to `h(n) = P(n)` with `P(n)` large are rare and bounded
  in the range.** There are 1,122 values with `h(n) > P(n) ≥ 3`, 118
  with `P(n) ≥ 5`, and only **9 with `P(n) ≥ 11`**, namely
  `(n, h(n), P(n)) = (4044,17,13), (35004,17,13), (35124,17,13),
  (36310,13,11), (40010,13,11), (44364,17,13), (57170,13,11),
  (65330,17,11), (72620,13,11)`.
  There is **no** exception with `P(n) ≥ 31` for `n ≤ 100,000`.
  Equivalently, exceptions with `P(n) > n^ε` number 9 for `ε = 0.25`
  and 5 for `ε = 0.3`, all with `n ≤ 4,044` (the example `n = 4044`,
  `h = 17 > P = 13`, was already noted on the problem's forum thread;
  the other eight are, to our knowledge, new). This is finite evidence
  consistent with the known affirmative answer to (iii) for large `n`;
  it proves nothing asymptotic.
- Maximum of `h(n) − P(n)` in the range is 29, at `n = 78,475`
  (`h = 31`, `P = 2`). Excluding the trivial family `n + 1` prime
  (where `h(n) = n + 1`), the largest value is `h(99,996) = 49,999 =
  P(99,996)`.

## Method and exactness

For each `n` with `n + 1` composite, the program starts at
`M = max(3, P(n))` and increases `M` until the collective gcd is 1,
maintaining `g = G(n, M)` incrementally. The initial value is
`g = gcd(2^n − 1, 3^n − 1)` in exact big-integer arithmetic; each
further step uses

```
gcd(g, i^n − 1) = gcd(g, (i^n mod g) − 1),
```

which is exact because `i^n − 1 = qg + ((i^n mod g) − 1)`. No floating
point and no probabilistic test is used anywhere; every table entry is
an exact integer computation. The case `n + 1` prime uses the known
exact value `h(n) = n + 1` and is not computed by gcd. The main run
(`census.log`) took 868 s wall time with 3 worker processes under
`nice -n 10`.

## Adversarial verification (`verification.log`)

`verify770.py` is a second, independent implementation written directly
from the definition (full big-integer gcd of `pow(i, n) − 1`, no
`P(n)` shortcut, no modular reduction):

1. **Direct recomputation:** all `n ≤ 3,000` with `h(n) ≤ 60`
   (2,091 values) recomputed from the definition: 0 mismatches.
2. **External controls:** `h(86) = 5` with `P(86) = 3` (the example in
   Zeng's July 2026 proof claim) and `h(4044) = 17` with `P(4044) = 13`
   (the forum-thread example) both reproduced. The count of `h(n) = 3`
   is 4,088 for `2 ≤ n ≤ 10,000` and 39,354 for `2 ≤ n ≤ 100,000`,
   matching the independently verified #820 census counts 4,089 and
   39,355 including `n = 1` (erdosproblemaday submission e45o98,
   VERIFIED 2026-12-24; the underlying set `{n : h(n) = 3}` is OEIS
   A263647, whose b-file stops at 24,898).
3. **Random sample:** 274 values with `h(n) ≤ 60` sampled from the full
   range (seed 770) recomputed directly: 0 mismatches. Minimality
   spot-checks (`G(n, h(n)−1) > 1`) on 50 sampled values: 0 failures.
4. **Negative control:** the perturbed value `h(n) + 2` is rejected by
   the direct computation in all 5 tested cases, as required.
5. **Clean-copy test:** in a fresh directory, `census770.py 10000`
   reproduced the first 9,999 rows of the table exactly
   (`CLEAN-COPY-MATCH`); the same rows also match an earlier
   single-process run.

## Reproduce

```
nice -n 10 python3 census770.py 100000 h770_100000.txt   # ~15 min, 3 workers
python3 analyze770.py
python3 verify770.py
```

## Novelty check (2026-12-25)

Checked before computing, and again before packaging:

- **erdosproblems.com #770** (via search-indexed copies; the site
  excludes AI agents since 2026-11-19): statement, forum thread and
  proof-claims. The thread records the single example `h(4044) = 17 >
  13`, a check that among the smallest 20,000 primes `p`, 18,722 have
  `h(p) = 3`, and OEIS A263647 for `{n : h(n) = 3}`. No table of `h(n)`
  was found there. One partial proof claim (Zeng, July 2026) gives
  `P(n) ≤ h(n) ≤ max{P(n), ⌊2√n⌋+1}` and the example `h(86) = 5`.
- **OEIS:** A263647 (`n` with `gcd(2^n−1, 3^n−1) = 1`, i.e. `h(n) = 3`;
  b-file to 24,898) and its Links were checked; a sequence search on
  the initial values `3,3,5,3,7,3,5,3,11,…` found no entry for `h(n)`
  itself. The full table therefore appears to be new; its `h = 3`
  subset agrees with the known census (see verification).
- **erdosproblemaday:** problem page #770 (OPEN, prize none, working
  report SKIPPED July 2026) and recent submissions: no census or table
  of `h(n)` found. The related #820 census (David Balsa, VERIFIED
  2026-12-24) covers only the `h(n) = 3` subset up to 100,000 and
  `H(n)` for `n ≤ 59`, a different function.
- **Zenodo/DataCite and Dec-2026 claims:** searches found analytic and
  Lean work only — polylogarithmic bounds
  `h(n) ≤ max{P(n), ⌈200 (log n)^2⌉}` (Enamakel, Nov 2026, partly
  conditional), Korsky/Zeng bounds answering (iii) in ranges, and Lean
  formalizations of `h(n) = n+1 ↔ n+1` prime and unboundedness on odd
  `n`. No finite table of `h(n)` values was found in any of these.

Conclusion: the exact table for `2 ≤ n ≤ 100,000`, the value counts,
and the list of nine exceptions with `P(n) ≥ 11` appear to be new. The
`h(n) = 3` subset is not new and is used only as a control.

## Caveats

Finite data only: nothing here decides the density question (i), the
`liminf` question (ii), or (iii) for any `ε`. Proportions quoted are
descriptive of the computed range, not density estimates with error
bounds. Entries with `n + 1` prime use the cited exact theorem
`h(n) = n + 1` rather than a gcd computation.

## Disclosure

This work was produced with AI assistance by Muse (Meta) Spark 1.3,
acting under the author's authorisation. David Balsa authorised the
work but did not personally check the mathematics. It is not peer
reviewed. The package contains the code, data, logs and independent
verification described above so that any reader can check the claim
without trusting the author or the AI.
