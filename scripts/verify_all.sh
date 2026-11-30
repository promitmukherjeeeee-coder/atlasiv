#!/usr/bin/env bash
# Runs every reproducible check in the repository and stops at the first failure.
set -euo pipefail
cd "$(dirname "$0")/.."
( cd design/registry && python3 tools/build.py && python3 tools/census.py && python3 tools/industrial_reports.py \
  && python3 tools/negative_tests.py && python3 tools/reference_checks.py && python3 tools/phase0_validate.py && python3 tools/handover_gate.py )
( cd design/cartography && python3 tools/verify_package.py && python3 tools/projection_eval.py )
python3 design/creative/tools/check_creative.py design/creative design/registry
if ls *.sln *.slnx >/dev/null 2>&1 || ls src/*.sln >/dev/null 2>&1; then dotnet build -c Release && dotnet test -c Release --no-build; else echo "no solution found at repository root; skipping dotnet"; fi
dotnet run -c Release --project design/registry/verification/AllocationReference
echo "verify_all: all checks passed"
