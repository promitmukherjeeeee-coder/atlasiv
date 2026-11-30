# Map layers and change: engraved cartography is repainted, overlays may animate (draft addendum)

Draft, 30 Nov 2026; owner-confirmed the same day, including the layer classification in section 3.3. The owner first approved saving this as a draft design note. It is tracked as **CARTO-10** in `design/registry/registries/outstanding.yaml` and is scheduled for the Pass 10 map stage (gates G4 and G5), together with the WS-G3 Military Grand Command interface. Under CLAUDE.md rule 15, no map, projection or client work starts before that gate.

The note began as an addendum on how armies, fleets and transport appear on the main map. With the owner's decisions of 30 Nov 2026 it now also sets how the whole map is layered and how it shows change (section 3). It adds to the cartography package v2.0 and to U24 (Spectacle and change visualisation). It changes no simulation rule: everything here is presentation, drawn from committed records, and never changes the world hash.

**Reference screens.** The owner's concept screens of 30 Nov 2026 illustrate the intended look. Examples are an empire's survey map with a city dossier, a war theatre with corps counters and movement arrows, a river-basin ecology map, the Military Grand Command theatre view, a knowledge-diffusion map and a population-migration map. They are references for layout, marker style and overlays only. Under CLAUDE.md rule 15, no geography, place names or figures are taken from them.

## 1. Already specified

- **The main map in wartime.** The Final Master Vision gives the main survey map a military layer: armies, fleets, theatres, borders, supply corridors, fortifications and operations. Detailed planning happens in the WS-G3 Military Grand Command workspace (theatre operations, logistics, forces and the war council; showcase view WS-G3/V1). Battles and campaigns have their own dossier, inside DS-06 Event.
- **Military movement and time.** Movement, contact and combat are events with their own timestamps inside a phase (M44; confirmed in the Pass 1 specification), so a battle never lasts a whole turn. Campaigns run under standing orders until something needs a decision. Every actor acts on what it can actually know (A14 perspective rules; beliefs owned by OS-INFO), so enemy forces are only as visible as intelligence allows.
- **Map style** (cartography package v2.0):
  - a plan-view, engraved-atlas look;
  - no toy isometric overlays, no oversized sprites and no giant buildings;
  - symbols drawn as instanced vector glyphs, with label-collision handling;
  - four semantic zoom levels, which change what is drawn but never the game state;
  - continuous camera motion when the player pans and zooms;
  - a thematic overlay stack, and order previews that never change the game state;
  - administrative boundaries drawn as thin differentiated dash styles;
  - no one engine node per road, tree, field or building.
- **Transport.** Rail lines and sidings have their own line styles; ports, rail terminals and airports have glyphs. Trade routes run as caravans, ships, rail and shipping lanes. Shipments exist in the simulation as dispatched and delivered lots (for example EV-SHIPMENT-DELIVERED).
- **Showing change.** U24 covers showing how borders, coastlines, rivers, forests and cities change between turns, replaying the last turn's changes, and a timelapse of the whole history (exact replay is X12). Its wording is amended to match this note (section 3.5).

## 2. The gaps

1. What an army or fleet marker looks like in each period.
2. How markers stack and merge as the player zooms out.
3. Whether units visibly move during a turn or only appear in their new positions.
4. How trains, ships and caravans appear at all. The simulation tracks shipments and flows, not individual vehicles, so there is nothing to draw them from yet.
5. Which parts of the map are engraved cartography and which are overlays, and how each shows change (answered by the owner's rule in section 3).

## 3. The governing rule: two layers

Owner-decided 30 Nov 2026. This rule is the visual style of the whole map.

### 3.1 The engraved map is cartography and is never animated

- The **engraved map** is the painted, cartographic picture. Nothing in it ever moves, slides, glides, grows or fades in real time.
- When the facts change, the affected part is **repainted**: drawn again in its new state as a still map detail. Repainting happens whenever a committed record changes what the viewer knows. This includes each recorded step inside a turn, not only the turn end.
- Some facts that also have an overlay are **painted into the engraved map as well**, statically, in their current state. An army, for example, is painted as its camp tents, its column on the road, its siege lines or its ships at anchor, whichever matches its current status.
- Repainting must be intelligent:
  - redraw only what changed;
  - keep labels and symbols stable where nothing changed;
  - resolve label collisions again where something did change;
  - never redraw the whole map for a local change.

### 3.2 The overlay layer sits on top and may animate where motion means something

- The **overlay layer** is interface drawn on top of the engraved map. Each overlay belongs to a map layer or filter the player can show or hide, as in the concept screens' Map Layers and Map Filters panels.
- Overlays may be animated, but only where the motion carries meaning:
  - **to show a change**, for example a border line shifting, a shading spreading or a counter travelling along its route. These play once, briefly, and can be skipped;
  - **to show a direction of flow**, for example moving dashes along a planned movement, a trade route or a migration arrow.
- Everything else in the overlay layer is static.
- Line style shows certainty, as the concept legends do:
  - solid for recorded or confirmed;
  - dashed for estimated, inferred, reported or unconfirmed;
  - fainter or dotted for low confidence;
  - side or category shown by colour.
- Labels on overlays (for example "+6,400/yr" on a migration arrow, or "~58,000" on a reported enemy corps) come from records and estimates the viewer actually holds, never from hidden truth.
- Order previews stay non-mutating: drawing them never changes the game.

### 3.3 Which layer each element belongs to (owner-confirmed 30 Nov 2026)

| Element | Engraved map (never animated, repainted) | Overlay (may animate where marked) |
|---|---|---|
| Relief, terrain, water bodies, wetlands | yes | none |
| Coastlines, rivers, lakes | current course | change band showing land gained or lost, or a river's old and new course: **animates the change** |
| Land cover, forests, farmland | current extent | change hatching: **animates the change** |
| Settlements, districts, buildings, landmarks | yes, including the construction stage of great works | city or district selection and change highlight |
| Roads, railways, canals, bridges, ports | yes, as physical networks | capacity and use styling, outages: static |
| Facilities, mines, fortifications, earthworks | yes | status highlight: static |
| Political borders | the current border as a thin engraved line, with region names | political shading, and the border shift when it changes: **animates the change** |
| Control, occupation, claims, administration | none | shading and hatching: **animates the change** |
| Armies and fleets | painted presence in current status: camp tents, column, siege lines, entrenchments, ships at anchor or under way | counter with identity, strength and readiness (NATO-style for modern armies); **travels along its route when the army moves** |
| Planned, issued, reported and confirmed movement | none | movement lines: **moving dashes show direction** |
| Trade, supply and transport flows | depots, yards, harbours, terminals | flow lines, width for volume and colour for goods: **moving dashes show direction**; static carrier glyphs |
| Migration, knowledge diffusion, cultural change | none | arrows with rates: **moving dashes show direction** |
| Population density, culture, religion, language, ecology, flood extent and other thematic fields | none | thematic shading: **animates the change** |
| Intelligence: reported positions, estimated areas, confidence | none | static; last-seen positions drawn fainter as reports age |
| Grid index, scale bar, legend, labels | yes | none |

The owner confirmed this classification on 30 Nov 2026, and it applies from the Pass 10 map stage. Any element moves between columns only with the owner's agreement.

### 3.4 Sequence when something changes

1. The overlay shows the change. For example, the army's counter travels along its movement line, a border line shifts, or a shading spreads. This step only happens where the classification marks the overlay as animating; otherwise the overlay is simply redrawn.
2. The engraved map is repainted in the new state. For example, the army is painted at its new position in its current status (camped, marching, embarked, besieging or entrenched), the engraved border is redrawn, or the forest edge is redrawn.

During a long move, steps 1 and 2 repeat at each recorded step, and again on arrival.

### 3.5 Camera and U24

- The player's own pan and zoom stay smooth, as the package requires. That is the player moving the view, not the map moving (owner-confirmed 30 Nov 2026).
- Automatic camera moments (U24) are an instant re-centring or a clickable prompt, never a scripted camera glide (owner-confirmed 30 Nov 2026).
- U24 is amended to match (owner-approved 30 Nov 2026): changes to borders, coastlines, rivers, forests and cities are shown by overlays, which may animate the change, and the engraved map is then repainted. Replaying the last turn steps through these changes, and the timelapse is a sequence of repainted maps with their change overlays.

## 4. Proposal for armies, fleets and transport

### 4.1 Armies and fleets

- An army has two representations (section 3.3):
  - a **counter** in the overlay layer: an engraved, standard-style symbol, never a sprite, showing identity, strength and readiness or supply;
  - its **painted presence** in the engraved map, showing what it is doing: camp tents, a column on the road, siege lines, earthworks or ships.
- Counter style follows the formation's own organisation and equipment, not the calendar date, because dates are never gates: banner tokens for early armies, regimental standards for early modern ones, and NATO-style counters for modern ones (owner-decided 30 Nov 2026).
- Fleets get a small hull outline as their counter.
- When zoomed out, counters merge into one marker per theatre. When zoomed in, they split back into formations. Merging changes only what is drawn; it never merges anything in the simulation.

### 4.2 Movement

- Planned routes show as overlay lines with moving dashes, with expected arrival dates taken from the forecast (X14). They are previews only.
- When the army moves (section 3.4):
  1. the counter travels along the movement line, and the line shows the route actually taken;
  2. the engraved map is repainted with the army at its new position and in its current status.
- This repeats at each recorded step during the move and on arrival. The painted army never moves; it is only repainted.
- The last turn's changes can be stepped through, and a whole war can be shown as a timelapse (U24, X12).

### 4.3 Trains, ships and caravans: flows, not vehicles

- Each route is an overlay line whose width shows volume and whose colour shows the class of goods. Moving dashes along it show direction.
- Small static carrier glyphs on the line show what carries the goods: wagons, dhows, junks, steam trains or container ships, chosen by the carrier technology actually in use on that route.
- Each carrier glyph stands for a real quantity, so nothing is invented. The quantity per glyph is a placeholder to calibrate, and it changes with the zoom level (section 5); one fixed amount would mean nothing on a world view.
- Depots, rail yards, harbours and terminals are part of the engraved map. Zoomed in on one, a real shipment can be selected to see its cargo, origin and destination.

### 4.4 Fog and knowledge

- Foreign forces appear only as the player's intelligence reports them:
  - estimated strength ranges, for example "~58,000" with a confidence level;
  - unidentified concentrations;
  - last-seen positions, drawn fainter as the report ages;
  - reports that may turn out to be wrong.
- A foreign army's painted presence in the engraved map follows the same reports, not the truth.
- **Correction 1:** a wrong report appears only if the intelligence system (OS-INFO) actually holds a mistaken belief. The map never invents errors and never draws random numbers of its own: presentation code must not use the authoritative random streams (CLAUDE.md rule 3).

### 4.5 Performance

- Counters, carrier glyphs and overlay lines are drawn in batches, one batch per symbol type (for example MultiMeshInstance2D), never as one engine node per object, as the package requires.
- Repainting redraws only the changed tiles or batches (section 3.1).
- **Correction 3 (updated):** the package treats display limits as "budget suggestions, not quotas", and sets no cap on animation. This note proposes two new budget suggestions, both placeholders set from legibility and benchmark tests in Pass 10: one for how many overlay lines and glyphs fit on a screen, and one for how many overlays animate at once.

## 5. Corrections, constraints and placeholders

The four corrections made to the original proposal:

1. **Wrong reports come only from the simulation** (section 4.4).
2. **No invented quantities.** "10,000 tonnes per glyph" was an invented value. Under CLAUDE.md rule 8, the quantity per glyph is a named placeholder marked CALIBRATE, and it scales with the zoom level.
3. **Animation limits are new budget suggestions**, not existing package requirements (section 4.5).
4. **Change display builds on U24**, under the two-layer rule (section 3.5).

Also required by the package (specification 04, functional grammar):
- Every new symbol and style (counters, hull outlines, carrier glyphs, painted army presence, overlay line styles and change bands) must pass the package's legibility tests and appear in the legend before use ("legend parity").
- Presentation identifiers never create mechanics.

Placeholders (CALIBRATE, Pass 10):

| Name | Meaning |
|---|---|
| `FLOW_QTY_PER_GLYPH[zoom]` | Quantity one carrier glyph stands for, per zoom level and goods unit |
| `OVERLAY_DENSITY_BUDGET[zoom]` | Suggested maximum overlay lines and glyphs per screen, for legibility |
| `ANIMATED_OVERLAY_BUDGET` | Suggested maximum overlays animating at once |
| `CHANGE_ANIMATION_DURATION` | How long a one-off change animation plays |
| `MARKER_MERGE_THRESHOLD[zoom]` | Screen spacing at which counters merge into one marker |
| `LAST_SEEN_FADE` | How much fainter a last-seen foreign position is drawn per unit of report age |

## 6. Owner decisions and open questions

Decided 30 Nov 2026:
- Modern armies use NATO-style counters.
- The map has two layers. The engraved map is cartography and is never animated; it is repainted when facts change. The overlay layer on top may animate, but only where motion shows a change or a direction (section 3).
- Facts with an overlay may also be painted statically into the engraved map, for example an army's camp or column, and repainted as they change.
- When something changes, the overlay shows the change first, then the engraved map is repainted (section 3.4).
- The player's pan and zoom stay smooth; automatic camera moments are an instant re-centring or a clickable prompt.
- U24 is amended to match, and so is the matching text in Creative 03 section 14.
- The layer classification in section 3.3 is confirmed as proposed.

Open: none. The quantities in section 5 remain placeholders, to be calibrated in Pass 10.
