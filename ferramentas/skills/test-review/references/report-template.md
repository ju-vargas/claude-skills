# Report template

Keep it scannable. Lead with the answer. Use this structure; omit sections that have nothing to say (write "no issues found" for areas you checked). Use plain language; with `teaching_notes` on, the reader may be new to testing. Cite `path:line`.

```
# Test review: <scope>

**Verdict:** <Ready / Ready with fixes / Not ready> - <one sentence on why, in terms of risk>
**Scope & assumptions:** <what was reviewed, stack and versions detected, config used or "defaults", what was run vs. only read>

## 1. Risk map
| Behavior | Risk | Tested? | Confidence |
|---|---|---|---|
(3-8 rows, highest risk first. Confidence = would a test fail if this broke?)

## 2. Findings (highest severity first)
### [Blocker] <short title> - `path:line`
- **What:** ...
- **Why it matters:** the bug that could slip through / the refactor that would break it
- **Fix:** concrete change, with a short before/after snippet for the top finding(s)

(Group repeated instances: "same pattern in 6 tests: a.go:12, ...")

## 3. Missing tests (prioritized)
1. <scenario> - <unit | integration | E2E> - <why it is high risk>

## 4. Requirements to confirm
Behaviors where the intended rule is unclear, with the question to answer. Tests for these were not judged.

## 5. Design feedback (only if the tests showed it)
<sign in the tests, `path:line`> -> <likely cause in the production code> -> <suggested direction>

## 6. Other testing needs
- **Regression protection:** needed now / later / not needed - <reason, next step>
- **Security testing:** needed now / later / not needed - <reason; covered fundamentals; missing fundamentals; whether a dedicated security review is warranted>
- **Load/performance:** needed now / later / not needed - <reason; scenario and SLO to start with>
- **Concurrency/memory safety (race detector, sanitizers):** <status>

## 7. What is working well
1-3 specific things to keep doing.

## 8. Concepts used in this review (omit if teaching_notes is false)
Short explanations of the terms that appeared in findings.

## 9. Suggested next steps
Ordered, smallest valuable action first. Offer to implement fixes, and to create or update the project's test-review config.
```

Rules:
- Verdict "Ready" requires no Blocker and no Major findings on Critical/High behavior.
- Design feedback does not change the verdict by itself; the risk it creates is reported as a finding.
- Do not pad. A short report for a good suite is correct.
- Say what you did not verify (could not run, no requirements available, no config).
- Never present coverage percentage as evidence of quality; if reported, pair it with what the tests assert.
