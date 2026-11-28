# Windows toolset check. Exit 1 if a required tool is missing.
$req = 'git','gh','dotnet','python','node','npx','claude','code'; $opt = 'godot','qgis','gdalinfo','inkscape','magick','blender','krita','gimp','audacity'
$miss = 0
foreach ($t in $req) { if (Get-Command $t -ErrorAction SilentlyContinue) { "OK   $t" } else { "MISS $t (required)"; $miss = 1 } }
foreach ($t in $opt) { if (Get-Command $t -ErrorAction SilentlyContinue) { "OK   $t" } else { "skip $t (needed later)" } }
if (-not $env:GODOT_BIN) { 'note: set GODOT_BIN and GODOT_PATH to the Godot .NET editor executable' }
python -c "import yaml" 2>$null; if ($LASTEXITCODE) { 'MISS pyyaml (pip install pyyaml)'; $miss = 1 }
exit $miss
