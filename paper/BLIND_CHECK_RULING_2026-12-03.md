# Blind check on the version 3 draft: ruling (2026-12-03; internal)

**What was run:** `tools/blind_check.py "The Bridge"` on the added lines only (git diff 576e9f6 against 3f56476), for `main.tex` and
`appendix_G.tex`. It blocked 12 lines of `main.tex` (38, 146, 165, 168, 182, 200, 236, 238, 239, 290, 356, 487) and 1 of
`appendix_G.tex`. `appendix_I.tex` passes the check as a whole file.

| matched string | lines | what it is |
|---|---|---|
| `a=0` | 10 of `main.tex`, 1 of `appendix_G.tex` | a spin written as a decimal (0.3 or 0.9), as in version 2; no line states a zero-spin result |
| `1.06` | 165 | the published Statement A radius in Table 1, unchanged from version 2 |
| `1.037` | 487 | digits of the arXiv number 2501.03792 |

**Ruling (the Bridge, 2026-12-03, after checking the added lines at source and rerunning the check):** all false positives.
The text, the table row and the arXiv number stay as they are.

**What the ruling covers:** these added lines. Later added lines are checked again. The message hook stays on: no paper text
goes into a message, and lines are cited by number. Publication still waits for Sumit.

## Second ruling (2026-12-03): the Zenodo description
The check also stops `ZENODO_DESCRIPTION.md` on two changed lines (35 and 52). Both carry over version 2's clauses that write a spin as a
decimal, on rejoined lines. **Ruling (the Bridge, 2026-12-03): false positives; the lines stay as they are.** It covers these two lines.

## Third ruling (2026-12-03): the spin 0.6 sentence
The sentence itself (the remark after Theorem 1, `main.tex` lines 158–162) passes the check. Four changed lines that only carry over version 2's
decimal spins are blocked: `main.tex` 41, 300 and 364, and `ZENODO_DESCRIPTION.md` 53. **Ruling (the Bridge,
2026-12-03): false positives; unchanged.** The embargo hits of origin/main..HEAD were cleared to go public the same day.
