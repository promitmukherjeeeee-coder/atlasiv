# Directed System Interaction Matrix (generated)

Rows are sources, columns recipients. Cells list interaction types with edge counts; drill down by edge id in specs/phase0/interactions.yaml. Empty cell: no direct interaction registered (indirect dependency only via listed edges).

| src \ dst | AI | CAMPAIGN | CHAR | CLIMATE | CULTURE | DIPLO | ECOLOGY | ENTITY | EVENT | HAZARD | HYDRO | IDENT | INFO | INST | KNOW | LEDGER | MARKET | MIL | OBS | POLITY | POP | PROD | PROJ | RECORD | SETTLE | TERRAIN | TIME | TRANSPORT | UI |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **AI** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | BEH |  |  |
| **CAMPAIGN** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | TRG |  |  |
| **CHAR** |  |  |  |  |  |  |  |  |  |  |  |  |  | AUT |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **CLIMATE** |  |  |  |  |  |  | ENV |  |  |  | ENV |  |  |  |  |  |  |  |  |  |  | ENV |  |  |  |  |  |  |  |
| **CULTURE** |  |  |  |  |  |  |  |  |  |  |  |  |  |  | CAP |  |  |  |  | BEH |  |  |  |  |  |  |  |  |  |
| **DIPLO** |  |  |  |  |  |  |  |  |  |  |  |  |  |  | INF | RGT |  |  |  | AUT |  |  |  |  |  |  |  |  |  |
| **ECOLOGY** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | ENV | MAT |  |  |  |  |  |  |  |
| **ENTITY** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | AUT |  |  |  |  |  |  |  |  |  |
| **EVENT** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | HIS |  |  |  |  | HIS |  |  |  |  |  |
| **HAZARD** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | PHY |  |  |  | PHY |  |  | PHY |  |
| **HYDRO** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | MAT |  |  |  |  |  |  |  |
| **IDENT** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | PHY |  |  |  |  |
| **INFO** | INF |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | INF2 |
| **INST** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | RGT |  |  |  |  |  | AUT |  |  |  |  | AUT |  |  |
| **KNOW** |  | TRG |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | CAP | CAP |  |  |  |  |  |  |  |
| **LEDGER** |  |  |  |  |  |  |  |  |  |  |  |  |  | FIN |  |  |  | FIN |  | BEH |  | FIN | FIN |  | RGT |  |  |  |  |
| **MARKET** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | FIN |  |  |  |  |  | RGT |  |  |  |  |  |  |  |
| **MIL** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | AUT | LAB |  |  |  | PHY |  |  |  |  |
| **OBS** |  | TRG |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **POLITY** |  |  |  |  |  |  |  |  |  |  |  |  |  | AUT |  | FIN |  |  |  |  | BEH |  | AUT |  | AUT |  |  |  |  |
| **POP** |  |  |  |  | INF |  |  |  |  |  |  |  | INF |  | CAP |  | BEH | LAB |  |  |  | LAB | LAB |  | PHY |  |  |  |  |
| **PROD** |  |  |  | ENV |  |  | ENV |  |  |  | ENV |  | INF |  | INF |  | BEH | MAT |  |  |  | MAT | MAT |  |  |  |  | MAT2,SVC |  |
| **PROJ** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | RGT |  |  | PHY |  |  |  |  |
| **RECORD** |  |  |  |  |  |  |  |  |  |  |  |  |  |  | INF | RGT |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **SETTLE** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | BEH |  |  | PHY |  |  |  |  |  |
| **TERRAIN** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | MAT |  |  |  |  |  |  |  |
| **TIME** |  |  |  |  |  |  |  |  | HIS |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| **TRANSPORT** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | MAT,SVC |  |  |  |  |  |  |  |
| **UI** |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

## Edges

| Edge | Source → recipient | Type | Stage | Status | Closure |
|---|---|---|---|---|---|
| IC-CLIMATE-HYDRO-01 | OS-CLIMATE → OS-HYDRO | ENV | E1 | deferred_model | Pass 7d |
| IC-CLIMATE-ECOLOGY-01 | OS-CLIMATE → OS-ECOLOGY | ENV | E2 | deferred_model | Pass 4 (prototype subset) |
| IC-HYDRO-PROD-01 | OS-HYDRO → OS-PROD | MAT | E4 | specified | Pass 4 |
| IC-TERRAIN-PROD-01 | OS-TERRAIN → OS-PROD | MAT | E4 | specified | Pass 3 |
| IC-ECOLOGY-PROD-01 | OS-ECOLOGY → OS-PROD | MAT | E4 | specified | Pass 4 |
| IC-ECOLOGY-POP-01 | OS-ECOLOGY → OS-POP | ENV | E3 | deferred_model | Pass 7d |
| IC-HAZARD-SETTLE-01 | OS-HAZARD → OS-SETTLE | PHY | P4 | specified | Pass 3 |
| IC-HAZARD-POP-01 | OS-HAZARD → OS-POP | PHY | P4 | specified | Pass 3 |
| IC-POP-PROD-01 | OS-POP → OS-PROD | LAB | E4 | specified | Pass 3 |
| IC-POP-MIL-01 | OS-POP → OS-MIL | LAB | P8 | specified | Pass 3 |
| IC-MIL-POP-01 | OS-MIL → OS-POP | LAB | P7 | specified | Pass 3 |
| IC-POP-KNOW-01 | OS-POP → OS-KNOW | CAP | E7 | specified | Pass 7a |
| IC-KNOW-POP-01 | OS-KNOW → OS-POP | CAP | E8 | deferred_model | Pass 7a |
| IC-POP-SETTLE-01 | OS-POP → OS-SETTLE | PHY | E3 | specified | Pass 4 |
| IC-SETTLE-POP-01 | OS-SETTLE → OS-POP | BEH | E3 | deferred_model | Pass 4 |
| IC-PROJ-SETTLE-01 | OS-PROJ → OS-SETTLE | PHY | E4 | specified | Pass 5 (R31) |
| IC-PROD-PROJ-01 | OS-PROD → OS-PROJ | MAT | E4 | specified | Pass 3 |
| IC-PROJ-PROD-01 | OS-PROJ → OS-PROD | RGT | P9 | specified | Pass 3 |
| IC-POP-PROJ-01 | OS-POP → OS-PROJ | LAB | E4 | specified | Pass 3 |
| IC-LEDGER-PROJ-01 | OS-LEDGER → OS-PROJ | FIN | E6 | specified | Pass 7b |
| IC-POLITY-PROJ-01 | OS-POLITY → OS-PROJ | AUT | P8 | specified | Pass 5 |
| IC-LEDGER-SETTLE-01 | OS-LEDGER → OS-SETTLE | RGT | P9 | specified | Pass 3 |
| IC-KNOW-PROD-01 | OS-KNOW → OS-PROD | CAP | E4 | specified | Pass 3 |
| IC-PROD-KNOW-01 | OS-PROD → OS-KNOW | INF | E7 | specified | Pass 7a |
| IC-PROD-PROD-01 | OS-PROD → OS-PROD | MAT | E4 | deferred_model | Pass 3 |
| IC-PROD-TRANSPORT-01 | OS-PROD → OS-TRANSPORT | SVC | E4 | specified | Pass 3 |
| IC-TRANSPORT-PROD-01 | OS-TRANSPORT → OS-PROD | SVC | E4 | specified | Pass 3 |
| IC-PROD-TRANSPORT-02 | OS-PROD → OS-TRANSPORT | MAT | E4 | specified | Pass 3 |
| IC-PROD-TRANSPORT-03 | OS-PROD → OS-TRANSPORT | MAT | P6 | specified | Pass 3 |
| IC-TRANSPORT-PROD-02 | OS-TRANSPORT → OS-PROD | MAT | P6 | specified | Pass 3 |
| IC-HAZARD-TRANSPORT-01 | OS-HAZARD → OS-TRANSPORT | PHY | P4 | specified | Pass 3 |
| IC-PROD-HYDRO-01 | OS-PROD → OS-HYDRO | ENV | E1 | deferred_model | Pass 7d |
| IC-PROD-CLIMATE-01 | OS-PROD → OS-CLIMATE | ENV | E1 | deferred_model | Pass 7d |
| IC-PROD-ECOLOGY-01 | OS-PROD → OS-ECOLOGY | ENV | E2 | deferred_model | Pass 7d |
| IC-PROD-MARKET-01 | OS-PROD → OS-MARKET | BEH | E5 | specified | Pass 7b |
| IC-POP-MARKET-01 | OS-POP → OS-MARKET | BEH | E5 | deferred_model | Pass 7b |
| IC-MARKET-LEDGER-01 | OS-MARKET → OS-LEDGER | FIN | E6 | specified | Pass 7b |
| IC-MARKET-PROD-01 | OS-MARKET → OS-PROD | RGT | E5 | specified | Pass 7b |
| IC-LEDGER-PROD-01 | OS-LEDGER → OS-PROD | FIN | E4 | specified | Pass 7b |
| IC-POLITY-LEDGER-01 | OS-POLITY → OS-LEDGER | FIN | E6 | specified | Pass 7b |
| IC-LEDGER-POLITY-01 | OS-LEDGER → OS-POLITY | BEH | P8 | specified | Pass 7b |
| IC-LEDGER-INST-01 | OS-LEDGER → OS-INST | FIN | E8 | specified | Pass 7b |
| IC-INST-TIME-01 | OS-INST → OS-TIME | AUT | P2 | specified | Pass 5 |
| IC-CHAR-INST-01 | OS-CHAR → OS-INST | AUT | P8 | specified | Pass 5 |
| IC-INST-LEDGER-01 | OS-INST → OS-LEDGER | RGT | P9 | specified | Pass 5 |
| IC-POLITY-INST-01 | OS-POLITY → OS-INST | AUT | E8 | specified | Pass 5 |
| IC-POLITY-POP-01 | OS-POLITY → OS-POP | BEH | E3 | deferred_model | Pass 5 |
| IC-CULTURE-POLITY-01 | OS-CULTURE → OS-POLITY | BEH | E8 | deferred_model | Pass 5 |
| IC-POP-CULTURE-01 | OS-POP → OS-CULTURE | INF | E8 | deferred_model | Pass 4 (prototype assimilation) |
| IC-PROD-MIL-01 | OS-PROD → OS-MIL | MAT | P6 | specified | Pass 7c |
| IC-MIL-SETTLE-01 | OS-MIL → OS-SETTLE | PHY | P7 | specified | Pass 7c |
| IC-MIL-POLITY-01 | OS-MIL → OS-POLITY | AUT | P7 | specified | Pass 7c |
| IC-LEDGER-MIL-01 | OS-LEDGER → OS-MIL | FIN | E6 | specified | Pass 7c |
| IC-DIPLO-LEDGER-01 | OS-DIPLO → OS-LEDGER | RGT | P5 | specified | Pass 5 |
| IC-DIPLO-POLITY-01 | OS-DIPLO → OS-POLITY | AUT | P5 | specified | Pass 5 |
| IC-DIPLO-KNOW-01 | OS-DIPLO → OS-KNOW | INF | E7 | specified | Pass 7a |
| IC-CULTURE-KNOW-01 | OS-CULTURE → OS-KNOW | CAP | E7 | specified | Pass 7a |
| IC-RECORD-KNOW-01 | OS-RECORD → OS-KNOW | INF | E7 | specified | Pass 7a |
| IC-EVENT-RECORD-01 | OS-EVENT → OS-RECORD | HIS | E10 | specified | Pass 6 |
| IC-RECORD-LEDGER-01 | OS-RECORD → OS-LEDGER | RGT | E10 | specified | Pass 7a |
| IC-SETTLE-RECORD-01 | OS-SETTLE → OS-RECORD | PHY | E10 | specified | Pass 6 |
| IC-ALL-INFO-01 | OS-PROD → OS-INFO | INF | P11 | specified | Pass 2 |
| IC-POP-INFO-01 | OS-POP → OS-INFO | INF | E9 | specified | Pass 2 |
| IC-INFO-AI-01 | OS-INFO → OS-AI | INF | P2 | specified | Pass 5 |
| IC-AI-TIME-01 | OS-AI → OS-TIME | BEH | P2 | specified | Pass 5 |
| IC-INFO-UI-01 | OS-INFO → OS-UI | INF | P11 | specified | Pass 10 |
| IC-INFO-UI-02 | OS-INFO → OS-UI | INF | P11 | deferred_model | Pass 10 |
| IC-TIME-EVENT-01 | OS-TIME → OS-EVENT | HIS | P10 | specified | Pass 6 |
| IC-EVENT-OBS-01 | OS-EVENT → OS-OBS | HIS | E9 | specified | Pass 7e |
| IC-CAMPAIGN-TIME-01 | OS-CAMPAIGN → OS-TIME | TRG | P1 | specified | Pass 2 |
| IC-OBS-CAMPAIGN-01 | OS-OBS → OS-CAMPAIGN | TRG | E10 | specified | Pass 7e |
| IC-KNOW-CAMPAIGN-01 | OS-KNOW → OS-CAMPAIGN | TRG | E10 | specified | Pass 7e |
| IC-ENTITY-POLITY-01 | OS-ENTITY → OS-POLITY | AUT | E8 | specified | Pass 5 |
| IC-POLITY-SETTLE-01 | OS-POLITY → OS-SETTLE | AUT | E8 | specified | Pass 4 |
| IC-IDENT-ALL-01 | OS-IDENT → OS-SETTLE | PHY | P9 | specified | Pass 2 |
| IC-INST-PROD-01 | OS-INST → OS-PROD | AUT | E4 | specified | Pass 5 |
| IC-CLIMATE-PROD-01 | OS-CLIMATE → OS-PROD | ENV | E4 | deferred_model | Pass 4 |

## Strongly connected owner groups and declared resolution

- OS-AI, OS-CAMPAIGN, OS-CLIMATE, OS-CULTURE, OS-ECOLOGY, OS-EVENT, OS-HYDRO, OS-INFO, OS-INST, OS-KNOW, OS-LEDGER, OS-MARKET, OS-MIL, OS-OBS, OS-POLITY, OS-POP, OS-PROD, OS-PROJ, OS-RECORD, OS-SETTLE, OS-TIME, OS-TRANSPORT: 64 internal edges; declared coupling resolution on IC-HYDRO-PROD-01, IC-ECOLOGY-PROD-01, IC-POP-SETTLE-01, IC-SETTLE-POP-01, IC-PROD-KNOW-01, IC-TRANSPORT-PROD-01, IC-LEDGER-PROD-01, IC-POLITY-LEDGER-01, IC-LEDGER-MIL-01; Pass 3 solver choice needed for IC-CLIMATE-PROD-01
