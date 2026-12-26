# Submission — Erdős Problem #770: exact census of h(n) for n ≤ 100,000

> **Correction / citation update (2026-12-26).** Correction (submission lcbqyj): gap 29 occurs for the first time at n=15,695, not only at n=78,475. Any wording below giving 78,475 as the (first) occurrence is corrected. This correction supersedes any contrary novelty, priority, sharpness or wording claim anywhere below in this package. Signed: David Balsa <davidbp87@gmail.com>. Consent to publish: yes. AI disclosure: prepared with Muse Spark 1.3; David Balsa did not personally check this work. No peer review. Finite partial result only — not a complete solution and not prize-eligible.


**Author:** David Balsa <davidbp87@gmail.com>
**GitHub:** davidbp87-droid
**Date:** 2026-12-25
**Publish consent:** yes — I consent to publication of this package.
**Outcome class:** PARTIAL (finite advance). This does not solve Erdős
Problem #770 and is not eligible for any prize (the problem carries no
prize).
**Repository:** https://github.com/davidbp87-droid/erdos-770-collective-gcd-census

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
