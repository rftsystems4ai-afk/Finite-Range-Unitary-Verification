# Integrated execution record — 24 December 2026

Tested snapshot: [87bc64370f3604bf586c35057545a3a92a6455ac](https://github.com/rftsystems4ai-afk/Finite-Range-Unitary-Verification/tree/87bc64370f3604bf586c35057545a3a92a6455ac).
Execution timestamp: 2026-12-24T21:05:33.912514+00:00.
Python 3.13.5. All fourteen child processes returned zero. CV-014 ran seven adversarial tests successfully. CV-011 returned twelve positive rational certification intervals.

This is a summary of the local execution receipt, not the original receipt itself or independent peer verification.

Original receipt SHA-256: 908073f8843003ecccd2d0db6b65cac27c34a40b6fa6a169188749e0d3ade9759
Original execution log SHA-256: 3b12589d7c5448b171cf604a0ea2e16598c32d66064fd2b0eab5be6ccc3c87a9

## Reproduce
Download the tested snapshot and run `python cv015/verify.py` from its root. The runner writes verification-receipt.json. Timestamps and timings may differ.

## Limits
Passing the included assertions does not prove every theorem. CV-009 tests the exterior correction rather than the exact minimax residual. CV-013 uses floating-point logarithms for budget calculation. For fresh execution records and provenance, see [26 December reproducibility record](reproduction-2026-12-26.md). The original hashes above identify the historical files, not the fresh replays.
