# RSA Performance Project

## Project Overview

This project compares the performance of standard RSA and multi-prime RSA implementations using Python. It measures key generation, encryption, and decryption times, then saves benchmark results and creates comparison graphs.

## Repository Structure

- `benchmark.py`
  - Runs benchmark tests for both standard RSA and multi-prime RSA over multiple iterations.
  - Collects timing data for key generation, encryption, and decryption.
  - Saves detailed benchmark data to `results/comparison.csv`.
  - Calculates average performance values and saves them to `results/summary.csv`.
  - Generates comparison bar charts in the `graphs/` directory.

- `standard_rsa.py`
  - Implements standard two-prime RSA key generation, encryption, and decryption.
  - Includes a simple `main()` example that generates keys, encrypts a message, and verifies decryption.

- `multiprime_rsa.py`
  - Implements a multi-prime RSA example using three primes.
  - Generates multi-prime RSA keys, encrypts a sample message, and verifies decryption.

- `graphs/`
  - Contains generated comparison charts:
    - `keygen_compare.png`
    - `encrypt_compare.png`
    - `decrypt_compare.png`

- `results/`
  - Contains benchmark output data:
    - `comparison.csv` — raw timing results for each run.
    - `results.csv` — additional output data if produced.
    - `summary.csv` — average timing values for RSA and multi-prime RSA.

- `RSA-Performance-Project.code-workspace`
  - VS Code workspace settings for this project.

## Dependencies

This project requires Python and the following packages:

- `sympy`
- `pandas`
- `matplotlib`

Install dependencies with:

```bash
pip install sympy pandas matplotlib
```

## How to Run

1. Open the project directory in a terminal.
2. Run the benchmark script:

```bash
python benchmark.py
```

3. The script will:
   - run 20 benchmark iterations by default
   - save detailed results to `results/comparison.csv`
   - save averages to `results/summary.csv`
   - generate graphs in the `graphs/` directory

## Notes

- `standard_rsa.py` is a reusable RSA helper module with a `generate_keys()` function.
- `multiprime_rsa.py` demonstrates a multi-prime RSA key and message flow with three primes.
- The benchmark uses fixed small primes for standard RSA and random primes between 10,000 and 50,000; this is for timing comparison rather than real cryptographic security.

## Suggested Improvements

- Add command-line options to adjust key sizes and number of runs.
- Use secure padding and real-sized primes for production-grade RSA.
- Add unit tests for encryption and decryption correctness.
