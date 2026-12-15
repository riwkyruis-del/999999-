# 999999-

Multi-language benchmark suite run by GitHub Actions
([`.github/workflows/benchmark.yml`](.github/workflows/benchmark.yml)).

## What it does

On every push (and via **Actions → Language Benchmarks → Run workflow**), the
workflow runs the same task in six languages — **Python, C++, Rust, Go,
Java, and Zig**:

1. **Compute benchmark** — each program sums every prime number below a
   large limit (default **500,000,000** → result `6404774487532576`, ~6.4e15)
   using a sieve of Eratosthenes, then prints the result and the wall-clock
   time the calculation took.
2. **10 MB compile benchmark** — `tools/gen_big.py` generates a valid ~10 MB
   source file for each language, and the job times how long that language's
   compiler takes to compile it.
3. **Summary** — a final job checks that all six languages computed the
   *exact same number*, writes a comparison table (result, compute time,
   compile time) to the run's Summary page, and calls out the fastest
   language for each benchmark.

## Tuning the number

The default limit (500,000,000) is large enough to take seconds in
C++/Rust/Go/Java/Zig and ~20 s in Python, but small enough to fit in 64-bit
integers and finish well within GitHub Actions limits. To use a different limit, start the
workflow manually and set the `limit` input (allowed range:
1 – 2,000,000,000):

| Limit | Sum of primes below it |
| ---: | ---: |
| 10,000,000 | 3203324994356 |
| 100,000,000 | 279209790387276 |
| 500,000,000 (default) | 6404774487532576 |
| 2,000,000,000 | 95673602693282040 |

## Running locally

Each program accepts an optional limit argument:

```sh
python3 python/calc.py 1000000
g++ -O2 -o calc cpp/calc.cpp && ./calc 1000000
rustc -O rust/calc.rs -o calc && ./calc 1000000
go run go/calc.go 1000000
javac -d java java/Calc.java && java -cp java Calc 1000000
zig build-exe zig/calc.zig -OReleaseFast -femit-bin=calc && ./calc 1000000
```

## Repository layout

| Path | Purpose |
| --- | --- |
| `.github/workflows/benchmark.yml` | CI workflow with a job per language + summary |
| `python/calc.py` | Python prime-sum benchmark |
| `cpp/calc.cpp` | C++ prime-sum benchmark |
| `rust/calc.rs` | Rust prime-sum benchmark |
| `go/calc.go` | Go prime-sum benchmark |
| `java/Calc.java` | Java prime-sum benchmark |
| `zig/calc.zig` | Zig prime-sum benchmark (Zig 0.17.x) |
| `tools/gen_big.py` | Generates ~10 MB source files for the compile benchmark |
| `tools/validate_limit.sh` | Validates the workflow's `LIMIT` input |
