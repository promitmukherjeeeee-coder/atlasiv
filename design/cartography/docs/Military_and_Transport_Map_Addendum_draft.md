# Military and transport map addendum (draft)

Draft, 30 Nov 2026. The owner approved saving this as a draft design note. It is not binding until the owner confirms it. It is tracked as **CARTO-10** in `design/registry/registries/outstanding.yaml` and is scheduled for the Pass 10 map stage (gates G4 and G5), together with the WS-G3 Military Grand Command interface. Under CLAUDE.md rule 15, no map, projection or client work starts before that gate.

This note covers how armies, fleets and transport appear on the main map. It adds to the cartography package v2.0 and to U24 (Spectacle and change visualisation). It changes no simulation rule: everything here is presentation, drawn from committed records, and never changes the world hash.

## 1. Already specified

- **The main map in wartime.** The Final Master Vision gives the main survey map a military layer: armies, fleets, theatres, borders, supply corridors, fortifications and operations. Detailed planning happens in the WS-G3 Military Grand Command workspace (theatre operations, logistics, forces and the war council; showcase view WS-G3/V1). Battles and campaigns have their own dossier, inside DS-06 Event.
- **Military movement and time.** Movement, contact and combat are events with their own timestamps inside a phase (M44; confirmed in the Pass 1 specification), so a battle never lasts a whole turn. Campaigns run under standing orders until something needs a decision. Every actor acts on what it can actually know (A14 perspective rules; beliefs owned by OS-INFO), so enemy forces are only as visible as intelligence allows.
- **Map style** (cartography package v2.0):
  - a plan-view, engraved-atlas look;
  - no toy isometric overlays, no oversized sprites and no giant buildings;
  - symbols drawn as instanced vector glyphs, with label-collision handling;
  - four semantic zoom levels, which change what is drawn but never the game state;
  - order previews drawn as overlays that never change the game state;
  - no one engine node per road, tree, field or building.
- **Transport.** Rail lines and sidings have their own line styles; ports, rail terminals and airports have glyphs. Trade routes run as caravans, ships, rail and shipping lanes. Shipments exist in the simulation as dispatched and delivered lots (for example EV-SHIPMENT-DELIVERED).
- **Animation between turns.** U24 already covers animating borders, coastlines, rivers, forests and cities between turns, replaying the last turn's changes, and a timelapse of the whole history (exact replay is X12).

## 2. The gaps

1. What an army or fleet marker looks like in each period.
2. How markers stack and merge as the player zooms out.
3. Whether units visibly move during a turn or only appear in their new positions.
4. How trains, ships and caravans appear at all. The simulation tracks shipments and flows, not individual vehicles, so there is nothing to draw them from yet.

## 3. Proposal

### 3.1 Armies and fleets

- Markers are engraved, standard-style symbols in the atlas look. They are never sprites.
- Each marker shows a strength bar, the commander's banner and supply status.
- Marker style follows the formation's own organisation and equipment, not the calendar date, because dates are never gates: banner tokens for early armies, regimental standards for early modern ones, and NATO-style counters for modern ones (owner-decided 30 Nov 2026).
- Besides its marker, an army has engraved map details that show what it is doing, drawn in the same engraved style as the rest of the map: for example camp tents, a column on the road, siege lines or earthworks.
- Fleets get a small hull outline.
- When zoomed out, formations merge into one army marker per theatre. When zoomed in, they split back into formations. Merging changes only what is drawn; it never merges anything in the simulation.

### 3.2 Movement: the map is repainted, never animated

Owner-decided 30 Nov 2026: no formation moves on screen in real time.

- Planned routes show as dashed arrows, with expected arrival dates taken from the forecast (X14). They are previews only.
- Movement is shown as changes to the map picture, not as motion. Each time a committed movement event records a new position or activity, the map is repainted: the army's marker is drawn at its new position, and its engraved details change to match (for example from camp tents, to a column on the road, to siege lines on arrival).
- This happens at each recorded step during the move and again when the move completes. Nothing glides, slides or tweens between positions; each picture is a still map detail.
- The last turn's changes can be stepped through, and a whole war can be shown as a timelapse of still pictures (U24, X12).
- Foreign formations are repainted only as the player's own reports place them.

### 3.3 Trains, ships and caravans: flows, not vehicles

- Each route is a line whose width shows volume and whose colour shows the class of goods.
- A few small glyphs travel along the line to show direction: wagons, dhows, junks, steam trains or container ships, chosen by the carrier technology actually in use on that route.
- Each glyph stands for a real quantity, so nothing is invented. The quantity per glyph is a placeholder to calibrate, and it changes with the zoom level (see section 5); one fixed amount would mean nothing on a world view.
- Zoomed in on a port or a rail yard, a real shipment can be selected to see its cargo, origin and destination.

### 3.4 Fog and knowledge

- Foreign forces appear only as the player's intelligence reports them: estimated strength ranges, last-seen positions that fade with age, and reports that may turn out to be wrong.
- **Correction 1:** a wrong report appears only if the intelligence system (OS-INFO) actually holds a mistaken belief. The map never invents errors and never draws random numbers of its own: presentation code must not use the authoritative random streams (CLAUDE.md rule 3).

### 3.5 Performance

- Markers and moving glyphs are drawn in batches, one batch per symbol type (for example MultiMeshInstance2D), never as one engine node per object, as the package requires.
- **Correction 3:** the package does not set a cap on animated glyphs; it treats display limits as "budget suggestions, not quotas". A cap on on-screen moving glyphs is therefore a new rule proposed here, not an existing requirement. Its value is a placeholder (section 5) to be set from benchmarks in Pass 10.

## 4. Corrections and constraints

The four corrections made to the original proposal:

1. **Wrong reports come only from the simulation** (section 3.4). Mistaken sightings appear only where the intelligence system holds a mistaken belief. The renderer never invents them and draws no random numbers.
2. **No invented quantities.** "10,000 tonnes per glyph" was an invented value. Under CLAUDE.md rule 8, the quantity per glyph is a named placeholder marked CALIBRATE, and it scales with the zoom level (section 5).
3. **The animated-glyph cap is a new rule.** The package requires batching, not a cap, and calls its limits budget suggestions. The cap is proposed here as new, with a placeholder value (section 3.5).
4. **Movement display builds on U24.** Showing changes between turns, replaying the last turn and the timelapse already exist in U24 and X12. This addendum adds only what is new: marker styles, engraved army details, marker merging, flow lines and step-by-step repainting during a move. Following the owner's decision (section 3.2), army movement is never animated.

Also required by the package (specification 04, functional grammar):
- Every new symbol (army and fleet markers, hull outlines, travelling vehicle glyphs) must pass the package's legibility tests and appear in the legend before use ("legend parity").
- Presentation identifiers never create mechanics.

## 5. Placeholders (CALIBRATE, Pass 10)

| Name | Meaning |
|---|---|
| `FLOW_QTY_PER_GLYPH[zoom]` | Quantity one travelling glyph stands for, per zoom level and goods unit |
| `ANIMATED_GLYPH_BUDGET` | Maximum moving glyphs on screen at once (new rule, section 3.5) |
| `MARKER_MERGE_THRESHOLD[zoom]` | Screen spacing at which formations merge into one marker |
| `LAST_SEEN_FADE` | How quickly a last-seen foreign position fades with age |

## 6. Owner decisions and open questions

Decided 30 Nov 2026:
- Modern armies use NATO-style counters.
- No formation moves on screen. Army markers and engraved army details are repainted at each recorded step and on arrival, never animated (section 3.2).

Open:
- Should transport glyphs (section 3.3) and U24's between-turn changes (borders, coastlines, rivers, forests, cities) follow the same rule, repainted in steps and never animated?
