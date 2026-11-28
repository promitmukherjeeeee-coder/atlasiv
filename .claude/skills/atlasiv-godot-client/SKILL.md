---
name: atlasiv-godot-client
description: Use for any Godot 4 .NET client work in ATLASIV - scenes, UI, map rendering, Godot MCP use, exports.
---
# Godot client boundary
- The simulation core is a plain .NET class library with no Godot references. The client references the core, and the core never references the client.
- The client reads published read models (Pass 1 phase P11 and OS-INFO projections) and submits commands. It never mutates state directly and never changes fidelity through zoom or dossiers.
- Use Godot 4 .NET (currently 4.7.x stable on .NET 8). Projects target `net8.0` unless an ADR changes it.
- Godot MCP (`.mcp.json`, `@coding-solo/godot-mcp`) may launch the editor, run the project and read debug output. Headless output is the evidence.
- Use the Godot export templates that match the editor version exactly.
