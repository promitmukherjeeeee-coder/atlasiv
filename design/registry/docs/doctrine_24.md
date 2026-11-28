## 24. Technology & Industrial Dependency Registry: engineering (added 27 Nov 2026)

This section is the mathematical and computational specification for the TIDR. Product behaviour is in the "TIDR Specification (27 Nov)" tab. Decisions are ADR-077 to ADR-083. The executed reference code is `tools/build.py` (validator) and `tools/hazard_ref.py` (integer maths). Every parameter has an adopted value in the registry (RP-T01 to RP-T15, resolved 27 Nov 2026), and calibration may move a value only inside its bounds.

### 24.1 Coverage of the directive

| Directive part | Where specified | State |
| --- | --- | --- |
| Six graph views over one registry | 24.2 | Designed |
| Hierarchy, IDs, schema | 24.2, ADR-077, ADR-078 | Built and validated |
| Typed AND/OR hypergraph, stage-specific routes | 24.3 | Built and validated |
| Cycle policy and bootstrap proof | 24.3 | Executed: 4 loops, all bootstrapped |
| Discovery hazard, thresholds, calibration | 24.4, ADR-079 | Reference code, TD-01 to TD-07 pass |
| Capacity chain, allocation, reservations | 24.5, ADR-080 | Reference code, TD-08, TD-09 pass |
| Material bands and specification matching | 24.6 | Specified |
| Planner | 24.7, ADR-082 | Specified |
| Path dependence and styles | 24.8, ADR-083 | Specified |
| WS-E1 rendering budget | 24.9, ADR-081 | Specified |
| Tests | 24.10 | 12 tests: 9 run in reference code, 3 run in the validator |

### 24.2 Registry build and runtime form

**Authoring.** Content is authored as TSV tables (taxonomy, technology nodes) and YAML records (resources, industry, recipes, discovery, terminal channels).

**Build.** The builder runs the validator and emits:

- the canonical JSON bundle, with keys sorted and no whitespace;
- a SHA-256 content hash;
- the human-readable catalogue;
- the dependency matrix CSV;
- the coverage manifest.

The content hash enters the save header beside the ruleset version, so a replay on different content is refused.

**Runtime.** At load, the engine interns every ID to a dense 32-bit index and builds compressed sparse rows:

- node → routes;
- route → groups;
- group → tokens;
- reverse edges, for "what does this enable".

All structures are immutable after load. The registry service (A24) is a pure read API, so no owner system writes through it. The six views are filters over edge kinds and token types:

| View | Includes |
| --- | --- |
| Scientific | MATH, THEORY, OBS and SYNTH nodes and the edges between them |
| Technical | DESIGN and ENGM nodes |
| Institutional | `c:` and `s:` tokens; standards |
| Industrial | recipes, materials, parts and equipment |
| Infrastructure | services and site requirements |
| Deployment | the industrial view joined with the actor's holdings |

### 24.3 Graph semantics, cycles and the bootstrap proof

**Satisfaction.** A route r of node n is satisfied for actor a when every group g in r holds at least one token that a satisfies:

sat(a, r) = ∧_g ∨_{x∈g} has(a, x)

`has` is answered by the owner of the token type:

| Token | Answered by |
| --- | --- |
| `t:` | OS-KNOW, at the lifecycle state the route needs |
| `c:` | OS-POP or OS-INST, at a level at least the minimum |
| `e:` | OS-PROD: an installed unit in the required capability state |
| `m:` | OS-PROD: stock at the band or higher |
| `s:` | The service provider: a reservation is possible |
| `o:` | The world owner: the phenomenon is accessible to a |
| `p:` | OS-PROD: stock |

Weighted groups never enter `sat`.

**Bootstrap proof.** The validator computes the least fixed point of `sat` from the initial set in the union world, where every observation is accessible. Each pass adds:

- every node with a satisfied route;
- every competence whose acquiring node is held;
- every equipment class whose manufacture state is satisfied;
- every service whose needs are met;
- every recipe whose tech, equipment, competences, services and input bands are available, together with its outputs.

Result (registry v0.2.0): all 1,202 nodes are reached in 10 rounds, all 195 recipes are runnable, and every material band is produced or found.

The proof is necessary, not sufficient, for a real world. A world that lacks an observation, such as coal, makes some routes unavailable there. That is intended: alternatives must exist where the reference history allows them.

**Cycles.** Tarjan's algorithm runs over hard tech edges. A component is accepted when all its members are in the fixed point. A component made only of scientific types that is not in the fixed point is rejected with an error. Four components exist; all are accepted.

### 24.4 Discovery hazard

**Per open route.** For each route that is open (gate G = 1), the engine keeps one hazard record: actor, node, route, attempt, cumulative hazard H, and the time of the last advance.

**Rate.**

λ = λ0 · Π_i clamp(f_i, lo_i, hi_i)

All factors are in Q32.32. Factor inputs are read from their owners at interval start and are constant within the interval (ADR-011).

**Accumulation.**

H(t1) = H(t0) + λ · (t1 − t0)

The sum is exact under any split of the interval (TD-03).

**Threshold.** The threshold is drawn once:

T = −ln(1 − U), with U = counter_rng(seed, actor, node, route, attempt)

The ln is integer-only: normalise to [0.5, 1), then apply the atanh series (TD-01).

**Event.** The crossing time is:

t* = t0 + ⌈(T − H(t0)) / λ⌉

The ADR-012 time-to-event queue schedules it. A change of λ reschedules the event, using the same T. Firing advances exactly one K44 or K50 transition.

**Gate closure.** A gate can close, for example when a competence is lost or an embargo removes a service. When that happens, H freezes, it does not reset, and the event is withdrawn.

**Abandonment.** If an attempt is abandoned by K44 regression, the record closes. A later reopening uses attempt + 1 and a fresh U. This is the only way a new draw ever happens.

**Diffusion and transfer.** These use the same machinery with route templates. Licensed transfer replaces the hazard with a deterministic learning duration. Imported transfer grants only the operate and maintain states.

**Scale.** One record exists per open route only. Expected open routes per actor is the frontier size, about 10 to 60 with the current graph. Updates are lazy: the record advances only when its λ inputs change or the event fires. Cost is O(changed records) per interval, not O(nodes × actors).

**Calibration.** Run reference campaigns headless. Compare medians with CAL-001 to CAL-010. Adjust λ0 per family and factor bounds only. No node-specific constants are allowed. A single-world pre-check (`tools/calibration_precheck.py`, 60 runs) with the adopted values gives a median of 10,550 years to the first rotary steam engine (CAL-009: 9,000 to 13,000) and an FTL project duration of 106 years (CAL-008: 40 to 150). Meeting these needed the fC lower bound lowered from 0.1 to 0.02.

### 24.5 Capacity chain, allocation and reservations

**Capacity chain.** Per facility and interval, OS-PROD computes:

1. installed
2. available = installed × availability
3. feasible = available × [site ok]
4. realised = feasible × min(input fill, service fill)
5. saleable = min(realised, demand)
6. delivered = min(saleable, transport reservation)

All six are integer, and each is at most the one before it (TD-08, TD-09).

**Input allocation.** Scarce inputs go to competing recipes by deterministic proportional rationing (ADR-080):

1. Each claimant's request is capped at its realised need.
2. Supply is split pro rata by request.
3. Integer remainders go by largest remainder.
4. Ties break by stable facility ID.

Owners may set a priority class first, for example military or public utility. Rationing then runs within classes in descending priority. This matches the Doctrine 22.4 allocation approach for the city, so the same code serves both.

**Service reservations.** A reservation is a booking of provider capacity for one interval, made in a fixed order: priority class, then stable ID. The provider's committed capacity never exceeds its available capacity. An unserved booking is reported as a service shortfall, which reduces the service fill ratio. Reservations are not stocks and are never carried over.

### 24.6 Material bands and specification matching

Bands are ordered: index 0 is the lowest. A slot m:X@B accepts any band b ≥ B. Allocation fills the slot from the lowest acceptable band upward, so higher bands are kept for slots that need them.

A recipe's output band is the declared band. A recipe whose quality gate needs metrology or an input band caps the output at the lower band when the gate is missed. Property vectors are sparse ordinals, scored 0 to 5. A recipe may require a property minimum, which is matched in the same way. Property vectors are not used for scoring.

### 24.7 Technology Development Planner

The planner works on the actor's known subgraph only, plus frontier stubs. It never reads engine truth (AX-3).

**Cost of a node.**

τ(held) = 0

τ(n) = min_r [ max_g min_{x∈g} τ(x) + 1/λ̂(n, r) ]

λ̂ is the actor's believed hazard at its current effort. Here max over groups models parallel work, and min over tokens models alternatives.

**Algorithm.** Knuth's generalisation of Dijkstra for superior functions solves this. Min, max and adding a non-negative constant are superior functions, so the result is exact and deterministic. Ties break by stable ID. Cost is O(E log V) per query on the known subgraph.

**Effort cost.** A second pass sums research effort and recipe build-out cost along the chosen hyperpath.

**Use.** Results are advisory: WS-E1 Pathways and Planner views, and AI evaluation (A-series). Plans are not stored in the save. They are recomputed on demand and cached per actor until its knowledge revision changes.

### 24.8 Path dependence and styles

**Lock-in index.**

L(C, region) = s · k

where s is C's share of installed capacity and k is the share of installed equipment and standards whose recipes need C.

**Switching cost.**

S(C → C′) = stranded book value + Σ competence gap × training years × headcount × wage + standards conversion cost + reservation penalties

**Style scores.**

score(style) = Σ over signature nodes held of capacity share

Scores are normalised over the five styles. They are recomputed at the yearly statistics pass. They are descriptive only: no effect on any rate (ADR-083).

### 24.9 WS-E1 rendering budget

Layout is precomputed at content build:

- domain rings;
- discipline clusters;
- subtree tiles;
- node coordinates from a deterministic force layout with a fixed seed.

At runtime only state colours and filters change. Above zoom level 4, edges are bundled per subtree pair. The node-level edge count drawn on screen is capped at 2,000; the rest are summarised. The budget target is the same as other Knowledge workspace views (ADR-081). It is not yet benchmarked.

### 24.10 Acceptance tests TD-01 to TD-12

| Test | What it checks | Where run | Result |
| --- | --- | --- | --- |
| TD-01 | Integer ln within 10⁻⁶ of float ln on the same Q32 input | hazard_ref.py | Pass |
| TD-02 | Threshold reproducible; new attempt draws a new threshold | hazard_ref.py | Pass |
| TD-03 | Cumulative hazard split-invariant | hazard_ref.py | Pass |
| TD-04 | Closed gate gives zero hazard | hazard_ref.py | Pass |
| TD-05 | Factor clamping | hazard_ref.py | Pass |
| TD-06 | Crossing share matches 1 − exp(−H) within 1.5 points (20,000 draws) | hazard_ref.py | Pass |
| TD-07 | Crossing day independent of segmentation | hazard_ref.py | Pass |
| TD-08 | Capacity chain monotone | hazard_ref.py | Pass |
| TD-09 | Infeasible site gives zero feasible and delivered | hazard_ref.py | Pass |
| TD-10 | Every node reachable from the 10,000 BCE initial set | build.py | Pass (1,202/1,202) |
| TD-11 | No unbootstrapped or scientific cycle | build.py | Pass (4 accepted loops) |
| TD-12 | Fixture static checks | build.py | Pass (12/12) |

Engine-level versions of these tests are required in the C# core. None exists yet.
