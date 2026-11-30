# Windows toolset check. Exit 1 if a required tool is missing.
$req = 'git','gh','dotnet','python','node','npx','claude','code'; $opt = 'godot','qgis','gdalinfo','inkscape','magick','blender','krita','gimp','audacity'
$miss = 0
foreach ($t in $req) { if (Get-Command $t -ErrorAction SilentlyContinue) { "OK   $t" } else { "MISS $t (required)"; $miss = 1 } }
foreach ($t in $opt) { if (Get-Command $t -ErrorAction SilentlyContinue) { "OK   $t" } else { "skip $t (needed later)" } }
if (-not $env:GODOT_BIN) { 'note: set GODOT_BIN and GODOT_PATH to the Godot .NET editor executable' }
python -c "import yaml, numpy" 2>$null; if ($LASTEXITCODE) { 'MISS python packages (pip install pyyaml numpy shapely)'; $miss = 1 }
exit $miss
