# Windows equivalent of verify_all.sh
$ErrorActionPreference = 'Stop'
Set-Location (Join-Path $PSScriptRoot '..')
Push-Location design/registry
foreach ($t in 'build','census','industrial_reports','negative_tests','reference_checks','phase0_validate','handover_gate') { python "tools/$t.py"; if ($LASTEXITCODE -ne 0) { throw "$t failed" } }
Pop-Location
Push-Location design/cartography
foreach ($t in 'verify_package','projection_eval') { python "tools/$t.py"; if ($LASTEXITCODE -ne 0) { throw "$t failed" } }
Pop-Location
python design/creative/tools/check_creative.py design/creative design/registry; if ($LASTEXITCODE -ne 0) { throw 'creative_check failed' }
if (Get-ChildItem -Filter *.sln* -ErrorAction SilentlyContinue) { dotnet build -c Release; if ($LASTEXITCODE) { throw 'build failed' }; dotnet test -c Release --no-build; if ($LASTEXITCODE) { throw 'tests failed' } } else { 'no solution at repository root; skipping dotnet' }
dotnet run -c Release --project design/registry/verification/AllocationReference; if ($LASTEXITCODE) { throw 'reference program failed' }
'verify_all: all checks passed'
