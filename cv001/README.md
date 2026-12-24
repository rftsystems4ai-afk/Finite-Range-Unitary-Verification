# CV-001 — Laurent unitary example

Run `python cv001/verify.py` from the repository root. No dependencies beyond Python standard library.

A=(z^-1-z)/2, B=(z^-1+z)/2. For |z|=1, U=[[B,-conj(A)],[A,conj(B)]]. The identity |A|²+|B|²=1 implies U*U=I. The coefficient test checks every lag from -2R to 2R exactly using rational arithmetic.

## Execution evidence

Equivalent Python calculation executed locally: three assertions passed. Correlation coefficients at lags -2,-1,0,1,2 were exactly 0,0,1,0,0. Negative controls: replacing B by z fails normalisation; declaring range zero fails support check. These are intentional negative controls, not counterexamples.

Source: https://github.com/rftsystems4ai-afk/Finite-Range-Unitary-Verification/blob/cf3d38853945968b8037ce8afb7cc44949d64260/cv001/verify.py

Scope: real rational Laurent coefficients only; this example does not independently prove general Fejer–Riesz factorisation or arbitrary complex coefficient realisability. Interactive interface and general construction remain outstanding.
