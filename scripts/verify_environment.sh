#!/usr/bin/env bash
# Checks that the ATLASIV toolset is installed and reports versions. Exit 1 if a required tool is missing.
req=(git gh dotnet python3 node npx claude code); opt=(godot qgis gdalinfo inkscape magick blender krita gimp audacity)
miss=0
v(){ "$1" --version 2>/dev/null | head -1; }
for t in "${req[@]}"; do if command -v "$t" >/dev/null; then printf 'OK   %-10s %s\n' "$t" "$(v $t)"; else printf 'MISS %-10s (required)\n' "$t"; miss=1; fi; done
for t in "${opt[@]}"; do if command -v "$t" >/dev/null; then printf 'OK   %-10s %s\n' "$t" "$(v $t)"; else printf 'skip %-10s (graphics/geography; needed later)\n' "$t"; fi; done
[ -n "$GODOT_BIN" ] && echo "GODOT_BIN=$GODOT_BIN" || echo "note: set GODOT_BIN (GdUnit4Net) and GODOT_PATH (Godot MCP) to the Godot .NET editor executable"
dotnet --list-sdks | grep -q '^8\.\|^9\.\|^1[0-9]\.' || { echo "MISS .NET SDK 8 or newer"; miss=1; }
python3 -c "import yaml, numpy" 2>/dev/null || { echo "MISS python packages (pip install pyyaml numpy shapely)"; miss=1; }
claude mcp list 2>/dev/null | grep -qi godot && echo "OK   godot MCP registered" || echo "note: register Godot MCP: claude mcp add godot -- npx @coding-solo/godot-mcp"
exit $miss
