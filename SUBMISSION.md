# Submission — Erdős Problem #770: exact census of h(n) for n ≤ 100,000

**Author:** David Balsa <davidbp87@gmail.com>
**GitHub:** davidbp87-droid
**Date:** 2026-12-25
**Publish consent:** yes — I consent to publication of this package.
**Outcome class:** PARTIAL (finite advance). This does not solve Erdős
Problem #770 and is not eligible for any prize (the problem carries no
prize).
**Proposed repository:** `erdos-770-collective-gcd-census`
(publication pending; not yet pushed).

## Result

An exact table of the collective-gcd threshold
`h(n) = min{ M > 2 : gcd(2^n−1, …, M^n−1) = 1 }` for every
`2 ≤ n ≤ 100,000`, together with `P(n) = max{prime p : p−1 | n}`.
Among the findings: `h(n) = 3` for 39,354 values (matching the known
#820 census as a control); only nine exceptions to `h(n) = P(n)` have
`P(n) ≥ 11` — `(4044,17,13), (35004,17,13), (35124,17,13),
(36310,13,11), (40010,13,11), (44364,17,13), (57170,13,11),
(65330,17,11), (72620,13,11)` — and none has `P(n) ≥ 31` in the
range. Full method, data, novelty check and verification are in
README.md.

## Disclosure

This work was produced with AI assistance by Muse (Meta) Spark 1.3,
acting under my authorisation. I, David Balsa, authorised the work but
did not personally check the mathematics. It is not peer reviewed. The
package contains the code, data, logs and independent verification
described in README.md so that any reader can check the claim without
trusting the author or the AI.

Signed: David Balsa
