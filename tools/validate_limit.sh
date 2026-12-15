#!/usr/bin/env bash
# Validate the LIMIT environment variable used by the benchmark workflow.
#
# The limit must be a plain decimal integer between 1 and 2,000,000,000 so it
# is safe to pass to every language's benchmark program.
set -euo pipefail

raw="${LIMIT:-500000000}"

if ! [[ "$raw" =~ ^[0-9]+$ ]]; then
  echo "::error::LIMIT must be a plain integer, got: $raw"
  exit 1
fi

# Force base 10 so values like "08" are not treated as octal.
value=$((10#$raw))

if (( value < 1 || value > 2000000000 )); then
  echo "::error::LIMIT must be between 1 and 2000000000, got: $value"
  exit 1
fi

echo "Benchmark limit: $value"
