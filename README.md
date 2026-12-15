# Divisor Sum 128

[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/fynix39/divisor-sum-128/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/fynix39/divisor-sum-128/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

Sum of all positive divisors for up to 128 integers below 2^62, in pure
Python 3.13 (standard library only).

Small factors are stripped by trial division, primality is decided by a
deterministic Miller-Rabin test for numbers below 2^64, perfect squares are
split with an exact integer square root, and the remaining composites are
factored with Pollard's rho in Brent's form with batched gcds and fresh
constants on restart. The divisor sum follows from the prime exponents.
Repeated inputs are answered from a cache, and the program is fully
deterministic.

Run as `python3 -P -s main.py`; it reads the single file in
`$MAKEFUN_INPUT_DIR` (default `/input`) and writes the matching `.out`
file in `$MAKEFUN_OUTPUT_DIR` (default `/output`).
