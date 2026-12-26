# Reproducibility record — 26 December 2026

Author: Liam Grinstead. This record documents computational checks, not an external referee report.

- Tested Python and live website source snapshot: [0d0b9160cd8ec29cc26e0a312ebc624b6e99d6f1](https://github.com/rftsystems4ai-afk/Finite-Range-Unitary-Verification/tree/0d0b9160cd8ec29cc26e0a312ebc624b6e99d6f1).
- All 15 Python module files on main are byte-identical to the source catalogue snapshot 87bc64370f3604bf586c35057545a3a92a6455ac. The previously linked CV-011 revision is also identical.
- CV-015 integrated Python runner: 14/14 child processes exited successfully; CV-014: 7/7 controls; CV-011: 12 separate rational enclosures.
- Supplementary source driver exited successfully. Its numerical logs explicitly include four inconclusive boundary cases and the recorded R=4, tau=0.001, 100-digit solver failure; the 150- and 180-digit solver runs recovered. These are retained, not counted as certified results.
- Separate implementation: initial 25-term source reproduced F-001; revised 41-term implementation returned twelve positive enclosures.
- Live GitHub Pages: all fifteen panels returned output at default settings (the integrated browser runner in the tested snapshot replayed a subset); coefficient regression 4/4, browser adversarial controls 7/7. Reference coefficients for all four ranges agree with Python. Boundary controls: CV-004 rejects theta=1.5; CV-008 yields zero at E=0; CV-013 computes the high-separation budget.
- The browser integrated runner is organised to replay all fourteen child panels plus coefficient regression. The Python runner remains the full computational execution path.

## Fresh replay records

- [Integrated receipt (JSON)](verification-receipt-2026-12-26.json)
- [Supplementary replay stdout](supplementary-replay-2026-12-26.txt)
- [F-001 initial certificate replay](initial-certificate-replay-2026-12-26.txt)
- [Separate revised certificate replay](separate-certificate-replay-2026-12-26.txt)

These are new executions, not replacements for the original historical log bytes. The first-certificate traceback path is made relative for portability. The numerical scope and original and replay evidence remain distinguished. No independent peer-review or unrestricted mathematical-certification claim is made.

## Historical evidence recovered and verified

The 25 December supplementary archive passed all 30 internal SHA-256 checks. Its Python scripts and figures are byte-identical to the current publication source archive; its superseded manuscript PDF and TeX are not included here. The original CV-011 failure and recovery log hashes match the historical F-001 record exactly. See [historical numerical and certificate outputs](historical-2026-12-24/).
