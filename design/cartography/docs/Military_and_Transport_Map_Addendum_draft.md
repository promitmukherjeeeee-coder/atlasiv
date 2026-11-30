# Map change and movement: repaint, never animate (draft addendum)

Draft, 30 Nov 2026. The owner approved saving this as a draft design note. It is not binding until the owner confirms it. It is tracked as **CARTO-10** in `design/registry/registries/outstanding.yaml` and is scheduled for the Pass 10 map stage (gates G4 and G5), together with the WS-G3 Military Grand Command interface. Under CLAUDE.md rule 15, no map, projection or client work starts before that gate.

The note began as an addendum on how armies, fleets and transport appear on the main map. With the owner's decisions of 30 Nov 2026 it now also sets the rule for how the whole map shows change (section 3). It adds to the cartography package v2.0 and to U24 (Spectacle and change visualisation). It changes no simulation rule: everything here is presentation, drawn from committed records, and never changes the world hash.

**Reference screens.** The owner's concept screens of 30 Nov 2026 illustrate the intended look. Examples are an empire's survey map with a city dossier, a war theatre with corps counters and movement arrows, a river-basin ecology map, the Military Grand Command theatre view, a knowledge-diffusion map and a population-migration map. They are references for layout, marker style and overlay lines only. Under CLAUDE.md rule 15, no geography, place names or figures are taken from them.

## 1. Already specified

- **The main map in wartime.** The Final Master Vision gives the main survey map a military layer: armies, fleets, theatres, borders, supply corridors, fortifications and operations. Detailed planning happens in the WS-G3 Military Grand Command workspace (theatre operations, logistics, forces and the war council; showcase view WS-G3/V1). Battles and campaigns have their own dossier, inside DS-06 Event.
- **Military movement and time.** Movement, contact and combat are events with their own timestamps inside a phase (M44; confirmed in the Pass 1 specification), so a battle never lasts a whole turn. Campaigns run under standing orders until something needs a decision. Every actor acts on what it can actually know (A14 perspective rules; beliefs owned by OS-INFO), so enemy forces are only as visible as intelligence allows.
- **Map style** (cartography package v2.0):
  - a plan-view, engraved-atlas look;
  - no toy isometric overlays, no oversized sprites and no giant buildings;
  - symbols drawn as instanced vector glyphs, with label-collision handling;
  - four semantic zoom levels, which change what is drawn but never the game state;
  - continuous camera motion when the player pans and zooms;
  - order previews drawn as overlays that never change the game state;
  - no one engine node per road, tree, field or building.
- **Transport.** Rail lines and sidings have their own line styles; ports, rail terminals and airports have glyphs. Trade routes run as caravans, ships, rail and shipping lanes. Shipments exist in the simulation as dispatched and delivered lots (for example EV-SHIPMENT-DELIVERED).
- **Showing change.** U24 covers showing how borders, coastlines, rivers, forests and cities change between turns, replaying the last turn's changes, and a timelapse of the whole history (exact replay is X12). Its current wording says these changes "animate"; section 3.4 explains how that wording conflicts with the owner's rule.

## 2. The gaps

1. What an army or fleet marker looks like in each period.
2. How markers stack and merge as the player zooms out.
3. Whether units visibly move during a turn or only appear in their new positions.
4. How trains, ships and caravans appear at all. The simulation tracks shipments and flows, not individual vehicles, so there is nothing to draw them from yet.
5. How change in general is shown on the map (answered by the owner's rule in section 3).

## 3. The governing rule: the map is repainted, never animated

Owner-decided 30 Nov 2026. This rule is the visual style of the whole map.

### 3.1 Map objects are repainted, never animated

- **Map objects** are everything that belongs to the engraved painting:
  - terrain, water, land cover and coastlines;
  - settlements, districts and buildings;
  - borders and areas of control;
  - roads, railways and other networks;
  - facilities and great works;
  - army and fleet markers, and the engraved details around them.
- No map object ever moves, slides, glides, grows or fades in real time. There is no tweening, no travelling sprite and no animated vehicle.
- When the facts change, the map is **repainted**: the affected part of the painting is drawn again in its new state, as a still map detail. Repainting happens whenever a committed record changes what the viewer knows. This includes each recorded step inside a turn, not only the turn end.
- Repainting must be intelligent:
  - redraw only what changed;
  - keep labels and symbols stable where nothing changed;
  - resolve label collisions again where something did change;
  - never redraw the whole map for a local change.

### 3.2 Overlay lines may be drawn on top

- **Overlay lines** are interface lines drawn on top of the engraved map. They are not part of the painting. They include:
  - planned, issued, reported and confirmed movement arrows;
  - trade-route and supply-route lines;
  - population and migration flow arrows with their rates;
  - knowledge-diffusion and cultural-change arrows;
  - intelligence links by confidence;
  - order previews;
  - guidelines and directional lines.
- Overlay lines are static as well. They are redrawn when the facts change; they do not pulse, crawl or march.
- Each overlay belongs to a map layer or filter, so the player can show or hide it, as in the concept screens' Map Layers and Map Filters panels.
- Line style shows certainty, as the concept legends do:
  - solid for recorded or confirmed;
  - dashed for estimated, inferred, reported or unconfirmed;
  - fainter or dotted for low confidence;
  - side or category shown by colour.
- Labels on overlays (for example "+6,400/yr" on a migration arrow, or "~58,000" on a reported enemy corps) come from records and estimates the viewer actually holds, never from hidden truth.
- Order previews stay non-mutating: drawing them never changes the game.

### 3.3 Camera

- The package requires continuous camera motion when the player pans and zooms. That is the player moving the view, not the map moving, so it stays.
- Any automatic camera move proposed elsewhere (U24 mentions brief "camera moments" at a completed great work or a founded capital) becomes an instant re-centring, or a prompt the player can click, never a scripted camera glide. This is a proposed reading for the owner to confirm (section 6).

### 3.4 Effect on U24

U24 currently says borders, coastlines, rivers, forests and cities "animate" their changes between turns, and mentions brief camera moments. Under the owner's rule:
- those changes are repainted, not animated;
- "replay the last turn" steps through still pictures;
- the timelapse is a sequence of repainted still maps.

The U24 wording in `design/docs/Mechanics.md` and in the master `docs/02_mechanics_brainstorm.md` needs amending to match. That edit is listed in section 6 for the owner.

## 4. Proposal for armies, fleets and transport

### 4.1 Armies and fleets

- Markers are engraved, standard-style symbols in the atlas look. They are never sprites.
- Each marker shows strength, readiness or supply, and the formation's identity. In the concept war screens, a corps counter shows its number, its strength and its readiness percentage.
- Marker style follows the formation's own organisation and equipment, not the calendar date, because dates are never gates: banner tokens for early armies, regimental standards for early modern ones, and NATO-style counters for modern ones (owner-decided 30 Nov 2026).
- Besides its marker, an army has engraved map details that show what it is doing, drawn in the same engraved style as the rest of the map: for example camp tents, a column on the road, siege lines or earthworks.
- Fleets get a small hull outline.
- When zoomed out, formations merge into one army marker per theatre. When zoomed in, they split back into formations. Merging changes only what is drawn; it never merges anything in the simulation.

### 4.2 Movement

Owner-decided 30 Nov 2026: no formation moves on screen in real time (section 3.1).

- Planned routes show as overlay arrows (section 3.2), with expected arrival dates taken from the forecast (X14). They are previews only.
- Each time a committed movement event records a new position or activity, the map is repainted:
  - the army's marker is drawn at its new position;
  - its engraved details change to match, for example from camp tents, to a column on the road, to siege lines on arrival.
- This happens at each recorded step during the move and again when the move completes.
- Movement already made can be shown as an overlay arrow of the actual route (the concept screens' "issued movement (actual / in progress)").
- The last turn's changes can be stepped through, and a whole war can be shown as a timelapse of still pictures (U24, X12).

### 4.3 Trains, ships and caravans: flows, not vehicles

- Each route is an overlay line (section 3.2) whose width shows volume and whose colour shows the class of goods. Static arrowheads or chevrons along it show direction.
- Small static carrier glyphs may be placed along a busy route to show what carries the goods: wagons, dhows, junks, steam trains or container ships, chosen by the carrier technology actually in use on that route. They never travel. They are repainted when the flow changes.
- Each carrier glyph stands for a real quantity, so nothing is invented. The quantity per glyph is a placeholder to calibrate, and it changes with the zoom level (section 6); one fixed amount would mean nothing on a world view.
- Zoomed in on a port or a rail yard, a real shipment can be selected to see its cargo, origin and destination.

### 4.4 Fog and knowledge

- Foreign forces appear only as the player's intelligence reports them:
  - estimated strength ranges, for example "~58,000" with a confidence level;
  - unidentified concentrations;
  - last-seen positions, drawn fainter at each repaint as the report ages;
  - reports that may turn out to be wrong.
- **Correction 1:** a wrong report appears only if the intelligence system (OS-INFO) actually holds a mistaken belief. The map never invents errors and never draws random numbers of its own: presentation code must not use the authoritative random streams (CLAUDE.md rule 3).

### 4.5 Performance

- Markers, carrier glyphs and overlay lines are drawn in batches, one batch per symbol type (for example MultiMeshInstance2D), never as one engine node per object, as the package requires.
- Repainting redraws only the changed tiles or batches (section 3.1).
- **Correction 3 (updated):** the package treats display limits as "budget suggestions, not quotas". With no animation, there is no animated-glyph cap. What remains is a density budget for static carrier glyphs and overlay lines per screen, so the map stays legible. It is a new budget suggestion, not an existing requirement, and its value is a placeholder (section 5) set from legibility and benchmark tests in Pass 10.

## 5. Corrections, constraints and placeholders

The four corrections made to the original proposal:

1. **Wrong reports come only from the simulation** (section 4.4).
2. **No invented quantities.** "10,000 tonnes per glyph" was an invented value. Under CLAUDE.md rule 8, the quantity per glyph is a named placeholder marked CALIBRATE, and it scales with the zoom level.
3. **No animated-glyph cap; a static density budget instead** (section 4.5). The original proposal claimed the package already required a cap; it does not.
4. **Change display builds on U24**, under the repaint rule (section 3.4).

Also required by the package (specification 04, functional grammar):
- Every new symbol (army and fleet markers, hull outlines, carrier glyphs, engraved army details, overlay line styles) must pass the package's legibility tests and appear in the legend before use ("legend parity").
- Presentation identifiers never create mechanics.

Placeholders (CALIBRATE, Pass 10):

| Name | Meaning |
|---|---|
| `FLOW_QTY_PER_GLYPH[zoom]` | Quantity one static carrier glyph stands for, per zoom level and goods unit |
| `OVERLAY_DENSITY_BUDGET[zoom]` | Suggested maximum carrier glyphs and overlay lines per screen, for legibility |
| `MARKER_MERGE_THRESHOLD[zoom]` | Screen spacing at which formations merge into one marker |
| `LAST_SEEN_FADE` | How much fainter a last-seen foreign position is drawn per unit of report age |

## 6. Owner decisions and open questions

Decided 30 Nov 2026:
- Modern armies use NATO-style counters.
- The whole map is repainted, never animated. This covers army movement, transport, borders, coastlines, rivers, forests, cities and everything else in the engraved painting (section 3.1).
- Overlay lines (movement, trade, supply, migration, knowledge and intelligence arrows, guidelines and previews) may be drawn on top of the map, statically (section 3.2).

Open:
- **Camera.** Confirm the reading in section 3.3: the player's own pan and zoom stay smooth; automatic camera moments become an instant re-centring or a clickable prompt.
- **U24 wording.** Amend U24 in `design/docs/Mechanics.md` and in the master `docs/02_mechanics_brainstorm.md` from "animate" to "repaint", per section 3.4. Editing `docs/02` needs the owner's permission.
