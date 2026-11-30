# ATLASIV Creative 02: Culture and religion building blocks, and real-world archetypes

Version 0.3.1, 30 Nov 2026 (evening revision: owner decisions on religious founding by figures and sponsorship, strict-birth real founders, 570 real personas, composite empires at full depth, political structure templates, aniconic depiction of the Prophet). Status: owner-directed, values proposed.

This file drives S3 (culture), S4 (religion), N3 (cultural pull), P39 to P41 and the proposed S42 (section 5). The owner is OS-CULTURE. It is built in Pass 7a.

## 1. Owner decision and how it is met

The owner wants **real religions and cultures, appearing only where geography and history make them plausible**. Two cultures that meet under different conditions may merge into one hybrid, and the two originals may then never form.

How the design meets this:
1. Cultures and religious traditions are **never placed or scripted**. They emerge from population groups through the mechanics: subsistence, settlement, contact, migration, conquest, institutions, schism and reform.
2. Every emergent identity is described by **building blocks** (sections 2 and 3).
3. An identity takes a **real-world name** only when its blocks, region, language lineage and preconditions match a real archetype (sections 4 and 5). Otherwise it gets a generated name (Creative 01). A partial match is shown as "akin to" the archetype in the encyclopaedia.
4. **Hybrids** are matched the same way. If the parents mix before either differentiates, the result can match a hybrid archetype or a new generated identity. The original archetypes then never appear, because no identity ever matches them.

What the mechanics already support:
- S3 has syncretism and trait bundles.
- S4 has schisms and reformations.
- P41 has contact varieties and language shift.
- P39 has ancestry mixing.

What is missing is an explicit rule for the formation of a new identity (ethnogenesis) and for real-world labelling. That is proposed below as **S42** (section 5).

Real-world data sources:
- Murdock's Ethnographic Atlas and D-PLACE (subsistence, kinship, residence, stratification, political complexity);
- the Seshat Global History Databank (moralising gods, ritual, polity scale);
- standard archaeological and historical chronologies;
- World Values Survey dimensions, for the modern value axes only.

## 2. Culture building blocks

Each culture holds one or more codes per dimension, with weights, plus the value axes. Blocks change by drift, contact and pull (N3). They are never era-gated.

| Dimension | Codes | Basis |
|---|---|---|
| Subsistence | SUB-FOR foraging; SUB-FISH aquatic foraging; SUB-PAST pastoralism; SUB-HORT horticulture; SUB-AGR intensive agriculture; SUB-IRR irrigation agriculture; SUB-TRADE mercantile; SUB-IND industrial | Ethnographic Atlas v1 to v5 |
| Settlement | SET-NOM nomadic; SET-SEMI semi-sedentary; SET-VIL villages; SET-TOWN towns; SET-CITY cities | EA v30 |
| Descent | DES-PAT; DES-MAT; DES-BIL bilateral; DES-DUAL | EA v43 |
| Residence | RES-PATRI; RES-MATRI; RES-NEO; RES-AVUNC | EA v12 |
| Marriage | MAR-MONO; MAR-POLYG; MAR-POLYA; MAR-ENDO group endogamy; MAR-EXO clan exogamy | EA v8, v9 |
| Inheritance | INH-PRIMO; INH-PART partible; INH-ULTI ultimogeniture; INH-MAT matrilineal | EA v74 to v77 |
| Stratification | STR-EGAL; STR-RANK ranked lineages; STR-CLASS; STR-HERED hereditary orders; STR-UNFREE unfree labour present | EA v66, v70 |
| Political organisation | POL-BAND; POL-TRIBE; POL-CHIEF; POL-CITYST city-state; POL-STATE; POL-EMPIRE; POL-CONF confederacy | EA v33, Seshat |
| Law | LAW-CUST customary; LAW-COMP compensation; LAW-CODE written code; LAW-REL religious law; LAW-CIV civil jurisprudence | Historical |
| Architecture | ARCH-ROUND; ARCH-LONG longhouse; ARCH-COURT courtyard; ARCH-PILE pile dwelling; ARCH-TENT; ARCH-MUD mudbrick; ARCH-STONE; ARCH-TIMBER; ARCH-TERR terraced | EA v81 to v83 |
| Art motifs | ART-GEO geometric; ART-ANIM animal style; ART-FIG figurative; ART-CALLI calligraphic; ART-ANICON aniconic; ART-MONU monumental | Art history |
| Staple food | FOOD-WHEAT; FOOD-BARLEY; FOOD-RICE; FOOD-MILLET; FOOD-SORGHUM; FOOD-MAIZE; FOOD-POTATO; FOOD-TUBER; FOOD-SAGO; FOOD-BANANA; FOOD-DAIRY; FOOD-FISH; FOOD-GAME | Crop history (W35) |
| Funerary | FUN-INHUM; FUN-CREM; FUN-EXPO excarnation; FUN-MOUND; FUN-MUMM; FUN-OSS secondary burial | Archaeology |
| Festivals | FEST-SEAS; FEST-HARV; FEST-ANCES; FEST-NEWYR; FEST-ROYAL; FEST-PILG | Ethnography |
| Calendar | CAL-LUNAR; CAL-SOLAR; CAL-LUNISOL; CAL-RITUAL (260-day type) | History of science |
| Warfare (strategic level only) | WAR-RAID; WAR-CHAMP; WAR-LEVY; WAR-PROF; WAR-HORSE; WAR-NAVAL | Military history |
| Age organisation | AGE-GRADE; AGE-ELDER | EA |

**Value axes** (each 0 to 1; start values derived from subsistence and organisation, then drifting): honour, hospitality, kin loyalty versus universalism, risk appetite, trade esteem, martial esteem, learning esteem, innovation openness, outsider openness, hierarchy acceptance, frugality versus display.
- The value axes feed AI utilities (A13) and the legitimacy of each group (S30).
- They never act as flat bonuses.

**Gender and age roles** are stored as distributions: shares of labour by task, property and inheritance rights, office eligibility (S35) and education access. They are never stored as labels. Values come from the ethnographic data for matched archetypes, and otherwise from subsistence.

## 3. Religion building blocks

| Dimension | Codes | Basis |
|---|---|---|
| Cosmology | COS-ANIM animist; COS-ANCES ancestor-centred; COS-POLY polytheist; COS-HENO henotheist; COS-MONO monotheist; COS-DUAL ethical dualism; COS-NONTH nontheist; COS-PANTH pantheist | Comparative religion |
| High god | GOD-MORAL moralising high god; GOD-NONMORAL; GOD-NONE | Seshat, EA v34 |
| Afterlife | AFT-NONE; AFT-SHADE shadowy underworld; AFT-JUDG judgement; AFT-REBIRTH; AFT-ANCES joins the ancestors; AFT-LIB liberation | Comparative religion |
| Ritual | RIT-OFFER; RIT-SACR animal sacrifice (abstract); RIT-TRANCE; RIT-PILG; RIT-FAST; RIT-MEDIT; RIT-PRAYER; RIT-FEAST; RIT-PURIF; RIT-INIT; RIT-ORACLE divination; RIT-ASCET | Seshat ritual variables |
| Clergy | CLR-NONE; CLR-SHAM; CLR-LINEAGE hereditary priesthood; CLR-TEMPLE; CLR-HIER hierarchy; CLR-MONAST; CLR-SCHOL scholars or jurists; CLR-CONG congregational | Sociology of religion |
| Texts | TXT-ORAL; TXT-CANON closed canon; TXT-OPEN open corpus; TXT-COMM commentary tradition | K73, X19 |
| Sacred space | SPC-NATURE; SPC-SHRINE; SPC-TEMPLE; SPC-CENTRE single centre; SPC-PILGNET pilgrimage network | Geography of religion |
| Ethics | ETH-PURITY; ETH-NONVIOL; ETH-CHAR charity duty; ETH-ORDER cosmic or social order | Comparative ethics |
| Diet | DIET-NONE; DIET-PROHIB specific prohibitions; DIET-VEG vegetarian ideal; DIET-FASTDAYS | Ethnography |
| Mission | MIS-ETHNIC; MIS-UNIV universal and proselytising | Comparative religion |
| Syncretism tolerance | SYN-HIGH; SYN-MED; SYN-LOW | S3, S4 |
| Relation to the state | STATE-THEOC; STATE-CIVIC state cult; STATE-PATRON; STATE-SEP | S4, S35 |

## 4. Real-world archetypes

Lineage codes refer to Creative 01. UNATT means an unattested lineage; the language family left no seed or is unknown. Real-world dates are reference only and never gates. Preconditions must hold at match time; they are what prevents anachronism.

### 4.1 Early and ancient cultures (CA)
| ID | Real-world name | Region | Real-world period | Lineage | Preconditions | Signature blocks |
|---|---|---|---|---|---|---|
| CA-01 | Natufian | Levant | 12,500 to 9,500 BCE | LF-01 | wild-cereal harvesting | SUB-FOR SET-SEMI FUN-INHUM ART-ANIM |
| CA-02 | Jomon | Japanese archipelago | 14,000 to 300 BCE | UNATT | pottery | SUB-FISH SET-VIL ART-GEO |
| CA-03 | Azilian (Late Upper Palaeolithic West Europe) | Western Europe | 12,000 to 9,000 BCE | UNATT | none | SUB-FOR SET-NOM ART-GEO |
| CA-04 | Folsom | North American plains | 10,800 to 8,500 BCE | UNATT | big-game hunting | SUB-FOR SET-NOM |
| CA-05 | Hoabinhian | Mainland Southeast Asia | 11,000 to 3,000 BCE | LF-18 | none | SUB-FOR SET-SEMI FUN-INHUM |
| CA-06 | Capsian | Maghreb | 8,000 to 2,700 BCE | LF-01 | none | SUB-FOR ART-GEO |
| CA-07 | Pre-Pottery Neolithic | Levant and upper Mesopotamia | 9,500 to 6,500 BCE | LF-01 | cultivation | SUB-HORT SET-VIL FUN-OSS ARCH-ROUND |
| CA-08 | Anatolian Neolithic (Catalhoyuk type) | Central Anatolia | 7,100 to 5,700 BCE | UNATT | cultivation, herding | SUB-AGR SET-TOWN ARCH-MUD ART-FIG |
| CA-09 | Yangshao | Middle Yellow River | 5,000 to 3,000 BCE | LF-15 | millet cultivation | SUB-AGR SET-VIL FOOD-MILLET ART-GEO |
| CA-10 | Hemudu | Lower Yangtze | 5,000 to 4,500 BCE | LF-17 | rice cultivation | SUB-AGR ARCH-PILE FOOD-RICE |
| CA-11 | Mehrgarh | Kachi plain, Balochistan | 7,000 to 2,500 BCE | UNATT | barley and wheat cultivation | SUB-AGR SET-VIL ARCH-MUD FOOD-BARLEY |
| CA-12 | Linear Pottery (LBK) | Central Europe | 5,500 to 4,500 BCE | UNATT | farming migration | SUB-AGR ARCH-LONG SET-VIL |
| CA-13 | Ubaid | Southern Mesopotamia | 6,500 to 3,800 BCE | LF-25 | irrigation | SUB-IRR SET-TOWN ARCH-MUD |
| CA-14 | Cucuteni-Trypillia | Carpathian-Dnieper | 5,500 to 2,750 BCE | UNATT | farming | SUB-AGR SET-TOWN ART-GEO |
| CA-15 | Yamnaya | Pontic-Caspian steppe | 3,300 to 2,600 BCE | LF-06 | wheeled transport, herding | SUB-PAST SET-SEMI FUN-MOUND WAR-RAID |
| CA-16 | Sumerian | Southern Mesopotamia | 4,000 to 2,000 BCE | LF-25 | irrigation, cities, writing | SUB-IRR SET-CITY POL-CITYST LAW-CODE CAL-LUNISOL ARCH-MUD |
| CA-17 | Akkadian | Central Mesopotamia | 2,350 to 2,150 BCE | LF-01 | cities, writing | POL-EMPIRE SET-CITY LAW-CODE |
| CA-18 | Ancient Egyptian | Nile valley | 3,100 to 30 BCE | LF-01 | flood-recession farming, state | SUB-IRR POL-STATE FUN-MUMM ARCH-STONE ART-MONU CAL-SOLAR |
| CA-19 | Harappan | Indus basin | 2,600 to 1,900 BCE | UNATT | cities, seals | SET-CITY SUB-AGR ART-GEO ARCH-MUD |
| CA-20 | Elamite | Southwest Iran | 3,200 to 539 BCE | LF-26 | state, writing | POL-STATE SET-CITY |
| CA-21 | Minoan | Crete | 3,100 to 1,100 BCE | UNATT | seafaring, palaces | SUB-TRADE WAR-NAVAL ARCH-COURT ART-FIG |
| CA-22 | Mycenaean | Southern Greece | 1,600 to 1,100 BCE | LF-06 | palaces, writing | POL-CHIEF ARCH-STONE WAR-CHAMP |
| CA-23 | Hittite | Central Anatolia | 1,650 to 1,180 BCE | LF-06 | state, writing | POL-EMPIRE LAW-CODE WAR-HORSE |
| CA-24 | Hurrian (Mitanni) | Upper Mesopotamia | 1,500 to 1,300 BCE | LF-27 | horse breeding | POL-STATE WAR-HORSE |
| CA-25 | Phoenician | Levantine coast | 1,500 to 300 BCE | LF-01 | seafaring, alphabet | SUB-TRADE WAR-NAVAL SET-CITY POL-CITYST |
| CA-26 | Israelite | Southern Levant | 1,200 to 586 BCE | LF-01 | farming, writing | SUB-AGR POL-STATE LAW-REL |
| CA-27 | Aramaean | Syria | 1,100 to 700 BCE | LF-01 | trade | SUB-TRADE POL-CITYST |
| CA-28 | Assyrian | Upper Tigris | 2,000 to 609 BCE | LF-01 | state, writing | POL-EMPIRE WAR-PROF ART-MONU |
| CA-29 | Babylonian | Southern Mesopotamia | 1,900 to 539 BCE | LF-01 | cities, writing | SET-CITY LAW-CODE CAL-LUNISOL |
| CA-30 | Persian (Achaemenid) | Iranian plateau | 550 to 330 BCE | LF-06 | state, roads | POL-EMPIRE WAR-HORSE ARCH-STONE |
| CA-31 | Scythian | Pontic and Central Asian steppe | 900 to 200 BCE | LF-06 | horse riding | SUB-PAST SET-NOM FUN-MOUND ART-ANIM WAR-HORSE |
| CA-32 | Hellenic | Aegean | 800 to 146 BCE | LF-06 | seafaring, alphabet | POL-CITYST SUB-TRADE ARCH-STONE ART-FIG |
| CA-33 | Etruscan | Central Italy | 900 to 100 BCE | LF-29 | cities, metalworking | POL-CITYST ART-FIG FUN-INHUM |
| CA-34 | Roman | Italy | 753 BCE to 476 CE | LF-06 | cities, writing | LAW-CIV POL-EMPIRE ARCH-STONE WAR-PROF |
| CA-35 | Celtic (La Tene) | Central and western Europe | 450 to 1 BCE | LF-06 | ironworking | POL-CHIEF ART-GEO WAR-CHAMP |
| CA-36 | Germanic | Northern Europe | 500 BCE to 500 CE | LF-06 | ironworking | ARCH-LONG LAW-COMP POL-TRIBE |
| CA-37 | Norse | Scandinavia | 793 to 1066 CE | LF-06 | seagoing ships | WAR-NAVAL SUB-TRADE WAR-RAID ARCH-LONG |
| CA-38 | Early Slavic | Eastern Europe | 500 to 900 CE | LF-06 | farming | SUB-AGR SET-VIL POL-TRIBE |
| CA-39 | Vedic | Northwest South Asia | 1,500 to 500 BCE | LF-06 | herding, horses | SUB-PAST POL-TRIBE |
| CA-40 | Tamil (Sangam) | South India | 300 BCE to 300 CE | LF-14 | maritime trade, writing | SUB-TRADE POL-CHIEF SET-TOWN |
| CA-41 | Magadhan (Mauryan) | Ganges plain | 600 to 185 BCE | LF-06 | cities, iron | POL-EMPIRE SET-CITY |
| CA-42 | Shang | Yellow River | 1,600 to 1,046 BCE | LF-15 | bronze, writing | POL-STATE SET-CITY |
| CA-43 | Zhou | Wei and Yellow River | 1,046 to 256 BCE | LF-15 | bronze, writing | POL-STATE STR-HERED |
| CA-44 | Han | China | 206 BCE to 220 CE | LF-15 | state, paper or records | POL-EMPIRE STR-CLASS LAW-CODE |
| CA-45 | Xiongnu | Mongolian steppe | 209 BCE to 93 CE | UNATT | horse riding | SUB-PAST POL-CONF WAR-HORSE |
| CA-46 | Gokturk | Eastern steppe | 552 to 744 CE | LF-08 | horse riding, writing | SUB-PAST POL-CONF WAR-HORSE |
| CA-47 | Mongol | Mongolian steppe | 1206 to 1368 CE | LF-09 | horse riding | SUB-PAST POL-EMPIRE WAR-HORSE |
| CA-48 | Jurchen and Manchu | Manchuria | 1115 to 1912 CE | LF-10 | farming, state | POL-STATE WAR-HORSE |
| CA-49 | Korean Three Kingdoms | Korean peninsula | 57 BCE to 668 CE | LF-21 | state | POL-STATE SUB-AGR |
| CA-50 | Yamato | Japanese islands | 250 to 710 CE | LF-20 | rice, state | FUN-MOUND POL-STATE FOOD-RICE |
| CA-51 | Khmer (Angkorian) | Mekong basin | 802 to 1431 CE | LF-18 | rice, reservoirs | SUB-IRR ARCH-STONE ART-MONU |
| CA-52 | Dong Son | Red River | 1,000 BCE to 1 CE | LF-18 | bronze | SUB-AGR FOOD-RICE |
| CA-53 | Tai | Upland Southeast Asia | 1200 CE onward | LF-17 | wet rice | SUB-IRR POL-CHIEF FOOD-RICE |
| CA-54 | Srivijayan Malay | Sumatra and the Straits | 650 to 1377 CE | LF-19 | maritime trade | SUB-TRADE WAR-NAVAL POL-STATE |
| CA-55 | Polynesian (Lapita origin) | Remote Oceania | 1,500 BCE onward | LF-19 | ocean voyaging | WAR-NAVAL STR-RANK FOOD-TUBER |
| CA-56 | Javanese (Majapahit) | Java | 1293 to 1527 CE | LF-19 | wet rice, state | SUB-IRR POL-EMPIRE |
| CA-57 | Kushite | Middle Nile | 2,500 BCE to 350 CE | LF-03 | state, ironworking | POL-STATE FUN-MOUND |
| CA-58 | Aksumite | Ethiopian highlands | 100 to 940 CE | LF-01 | trade, writing | SUB-TRADE POL-STATE ART-MONU |
| CA-59 | Nok | Central Nigeria | 1,500 BCE to 1 CE | LF-02 | ironworking | SUB-AGR ART-FIG |
| CA-60 | Early Bantu farmers | Central to southern Africa | 1,000 BCE onward | LF-02 | iron, yams or cereals | SUB-HORT SET-VIL |
| CA-61 | Mande (Wagadu, Mali) | Western Sahel | 300 to 1600 CE | LF-02 | trans-Saharan trade | SUB-TRADE POL-STATE |
| CA-62 | Yoruba (Ife, Oyo) | Southwest Nigeria | 1000 CE onward | LF-02 | cities | SET-CITY ART-FIG POL-STATE |
| CA-63 | Great Zimbabwe (Shona) | Zimbabwe plateau | 1100 to 1450 CE | LF-02 | cattle, gold trade | ARCH-STONE SUB-PAST |
| CA-64 | Amazigh (Berber) | Maghreb and Sahara | continuous | LF-01 | herding | SUB-PAST POL-CONF |
| CA-65 | Arab (pre-Islamic) | Arabian peninsula | 1,000 BCE onward | LF-01 | camels, caravan trade | SUB-PAST SUB-TRADE POL-TRIBE |
| CA-66 | Olmec | Gulf coast of Mexico | 1,600 to 350 BCE | UNATT | maize | SUB-AGR ART-MONU |
| CA-67 | Maya | Yucatan and highlands | 2,000 BCE to 1697 CE | LF-34 | maize, writing | POL-CITYST CAL-RITUAL ARCH-STONE |
| CA-68 | Teotihuacan | Basin of Mexico | 100 BCE to 550 CE | UNATT | maize, cities | SET-CITY ART-MONU |
| CA-69 | Zapotec | Oaxaca | 500 BCE onward | LF-33 | maize | POL-STATE CAL-RITUAL |
| CA-70 | Mexica | Basin of Mexico | 1325 to 1521 CE | LF-32 | maize, chinampas | POL-EMPIRE CAL-RITUAL SET-CITY |
| CA-71 | Ancestral Puebloan | Colorado Plateau | 100 to 1600 CE | LF-32 | maize | ARCH-STONE SUB-AGR |
| CA-72 | Mississippian | Mississippi valley | 800 to 1600 CE | UNATT | maize | FUN-MOUND POL-CHIEF |
| CA-73 | Haudenosaunee | Lower Great Lakes | 1450 CE onward | UNATT | maize | ARCH-LONG POL-CONF DES-MAT |
| CA-74 | Thule (Inuit) | Arctic | 1000 CE onward | LF-24 | sea-mammal hunting | SUB-FISH SET-SEMI |
| CA-75 | Norte Chico (Caral) | Peruvian coast | 3,000 to 1,800 BCE | UNATT | fishing plus irrigation | SET-TOWN ART-MONU |
| CA-76 | Chavin | Peruvian highlands | 900 to 200 BCE | UNATT | pilgrimage centre | ART-ANIM SPC-CENTRE |
| CA-77 | Moche | North coast of Peru | 100 to 800 CE | UNATT | irrigation | SUB-IRR ART-FIG |
| CA-78 | Tiwanaku | Lake Titicaca | 500 to 1000 CE | UNATT | raised fields | SUB-AGR ARCH-STONE |
| CA-79 | Inca | Andes | 1438 to 1533 CE | LF-37 | roads, terraces | POL-EMPIRE ARCH-TERR ARCH-STONE |
| CA-80 | Muisca | Colombian highlands | 600 to 1600 CE | LF-23 | maize, potato | POL-CONF SUB-AGR |
| CA-81 | Taino | Greater Antilles | 1200 to 1500 CE | LF-35 | cassava | SUB-HORT POL-CHIEF |
| CA-82 | Tupinamba | Atlantic coast of Brazil | 1000 to 1600 CE | LF-36 | cassava | SUB-HORT SET-VIL |
| CA-83 | Aboriginal Australian regional cultures | Australia | continuous | LF-39 | none | SUB-FOR SET-NOM (shown generically and respectfully; no sacred content) |

### 4.2 Later and modern ethnolinguistic archetypes (MA)
Modern archetypes match by **descent**: the identity's lineage ancestry plus its region plus its signature blocks.
| ID | Real-world name | Region | Lineage | Descends from |
|---|---|---|---|---|
| MA-01 | English | Britain | LF-06 | CA-36 plus HA-07 |
| MA-02 | French | Gaul | LF-06 | CA-34 plus CA-36 |
| MA-03 | Castilian Spanish | Iberia | LF-06 | CA-34 plus HA-06 |
| MA-04 | Portuguese | Western Iberia | LF-06 | CA-34 |
| MA-05 | Italian | Italy | LF-06 | CA-34 |
| MA-06 | German | Central Europe | LF-06 | CA-36 |
| MA-07 | Dutch | Low Countries | LF-06 | CA-36 |
| MA-08 | Polish | Vistula basin | LF-06 | CA-38 |
| MA-09 | Russian | East European plain | LF-06 | CA-38 |
| MA-10 | Modern Greek | Aegean | LF-06 | HA-05 |
| MA-11 | Turkish | Anatolia | LF-08 | CA-46 |
| MA-12 | Persian | Iranian plateau | LF-06 | CA-30 |
| MA-13 | Arab | Middle East and North Africa | LF-01 | CA-65 |
| MA-14 | Amhara | Ethiopian highlands | LF-01 | CA-58 |
| MA-15 | Hausa | Central Sahel and Lake Chad | LF-01 | Chadic lineage of LF-01 (contact LF-02) |
| MA-16 | Igbo | Southeast Nigeria | LF-02 | CA-59 |
| MA-17 | Zulu | Southeast Africa | LF-02 | CA-60 |
| MA-18 | Hindustani (Hindi-Urdu) | Gangetic plain | LF-06 | CA-41 plus HA-09 |
| MA-19 | Bengali | Bengal delta | LF-06 | CA-41 |
| MA-20 | Punjabi | Punjab | LF-06 | CA-39 |
| MA-21 | Marathi | Deccan | LF-06 | CA-41 |
| MA-22 | Tamil | South India | LF-14 | CA-40 |
| MA-23 | Telugu | Eastern Deccan | LF-14 | CA-40 |
| MA-24 | Han (Mandarin) | North China | LF-15 | CA-44 |
| MA-25 | Cantonese | South China | LF-15 | CA-44 (contact LF-17) |
| MA-26 | Japanese | Japanese islands | LF-20 | CA-50 |
| MA-27 | Korean | Korean peninsula | LF-21 | CA-49 |
| MA-28 | Vietnamese | Red River | LF-18 | CA-52 |
| MA-29 | Thai | Chao Phraya | LF-17 | CA-53 |
| MA-30 | Malay and Indonesian | Maritime Southeast Asia | LF-19 | CA-54 |
| MA-31 | Tagalog | Luzon | LF-19 | Philippine lineage of LF-19 |
| MA-32 | Quechua | Andes | LF-37 | CA-79 |
| MA-33 | Nahua | Central Mexico | LF-32 | CA-70 |
| MA-34 | Guarani | Paraguay basin | LF-36 | CA-82 |
| MA-35 | Maori | Aotearoa | LF-19 | CA-55 |
| MA-36 | Hawaiian | Hawaii | LF-19 | CA-55 |
| MA-37 | Anglo-American | North America | LF-06 | MA-01 |
| MA-38 | Scandinavian | Scandinavia | LF-06 | CA-37 |
| MA-39 | Scottish and Irish | Britain and Ireland | LF-06 | CA-35 plus MA-01 |
| MA-40 | Czech | Bohemia and Moravia | LF-06 | CA-38 |
| MA-41 | Ukrainian | Dnieper basin | LF-06 | CA-38 |
| MA-42 | Serbian and South Slavic | Balkans | LF-06 | CA-38 |
| MA-43 | Kurdish | Zagros | LF-06 | CA-30 lineage |
| MA-44 | Akan | Gold Coast forest | LF-02 | Kwa lineage of LF-02 |
| MA-45 | Fula | Western and central Sahel | LF-02 | Atlantic lineage of LF-02 |
| MA-46 | Edo | Benin forest | LF-02 | Volta-Niger lineage of LF-02 |
| MA-47 | Xhosa | Eastern Cape | LF-02 | CA-60 |
| MA-48 | Gujarati | Gujarat | LF-06 | CA-41 |
| MA-49 | Algonquian peoples | Eastern North America | LF-31 | Algic lineage of LF-31 |
| MA-50 | Cherokee | Southern Appalachians | UNATT | Iroquoian lineage (unseeded) |

### 4.3 Hybrid archetypes (HA)
A hybrid matches when its parents have mixed (by conquest, migration, trade colony or intermarriage, as measured by P39 and P41) and the blended blocks match.
| ID | Real-world name | Parents | Contact type | Signature blocks |
|---|---|---|---|---|
| HA-01 | Old Babylonian Mesopotamian | CA-16 + CA-17 | conquest and coexistence | SET-CITY LAW-CODE |
| HA-02 | Hellenistic | CA-32 + CA-30 or CA-18 | conquest, colonies | POL-EMPIRE SET-CITY SYN-HIGH |
| HA-03 | Gandharan (Greco-Buddhist) | HA-02 + RA-06 | frontier kingdoms | ART-FIG RIT-MEDIT |
| HA-04 | Swahili | CA-60 + CA-65 (with Persian traders of CA-30 lineage) | maritime trade | SUB-TRADE SET-TOWN WAR-NAVAL |
| HA-05 | Byzantine | CA-34 + CA-32 + RA-09 | imperial continuity | POL-EMPIRE LAW-CIV CLR-HIER |
| HA-06 | Andalusi | CA-65 + CA-64 + CA-34 | conquest | SET-CITY ART-CALLI SYN-MED |
| HA-07 | Norman | CA-37 + MA-02 ancestor | settlement and conquest | WAR-PROF ARCH-STONE |
| HA-08 | Magyar (Hungarian) | LF-07 lineage + CA-46 + CA-38 | migration | SUB-PAST then SUB-AGR WAR-HORSE |
| HA-09 | Indo-Persian (Mughal) | CA-30 lineage + CA-46 + CA-41 lineage | conquest and court culture | POL-EMPIRE ART-CALLI ARCH-STONE |
| HA-10 | Mexican Mestizo | CA-70 + MA-03 | colonial | SUB-AGR LAW-CIV |
| HA-11 | Afro-Brazilian | CA-62 + CA-60 + MA-04 + CA-82 | forced migration and plantation | SYN-HIGH FEST-SEAS |
| HA-12 | Caribbean Creole | CA-62 or CA-60 + MA-02, MA-01 or MA-03 | forced migration and plantation | SYN-HIGH |
| HA-13 | Ptolemaic Greco-Egyptian | CA-32 + CA-18 | conquest | STATE-THEOC SYN-HIGH |
| HA-14 | Kushano-Bactrian | CA-31 + HA-02 + CA-41 | migration and empire | POL-EMPIRE SYN-HIGH |
| HA-15 | Malagasy | CA-54 lineage + CA-60 | ocean voyaging | SUB-IRR FOOD-RICE |
| HA-16 | Bulgarian | CA-46 Bulgar + CA-38 | conquest and assimilation | POL-STATE |
| HA-17 | Metis | LF-31 cultures + MA-02 | fur trade | SUB-TRADE SUB-FOR |
| HA-18 | Tibetan Buddhist | RA-06 + RA-15 | missionary contact | CLR-MONAST RIT-MEDIT |
| HA-19 | Shinbutsu (Shinto-Buddhist) | RA-14 + RA-06 | coexistence | SYN-HIGH |


### 4.4 Religious traditions (RA)
| ID | Real-world name | Region | Real-world period | Preconditions | Signature blocks |
|---|---|---|---|---|---|
| RA-01 | Mesopotamian religion | Mesopotamia | 3,500 BCE onward | irrigation, cities, temple institutions | COS-POLY CLR-TEMPLE SPC-TEMPLE RIT-OFFER AFT-SHADE STATE-CIVIC |
| RA-02 | Ancient Egyptian religion | Nile | 3,200 BCE onward | state on the Nile | COS-POLY AFT-JUDG CLR-TEMPLE STATE-THEOC |
| RA-03 | Vedic religion | Northwest South Asia | 1,500 BCE onward | LF-06 herders; oral hymn tradition | COS-POLY RIT-SACR CLR-LINEAGE TXT-ORAL |
| RA-04 | Hinduism | South Asia | 500 BCE to 300 CE | RA-03 plus local traditions; temples | COS-HENO AFT-REBIRTH AFT-LIB RIT-PILG SPC-TEMPLE SYN-HIGH TXT-OPEN |
| RA-05 | Jainism | Ganges plain | 600 to 500 BCE | urban states; ascetic movements; RA-03 present | COS-NONTH ETH-NONVIOL RIT-ASCET CLR-MONAST AFT-LIB DIET-VEG |
| RA-06 | Buddhism | Ganges plain | 500 BCE | urban states; ascetic movements; RA-03 present | COS-NONTH AFT-REBIRTH AFT-LIB CLR-MONAST RIT-MEDIT MIS-UNIV |
| RA-07 | Zoroastrianism | Iranian plateau | 1,500 to 600 BCE (dates debated) | LF-06 Iranian lineage | COS-DUAL GOD-MORAL AFT-JUDG RIT-PURIF CLR-LINEAGE FUN-EXPO |
| RA-08 | Judaism | Southern Levant | 1,000 to 500 BCE | LF-01 lineage; writing; small state or exile community | COS-MONO GOD-MORAL TXT-CANON LAW-REL DIET-PROHIB MIS-ETHNIC |
| RA-09 | Christianity | Levant, then Mediterranean | 1st century CE | RA-08 present; large literate empire with roads | COS-MONO GOD-MORAL AFT-JUDG CLR-HIER MIS-UNIV TXT-CANON |
| RA-10 | Islam | Arabian peninsula | 7th century CE | RA-08 and RA-09 present in the region; caravan cities | COS-MONO GOD-MORAL LAW-REL RIT-PRAYER RIT-FAST RIT-PILG SPC-CENTRE MIS-UNIV CLR-SCHOL |
| RA-11 | Sikhism | Punjab | c. 1500 CE | RA-04 and RA-10 both present in the region | COS-MONO CLR-CONG ETH-CHAR TXT-CANON |
| RA-12 | Daoism | China | 4th century BCE (philosophy), 2nd century CE (organised) | LF-15 lineage; writing | COS-NONTH RIT-MEDIT CLR-MONAST SYN-HIGH |
| RA-13 | Confucian ritual tradition | China | 500 BCE onward | literate officials; state | COS-ANCES ETH-ORDER STATE-CIVIC TXT-CANON CLR-SCHOL |
| RA-14 | Shinto | Japanese islands | by 700 CE as a named tradition | LF-20 lineage | COS-ANIM SPC-NATURE RIT-PURIF CLR-LINEAGE SYN-HIGH |
| RA-15 | Bon | Tibetan plateau | organised by c. 1000 CE | LF-15 lineage | COS-ANIM RIT-TRANCE CLR-MONAST |
| RA-16 | Greek religion | Aegean | 1,500 to 500 BCE | city-states | COS-POLY RIT-SACR RIT-ORACLE SPC-TEMPLE STATE-CIVIC |
| RA-17 | Roman religion | Italy | 700 BCE onward | city-state | COS-POLY STATE-CIVIC SYN-HIGH RIT-ORACLE |
| RA-18 | Celtic religion | Western Europe | 800 BCE onward | LF-06 Celtic lineage | COS-POLY CLR-SCHOL TXT-ORAL SPC-NATURE |
| RA-19 | Germanic and Norse religion | Northern Europe | 500 BCE to 1000 CE | LF-06 Germanic lineage | COS-POLY SPC-NATURE RIT-FEAST |
| RA-20 | Slavic religion | Eastern Europe | 500 CE onward | LF-06 Slavic lineage | COS-POLY SPC-NATURE |
| RA-21 | Tengrism | Eastern steppe | 1st millennium BCE onward | LF-08 or LF-09 lineage; pastoralism | COS-HENO RIT-TRANCE CLR-SHAM SPC-NATURE |
| RA-22 | Siberian and Arctic shamanic traditions | Northern Eurasia | continuous | foraging or herding | COS-ANIM CLR-SHAM RIT-TRANCE |
| RA-23 | Manichaeism | Mesopotamia | 3rd century CE | RA-06, RA-07 and RA-09 in contact | COS-DUAL MIS-UNIV CLR-HIER ETH-PURITY DIET-VEG |
| RA-24 | Mexica religion | Basin of Mexico | 1300 CE onward | ritual calendar; state | COS-POLY RIT-SACR CLR-TEMPLE STATE-THEOC |
| RA-25 | Maya religion | Maya region | 1,000 BCE onward | ritual calendar | COS-POLY STATE-THEOC SPC-TEMPLE |
| RA-26 | Andean religion | Andes | 1400 CE onward (older roots) | ancestor shrines; state | COS-POLY COS-ANCES STATE-THEOC SPC-PILGNET |
| RA-27 | Yoruba religion | Southwest Nigeria | by 1000 CE | LF-02 lineage; cities | COS-HENO RIT-ORACLE SYN-HIGH CLR-TEMPLE |
| RA-28 | Nilotic traditions | Upper Nile | continuous | LF-03 lineage; cattle herding | COS-HENO RIT-SACR |
| RA-29 | Australian ancestral-country traditions | Australia | continuous | LF-39 lineage | COS-ANCES SPC-NATURE (generic and respectful; no sacred content) |
| RA-30 | Polynesian religion | Oceania | 1,000 BCE onward | LF-19 lineage; voyaging | COS-POLY ETH-PURITY CLR-LINEAGE SPC-SHRINE |
| RA-31 | Canaanite religion | Levant | 2,000 BCE onward | LF-01 lineage; city-states | COS-POLY SPC-TEMPLE RIT-OFFER |
| RA-32 | Bahai Faith | Iran | 19th century CE | RA-10 present; print media | COS-MONO MIS-UNIV CLR-CONG |
| RA-33 | Secular and nonreligious worldviews | Any | modern | high literacy; scientific institutions | COS-NONTH CLR-NONE STATE-SEP |

Branches such as Theravada and Mahayana, Sunni and Shia, Catholic, Orthodox and Protestant, or Shaiva and Vaishnava are not separate archetypes. They arise through S4 schism and reform, and are matched as named branches of their parent archetype when their blocks diverge in the real-world direction.

## 5. Proposed mechanic S42: identity emergence and archetype matching

The ID S42 follows a collision check; S41 is the highest in use. The owner is OS-CULTURE, with OS-OBS supplying the observed match for display.

1. **Emergence (ethnogenesis).** A population group, or a set of groups, becomes a new culture identity when it is persistently distinct from its parent identity:
   - blocks and value axes differ beyond a threshold;
   - the groups are separated by language variety, distance or institutions;
   - the distinctness holds for a minimum duration.

   A **hybrid** identity forms when groups of different identities share settlements or institutions with high intermarriage, bilingualism and joint institutions for a minimum duration. Its blocks are weighted by population and prestige. Religious traditions emerge the same way from S4 movements, schisms and reforms.
2. **Matching.** For each identity and each archetype whose preconditions hold:

   score = 0.30 × region overlap + 0.20 × lineage match + 0.50 × block similarity (Jaccard similarity over signature blocks)

   - score ≥ 0.75 → the identity takes the real-world name.
   - 0.55 ≤ score < 0.75 → it keeps its generated name and is described as "akin to" the archetype.
   - score < 0.55 → generated name only.

   Each archetype name is held by at most one living identity at a time. The first and strongest match wins, with ties broken by identity ID.
3. **Persistence.** A matched name stays while the identity exists, even if its blocks drift (real cultures change too). A rematch is checked only at split, merger or schism.
4. **Determinism.** All values are fixed point. Matching runs at the turn boundary in identity-ID order. Matching changes labels only, never simulation quantities.

## 6. Respect and safety policy for real traditions and real people (owner-decided 30 Nov 2026, evening)

Owner decisions:
- Religions are founded by people (S43).
- The game has a mix of generated and real characters (S47), with 500 to 600 real personas.
- Real founders of religions appear **only under strict birth conditions** (section 8, kind BIRTH). For example, Jesus of Nazareth is generated only if his birthplace region is held by the matching culture and faith at the real time of his birth.
- If the strict condition fails, the real founder never appears. A different, generated religious figure arises instead. That figure can head an independent group and be sponsored to form the matching religion, which keeps its real name.
- Real-culture great works carry their real names (section 9).

Safeguards that apply with those decisions:
1. Living religions get accurate, neutral encyclopaedia text in the "In our world..." form.
2. Religious figures, whether real (by birth condition) or generated, have portraits as heads of their religious groups. **Owner-decided (OD-45):** the Prophet Muhammad is depicted aniconically, as a calligraphic name or a veiled figure, as is common in Islamic art. All other figures use ordinary portraits.
3. Real personas exclude:
   - living people;
   - legendary or unverified figures (Abraham, Moses, Laozi and Zoroaster, whose dates cannot be fixed, are always generated);
   - an owner exclusion list. The proposed default covers twentieth-century leaders of totalitarian regimes, perpetrators of genocide, and the early caliphs and the Prophet's companions, who are subject to sectarian sensitivity.
4. Personas marked **Review Y** need legal review before release. These are people who died in 1950 or later, or whose names are also commercial brands (for example Ford, Siemens, Tata or Tesla), where personality or trademark rights may apply.
5. No real scripture is quoted or generated. Generated sacred texts exist only for generated traditions.
6. No tradition is scored as true or false. Conversion, schism, reform and holy war are presented neutrally, through their causes.
7. Human sacrifice, persecution, slavery, conquest and religious violence are recorded at historical scale, at strategic level and without graphic detail.
8. Indigenous traditions are shown generically, with no sacred-site specifics or restricted knowledge.

## 7. Religious and politico-religious order: what the mechanics support

Status: owner-directed as a **core capability** (30 Nov 2026). The specifications below are proposed. The mechanics are registered in the Mechanics tab and in the ownership register, and are implemented in the passes listed.

| Capability | Existing mechanics | New mechanics (proposed 30 Nov 2026) | Pass |
|---|---|---|---|
| Religions founded by figures who arise, lead independent groups and are sponsored or form independently; real if matched, generated otherwise (7.1) | S4, S5 prophets, I13 religious patronage | **S43** Religious founding and movements; **S42** matching | 7a |
| Church hierarchy: sees, councils, investiture, canon law, tithes, sanctions (excommunication and interdict), concordats | S4 administration, S35 to S39 offices, L-series legal layers | **S44** Religious hierarchy, law and jurisdiction | 7a (offices from Pass 5) |
| Papal-state, prince-bishopric and theocratic sovereignty | Form transitions "dynastic to feudal or theocratic" | **S45** Religious sovereignty and theocratic forms | 5 |
| Monastic, mendicant, teaching and military orders, including orders holding land and forces | I-series institutions | **S46** Religious orders | 7a (forces in 7c) |
| Crusade- and jihad-type holy wars, religious coalitions, protection of pilgrims | D7 religious diplomacy (holy wars) | **D24** Holy war coalitions (strategic level) | 5, 7c |
| Holy-Roman-type composite elective empires of 500 to 1,000 members, with houses, votes, elections, diets, circles, courts and reform, available anywhere (7.2) | D4 imperial structures, N10 subjects | **D25** Composite and layered sovereignty | 5 |
| British-India-type paramountcy (princely states, residents, subsidiary alliances, company to crown) | N10 subjects, I5 company sovereignty, D5 | **D26** Paramountcy and indirect rule | 5 |
| Real personas on emergent characters | S5, S6 | **S47** Historical personas | 7a |
| Causally linked story arcs and chains | X10, X15 | **X36** Story arcs and chains (Creative 03 section 8) | 8 |

**How such structures arise.** No structure is placed or scripted. Each form has prerequisites, and the doctrine's form-transition projects cross them: an actor with the prerequisites can pursue the form, and AI actors pursue it through their own utilities (A13). Examples:
- **Papal-state type (S45):** a religious hierarchy (S44) with a supreme see, territory held in its own right, recognition by other polities (D-series) and administrative capacity.
- **Holy-Roman type (D25):**
  - many polities under one elective crown;
  - electors fixed by charter, some of them ecclesiastical;
  - a diet;
  - immediacy rules;
  - weak central fiscal capacity relative to its members;
  - a shared religious hierarchy, or a religious settlement among several.
- **British-India type (D26):**
  - a paramount power, often a chartered company first (I5);
  - treaties of subordinate alliance with internally autonomous rulers;
  - residents at their courts;
  - paramountcy over their foreign affairs and defence;
  - lapse and annexation rules;
  - a possible transfer from company to crown.
- **Crusade type (D24):**
  - a religious authority able to call a holy war (S44);
  - a casus belli recognised by that faith, such as recovery of a sacred site or protection of pilgrims or co-religionists;
  - incentives for those who join, recorded as legitimacy, merit and recognised claims rather than flat bonuses;
  - multinational participation;
  - possible military orders (S46).

### 7.1 How a religion is founded (S43, owner-defined)
1. **A figure arises.** Religious figures emerge from the population where the religious conditions are met: spiritual demand, contact between traditions, crisis, literacy, and patrons. A BIRTH persona (section 8) is one such figure, generated only under its strict condition. Every figure has a portrait.
2. **An independent group forms.** The figure heads an independent religious group, or pantheon group, with followers, a doctrine assembled from the religion blocks (section 3) and a reputation. Players, AI polities, institutions and wealthy individuals can see the group.
3. **Sponsorship.** Any actor can sponsor the figure or the group through existing commands (CMD-CULTURE-SPONSOR, CMD-ORG-FOUND). The religion is then formed **under that sponsor**: the sponsor's offices, institutions and treasury support it. If the blocks and region match an archetype (S42), the religion takes the real name, for example Christianity, even when the founder is a generated figure.
4. **Independent formation.** If no actor sponsors the group within a set time (proposed: 2 generations, about 50 years), the religion forms on its own as an **independent religious pantheon**, with no state patron.
5. **Later endorsement.** Any polity or political institution can later endorse an existing religion: by adopting it as state religion, by founding sees and orders, or by winning recognition from its hierarchy. It can then follow the **defender of the faith** process (D7), which conveys standing in the hierarchy (S44) and rights in holy war calls (D24).
6. Schism, reform and syncretism continue through S4. A sponsor's influence over doctrine and offices is a real authority relation (S36), not a bonus.

### 7.2 Composite empires and the papacy at full depth (D25, S44, S45)
Owner direction: a composite empire of 500 to 600 or more member entities, with houses, elections, votes, voting rights and internal reformations, must be achievable anywhere the conditions are right, not only in central Europe.

**Members.** Any polity type can be a member:
- principalities, duchies and counties;
- ecclesiastical principalities, such as a prince-bishopric;
- free cities;
- imperial knights and abbeys;
- leagues.

Each member keeps its own government, law, treasury and forces. Members owe **obligations** that the composite records and enforces: attendance at court or the diet (including alternate-residence rules), hostages, assessed quotas of troops, money or produce, and a rank that reflects their relationship to the crown (for example kin, long-standing or newly submitted). **Immediacy** (whether a member is directly subject to the crown, or only through another member) is a recorded right (S36).

**Houses.** Dynasties (S6) hold members by inheritance, partition, marriage, purchase and pledge. A house can hold several members, and several votes, at once.

**Colleges and votes.** The diet has colleges; the default template is electors, princes and cities, all configurable. A member's vote may be:
- an individual vote;
- a shared vote within a curia;
- none.

Votes attach to members, not to persons. Inheritance, partition, mediatisation and elevation change who holds them. A resolution passes when the colleges agree by their own rules (majority, unanimity or parity on religious matters).

**Elections.**
- The crown is elective. Electors are offices (S35); some are ex officio church offices (S44).
- Candidates negotiate binding capitulations of election, which are recorded constraints on authority (S36).
- A successor can be elected during the incumbent's life.
- Bribery and foreign influence are possible and shown with their legality.
- An interregnum follows the vacancy rules (S39).
- Coronation by a supreme religious see (S44) can be a legitimacy condition, if the charter requires it.

**Institutions of the empire:**
- a diet with sessions, agendas and recesses;
- regional circles that raise contributions (a matriculation of troops and money) and keep the peace;
- an imperial chamber court and a court council, with appeals and privileges of exemption;
- an imperial church, whose prince-bishops are elected by chapters;
- a public peace that forbids feuds between members.

**Religious settlements.** The diet can adopt:
- a rule that the ruler's faith decides the territory's faith, with exemptions and a reference year;
- parity bodies;
- toleration.

These are D-series treaties and S36 rights.

**Reform and fate.**
- Reform projects (courts, taxes, peace, army) are ordinary projects that need diet resolutions.
- Mediatisation and secularisation can absorb small members.
- The empire can centralise into a single state, fragment, or be dissolved by treaty or by force. All of these come from the mechanics, never from a script.

**The papacy and religious states.**
- A supreme see is an S44 office elected by its college (a conclave), with:
  - a curia;
  - legates and nuncios;
  - councils;
  - the powers of investiture, sanction and coronation;
  - the right to call a holy war (D24).
- Its temporal domain is a religious state (S45) and can itself be a member of a composite empire.
- A disputed election can produce rival claimants. This is S34's divided polity applied to a hierarchy.

**Prerequisites.** A composite empire becomes available when all of these hold:
- many polities share a crown or a legitimacy source (a coronation authority or a shared legal tradition);
- the central crown's fiscal and military capacity is weak relative to its members;
- the electors or estates have institutional capacity;
- there is a shared or settled religious order.

The same machinery can produce forms akin to:
- a feudal Zhou order;
- a shogunate with hundreds of domains;
- an elective commonwealth;
- a confederation of cantons;
- a federal union of provinces.

**Scale.** The design must support at least 1,000 members per composite empire:
- votes and tallies are linear in the number of members;
- members use the polity data layout;
- AI members plan hierarchically (A13).

These are performance requirements for Pass 5.

### 7.3 Layering
Yes: these structures form layers on top of one another, joined through offices.
- **Layer 1:** polities (OS-POLITY, OS-ENTITY).
- **Layer 2:** composite and paramount structures (D25, D26, in OS-DIPLO), which have their own offices, law, courts and contributions.
- **Layer 3:** cross-border religious hierarchies (S44, in OS-INST) and religious states (S45, in OS-POLITY).

One person can hold offices in every layer at once. A prince-bishop, for example, is a see office (layer 3), the ruler of a member (layer 1) and an elector (layer 2), all held ex officio through the S35 to S39 authority graph. No new owner system is needed.

### 7.4 Political structure templates (PS): how historical systems emerge

Status: owner question of 30 Nov 2026 (evening). None of these structures is scripted. Each is a combination of mechanics that any actor can reach when the prerequisites hold, through ordinary projects, treaties, offices and rights. AI actors also pursue them where their utilities favour them (A13). The game recognises a combination and names it, through S42 matching, only when it matches the real case.

| ID | Structure | Built from | Prerequisites that make it emerge |
|---|---|---|---|
| PS-01 | Shogunate (dual authority with military domains) | a nominal sovereign keeps legitimacy and coronation rights while an hereditary military office holds effective power by delegated grant (S35, S36, S39); D25 members as domains with assessed output, ranks by loyalty, and attendance and hostage obligations; S48 kokudaka-type assessment | a sacral monarchy with low military capacity; a warrior class with land rights; a victorious warlord after civil war (S34) |
| PS-02 | Bureaucratic empire with a mandate ideology (Imperial China type) | S48 core provinces, prefectures and counties under appointed officials with rotation and avoidance rules; S35 examination eligibility; censorate-type oversight institution (I-series); legitimacy tied to order, harvests and disasters through group legitimacy (S30) and ETH-ORDER culture blocks; N10 tributaries in a tributary order | writing and literate officials (merit civil service); large agrarian surplus; unification of a core region |
| PS-03 | Company paramountcy (East India Company type) | a chartered company (I5) with forces and revenue rights; S48 presidencies as directly administered company provinces under governors and councils; D26 princely states with residents, subsidiary alliances and lapse; revenue rights granted by a nominal sovereign (diwani type, S36 right separate from sovereignty); state oversight of the company (S36, I6); transfer from company to crown (D26) | a charter from a home state; maritime trade dominance; a fragmenting land empire; superior military organisation |
| PS-04 | Crown paramountcy (Raj type) | the same as PS-03 after a company-to-crown transfer: a viceroy-type office, provinces, princely states and a precedence order | PS-03, plus a crisis or a decision of the home state |
| PS-05 | Holy-Roman-type composite empire | D25 at full depth (section 7.2), with S44 and S45 layered on top | section 7.2 prerequisites |
| PS-06 | Papal-state type religious sovereignty | S44 supreme see plus S45 temporal domain, possibly a D25 member | a cross-border hierarchy with endowments and recognition |
| PS-07 | Mansabdari-type service nobility (Mughal type) | S35 ranked offices with assignable revenue grants (S48 jagir-type) that rotate and do not pass by inheritance | a conquest empire with a large military aristocracy and cash revenue |
| PS-08 | Timar and millet system (Ottoman type) | S48 service land grants; self-governing religious communities as institutions (I-series, S44) with their own law for personal status | a multi-faith empire; cavalry service tenure |
| PS-09 | Caliph and sultan (Abbasid and Seljuk type) | a religious sovereign keeps legitimacy while a military ruler holds effective power by investiture (S36, S44) | a declining universal sovereign; strong regional military dynasties |
| PS-10 | Feudal pyramid (Zhou or medieval European type) | N10 vassalage chains; S48 fiefs with service obligations; D25-like obligations without an elective crown | weak central fiscal capacity; heavy cavalry or chariot elites; land as the main revenue |
| PS-11 | Elective commonwealth (Polish-Lithuanian type) | D25 variant with a single crown elected by the whole nobility; a diet with veto rules | a personal union of crowns; a numerous nobility with privileges |
| PS-12 | Confederation of cantons or provinces (Swiss and Dutch type) | D25 variant with no crown; a diet of members; a shared defence treaty | small polities facing a common threat; trade wealth |
| PS-13 | Merchant republic and league (Venice and Hanse type) | institutions of merchant governance (I-series, S35 elected offices); trade leagues as treaties with shared enforcement (D-series) | maritime or river trade dominance; urban autonomy |
| PS-14 | Decimal-tribute empire (Inca type) | S48 labour-tribute assessment (corvée, E11); state storehouses; road and relay networks; resettlement policy | a terrace-agrarian economy; a conquest dynasty; a record system (quipu-type) |

What the existing mechanics already covered:
- offices and appointment (S35 to S39);
- separate rights for ownership, administration, taxation and sovereignty (S36, and the cartography rights model);
- administrative reach (N12);
- land tenure (P24);
- tribute, corvée and tax systems (E11);
- subjects (N10);
- company sovereignty (I5);
- administrative units (P38).

What was added for these templates:
- **S48** unifies each territory's administrative status and revenue system;
- **D25** now also covers member obligations: attendance at court, hostages, assessed quotas and ranks of members.

## 8. Historical personas (PF): 570 real people

A persona is a real person's name, epithet and portrait style applied to a character. There are two kinds:
- **DEED.** The persona is assigned to the emergent character who performs the signature deed in a matched culture. A deed written as `tech:<id>` means discovering that TIDR technology. Real dates are reference only.
- **BIRTH** (religious founders only). The character is generated at the real date, in the real place, only if the stated condition holds. On coming of age, the character heads an independent religious group (section 7.1). If the condition fails, the persona never appears.

Each persona is used at most once per world, and the character's life plays out in the simulation. **Review Y** means legal review is needed before release (section 6). The owner can extend the list to about 600.

| ID | Real person | Archetype | Role | Real-world dates | Kind | Signature deed or birth condition | Review |
|---|---|---|---|---|---|---|---|
| PF-001 | Enheduanna | CA-17 | priestess and poet | fl. c. 2285 to 2250 BCE | DEED | first named author: temple hymns written in a CA-17 polity | - |
| PF-002 | Sargon of Akkad | CA-17 | ruler | c. 2334 to 2279 BCE | DEED | first unification of the Mesopotamian city-states | - |
| PF-003 | Naram-Sin | CA-17 | ruler | r. c. 2254 to 2218 BCE | DEED | ruler of a unified Mesopotamia claims divine kingship | - |
| PF-004 | Ur-Nammu | CA-16 | ruler | r. c. 2112 to 2095 BCE | DEED | tech:codified_law in a CA-16 polity | - |
| PF-005 | Gudea of Lagash | CA-16 | ruler | r. c. 2144 to 2124 BCE | DEED | temple-building ruler of a Sumerian city-state | - |
| PF-006 | Shamshi-Adad I | CA-28 | ruler | r. c. 1808 to 1776 BCE | DEED | founds an Upper Mesopotamian kingdom | - |
| PF-007 | Hammurabi | CA-29 | ruler | r. c. 1792 to 1750 BCE | DEED | a written law code enacted in a polity ruling Babylon | - |
| PF-008 | Tiglath-Pileser III | CA-28 | ruler | r. 745 to 727 BCE | DEED | Assyrian provincial reform and standing army | - |
| PF-009 | Sennacherib | CA-28 | ruler | r. 705 to 681 BCE | DEED | aqueduct and palace programme at an Assyrian capital | - |
| PF-010 | Ashurbanipal | CA-28 | ruler | r. 669 to c. 631 BCE | DEED | royal library assembled at an Assyrian capital | - |
| PF-011 | Nebuchadnezzar II | CA-29 | ruler | r. c. 605 to 562 BCE | DEED | rebuilds Babylon with great gates and walls | - |
| PF-012 | Nabonidus | CA-29 | ruler | r. 556 to 539 BCE | DEED | antiquarian king excavates temple foundations | - |
| PF-013 | Imhotep | CA-18 | architect and official | c. 27th century BCE | DEED | first monumental stone tomb completed | - |
| PF-014 | Khufu | CA-18 | ruler | r. c. 2589 to 2566 BCE | DEED | commissions the largest pyramid tomb | - |
| PF-015 | Hatshepsut | CA-18 | ruler | r. c. 1479 to 1458 BCE | DEED | a female ruler commissions a great temple and a trade expedition | - |
| PF-016 | Senenmut | CA-18 | architect and steward | fl. c. 1470 BCE | DEED | architect of a queen's mortuary temple | - |
| PF-017 | Thutmose III | CA-18 | ruler | r. c. 1479 to 1425 BCE | DEED | Egyptian-culture empire reaches its greatest extent | - |
| PF-018 | Akhenaten | CA-18 | ruler | r. c. 1353 to 1336 BCE | DEED | a ruler imposes worship of a single deity | - |
| PF-019 | Nefertiti | CA-18 | queen | c. 1370 to c. 1330 BCE | DEED | co-regent queen during a religious revolution | - |
| PF-020 | Tutankhamun | CA-18 | ruler | r. c. 1332 to 1323 BCE | DEED | boy king restores the old cults | - |
| PF-021 | Ramesses II | CA-18 | ruler | r. 1279 to 1213 BCE | DEED | a long reign with a peace treaty with a rival empire | - |
| PF-022 | Piye | CA-57 | ruler | r. c. 744 to 714 BCE | DEED | a Kushite ruler conquers Egypt | - |
| PF-023 | Taharqa | CA-57 | ruler | r. 690 to 664 BCE | DEED | Kushite ruler of the Nile builds widely | - |
| PF-024 | Hiram I of Tyre | CA-25 | ruler | r. c. 980 to 947 BCE | DEED | Phoenician king organises long-distance trading fleets | - |
| PF-025 | Cyrus the Great | CA-30 | ruler | c. 600 to 530 BCE | DEED | an Iranian polity conquers Babylon | - |
| PF-026 | Cambyses II | CA-30 | ruler | r. 530 to 522 BCE | DEED | Persian-type empire conquers Egypt | - |
| PF-027 | Darius I | CA-30 | ruler | r. 522 to 486 BCE | DEED | an imperial road and province system established | - |
| PF-028 | Xerxes I | CA-30 | ruler | r. 486 to 465 BCE | DEED | Persian-type empire invades the Aegean | - |
| PF-029 | Solon | CA-32 | lawgiver | c. 630 to c. 560 BCE | DEED | debt relief and law reform in an Aegean city-state | - |
| PF-030 | Cleisthenes | CA-32 | statesman | fl. 508 BCE | DEED | democratic constitution in a city-state | - |
| PF-031 | Themistocles | CA-32 | statesman | c. 524 to 459 BCE | DEED | a city-state builds a war fleet from silver revenue | - |
| PF-032 | Leonidas I | CA-32 | ruler | d. 480 BCE | DEED | a last stand at a mountain pass against an empire | - |
| PF-033 | Pericles | CA-32 | statesman | c. 495 to 429 BCE | DEED | a city-state assembly funds a great temple | - |
| PF-034 | Phidias | CA-32 | sculptor | c. 480 to 430 BCE | DEED | colossal cult statue completed | - |
| PF-035 | Thales of Miletus | CA-32 | philosopher | c. 624 to c. 546 BCE | DEED | first natural philosophy in an Ionian city | - |
| PF-036 | Pythagoras | CA-32 | philosopher | c. 570 to c. 495 BCE | DEED | tech:number_theory in a CA-32 polity | - |
| PF-037 | Herodotus | CA-32 | historian | c. 484 to c. 425 BCE | DEED | tech:chronicles: a first critical history in prose | - |
| PF-038 | Thucydides | CA-32 | historian | c. 460 to c. 400 BCE | DEED | history of a war between city-state leagues | - |
| PF-039 | Socrates | CA-32 | philosopher | c. 470 to 399 BCE | DEED | a philosopher is tried and executed by his city | - |
| PF-040 | Plato | CA-32 | philosopher | c. 427 to 347 BCE | DEED | an academy founded in a city-state | - |
| PF-041 | Aristotle | CA-32 | scholar | 384 to 322 BCE | DEED | tech:syllogistic_logic | - |
| PF-042 | Hippocrates | CA-32 | physician | c. 460 to c. 370 BCE | DEED | tech:clinical_observation | - |
| PF-043 | Democritus | CA-32 | philosopher | c. 460 to c. 370 BCE | DEED | an atomist theory of matter proposed | - |
| PF-044 | Aeschylus | CA-32 | playwright | c. 525 to 456 BCE | DEED | tragic drama established at civic festivals | - |
| PF-045 | Sophocles | CA-32 | playwright | c. 497 to 406 BCE | DEED | a civic theatre tradition flourishes | - |
| PF-046 | Euripides | CA-32 | playwright | c. 480 to c. 406 BCE | DEED | a civic theatre tradition flourishes | - |
| PF-047 | Sappho | CA-32 | poet | c. 630 to c. 570 BCE | DEED | lyric poetry from an Aegean island | - |
| PF-048 | Philip II of Macedon | CA-32 | ruler | 382 to 336 BCE | DEED | a northern Hellenic kingdom dominates the city-states | - |
| PF-049 | Alexander the Great | CA-32 | ruler | 356 to 323 BCE | DEED | a Hellenic ruler conquers the Persian-type empire | - |
| PF-050 | Ptolemy I Soter | HA-13 | ruler | c. 367 to 282 BCE | DEED | founds a Greco-Egyptian dynasty | - |
| PF-051 | Seleucus I Nicator | HA-02 | ruler | c. 358 to 281 BCE | DEED | founds a Hellenistic empire in Asia | - |
| PF-052 | Euclid | HA-13 | mathematician | fl. c. 300 BCE | DEED | tech:deductive_geometry | - |
| PF-053 | Archimedes | CA-32 | mathematician and engineer | c. 287 to c. 212 BCE | DEED | tech:hydrostatics | - |
| PF-054 | Eratosthenes | HA-13 | scholar | c. 276 to c. 194 BCE | DEED | tech:earth_measurement | - |
| PF-055 | Hipparchus | CA-32 | astronomer | c. 190 to c. 120 BCE | DEED | tech:trigonometry | - |
| PF-056 | Apollonius of Perga | HA-02 | mathematician | c. 240 to c. 190 BCE | DEED | tech:conic_sections | - |
| PF-057 | Ctesibius | HA-13 | engineer | fl. 270 BCE | DEED | tech:piston_pump | - |
| PF-058 | Hero of Alexandria | HA-13 | engineer | c. 10 to c. 70 CE | DEED | tech:aeolipile | - |
| PF-059 | Claudius Ptolemy | HA-13 | astronomer and geographer | c. 100 to c. 170 CE | DEED | tech:mapmaking: a world geography with coordinates | - |
| PF-060 | Galen | CA-32 | physician | 129 to c. 216 CE | DEED | a systematic medicine of the Roman-culture world | - |
| PF-061 | Pyrrhus of Epirus | CA-32 | ruler | 319 to 272 BCE | DEED | costly victories against an Italian republic | - |
| PF-062 | Hannibal | CA-25 | general | 247 to c. 183 BCE | DEED | a Phoenician-culture army crosses a major mountain range to invade | - |
| PF-063 | Scipio Africanus | CA-34 | general | 236 to 183 BCE | DEED | a Roman-culture army defeats a Phoenician-culture power at home | - |
| PF-064 | Cato the Elder | CA-34 | statesman | 234 to 149 BCE | DEED | a censor campaigns for austerity and war | - |
| PF-065 | Gaius Marius | CA-34 | general | 157 to 86 BCE | DEED | a professional army reform in a Roman-culture republic | - |
| PF-066 | Sulla | CA-34 | general and dictator | 138 to 78 BCE | DEED | a general marches on his own capital | - |
| PF-067 | Pompey | CA-34 | general | 106 to 48 BCE | DEED | a general clears the sea of pirates and annexes the east | - |
| PF-068 | Julius Caesar | CA-34 | general and statesman | 100 to 44 BCE | DEED | a Roman-culture republic falls to one commander | - |
| PF-069 | Cicero | CA-34 | orator and statesman | 106 to 43 BCE | DEED | a great orator defends a republic | - |
| PF-070 | Augustus | CA-34 | ruler | 63 BCE to 14 CE | DEED | the first emperor of a Roman-culture polity | - |
| PF-071 | Marcus Agrippa | CA-34 | general and builder | c. 63 to 12 BCE | DEED | builds aqueducts and a domed temple for an emperor | - |
| PF-072 | Virgil | CA-34 | poet | 70 to 19 BCE | DEED | a national epic for a Roman-culture empire | - |
| PF-073 | Ovid | CA-34 | poet | 43 BCE to c. 17 CE | DEED | a poet exiled by an emperor | - |
| PF-074 | Livy | CA-34 | historian | c. 59 BCE to 17 CE | DEED | a history of Rome from its foundation | - |
| PF-075 | Vitruvius | CA-34 | architect | c. 80 to c. 15 BCE | DEED | a treatise on architecture and machines | - |
| PF-076 | Seneca the Younger | CA-34 | philosopher | c. 4 BCE to 65 CE | DEED | Stoic adviser to an emperor | - |
| PF-077 | Pliny the Elder | CA-34 | naturalist | 23 to 79 CE | DEED | tech:natural_history: an encyclopaedic natural history | - |
| PF-078 | Tacitus | CA-34 | historian | c. 56 to c. 120 CE | DEED | annals of an empire written | - |
| PF-079 | Trajan | CA-34 | ruler | 53 to 117 CE | DEED | a Roman-culture empire reaches its greatest extent | - |
| PF-080 | Hadrian | CA-34 | ruler | 76 to 138 CE | DEED | a frontier wall and consolidation | - |
| PF-081 | Marcus Aurelius | CA-34 | ruler and philosopher | 121 to 180 CE | DEED | a philosopher emperor on the frontier | - |
| PF-082 | Septimius Severus | CA-34 | ruler | 145 to 211 CE | DEED | an emperor from the African provinces | - |
| PF-083 | Diocletian | CA-34 | ruler | c. 244 to 311 CE | DEED | an empire divided among four rulers | - |
| PF-084 | Constantine the Great | CA-34 | ruler | c. 272 to 337 CE | DEED | an emperor adopts RA-09 and founds a new capital | - |
| PF-085 | Theodosius I | CA-34 | ruler | 347 to 395 CE | DEED | RA-09 made the state religion | - |
| PF-086 | Spartacus | CA-34 | rebel leader | c. 103 to 71 BCE | DEED | a great revolt of the unfree in an Italian republic | - |
| PF-087 | Boudica | CA-35 | queen and rebel leader | d. c. 61 CE | DEED | a Celtic-culture queen leads a revolt against an empire | - |
| PF-088 | Vercingetorix | CA-35 | chief | c. 82 to 46 BCE | DEED | a Celtic-culture coalition resists conquest | - |
| PF-089 | Arminius | CA-36 | chief | c. 18 BCE to 21 CE | DEED | Germanic-culture tribes destroy an imperial army in a forest | - |
| PF-090 | Zenobia | CA-27 | queen | c. 240 to c. 274 CE | DEED | a Syrian queen breaks away from an empire | - |
| PF-091 | Cleopatra VII | HA-13 | ruler | 69 to 30 BCE | DEED | the last ruler of a Greco-Egyptian polity | - |
| PF-092 | Mani | RA-23 | religious founder | 216 to 274 or 277 CE | BIRTH | born 216 CE near Ctesiphon in Mesopotamia while RA-07 and RA-09 are present there | - |
| PF-093 | Ezana of Aksum | CA-58 | ruler | r. c. 320 to c. 360 CE | DEED | an Aksumite king adopts RA-09 | - |
| PF-094 | Shapur I | CA-30 | ruler | r. 240 to 270 CE | DEED | an Iranian empire captures a rival emperor | - |
| PF-095 | Khosrow I | CA-30 | ruler | r. 531 to 579 CE | DEED | tax and military reform in an Iranian empire | - |
| PF-096 | Chandragupta Maurya | CA-41 | ruler | r. c. 321 to 297 BCE | DEED | Gangetic polity unifies northern South Asia | - |
| PF-097 | Chanakya | CA-41 | statesman | fl. c. 320 BCE | DEED | a treatise on statecraft and economy | - |
| PF-098 | Ashoka | CA-41 | ruler | r. c. 268 to 232 BCE | DEED | a ruler adopts RA-06 and issues edicts of toleration | - |
| PF-099 | Panini | CA-39 | grammarian | fl. c. 4th century BCE | DEED | tech:grammar_lexicography: a complete grammar of a classical language | - |
| PF-100 | Kanishka | HA-14 | ruler | r. c. 127 to 150 CE | DEED | a Kushan-type ruler patronises RA-06 | - |
| PF-101 | Samudragupta | CA-41 | ruler | r. c. 335 to 375 CE | DEED | a Gangetic empire expands by conquest | - |
| PF-102 | Chandragupta II | CA-41 | ruler | r. c. 375 to 415 CE | DEED | a classical golden age in a Gangetic empire | - |
| PF-103 | Kalidasa | CA-41 | poet and playwright | fl. 4th to 5th century CE | DEED | classical court drama and poetry | - |
| PF-104 | Aryabhata | CA-41 | astronomer and mathematician | 476 to 550 CE | DEED | tech:place_value | - |
| PF-105 | Varahamihira | CA-41 | astronomer | c. 505 to 587 CE | DEED | a compendium of astronomy | - |
| PF-106 | Brahmagupta | CA-41 | mathematician | c. 598 to c. 668 CE | DEED | rules for zero and negative numbers | - |
| PF-107 | Sushruta | CA-41 | physician | fl. c. 6th century BCE (uncertain) | DEED | tech:surgical_instruments: a surgical treatise | - |
| PF-108 | Harsha | CA-41 | ruler | c. 590 to 647 CE | DEED | a northern Indian empire with patronage of learning | - |
| PF-109 | Pulakeshin II | CA-41 | ruler | r. 610 to 642 CE | DEED | a Deccan kingdom halts a northern empire | - |
| PF-110 | Adi Shankara | RA-04 | philosopher and teacher | c. 700 to 750 CE | DEED | a non-dualist school and monastic network founded | - |
| PF-111 | Ramanuja | RA-04 | philosopher and teacher | 1017 to 1137 CE | DEED | a devotional philosophical school founded | - |
| PF-112 | Rajaraja Chola I | MA-22 | ruler | r. 985 to 1014 CE | DEED | a Tamil-culture polity builds a great temple and a navy | - |
| PF-113 | Rajendra Chola I | MA-22 | ruler | r. 1014 to 1044 CE | DEED | a Tamil-culture navy raids across the Bay of Bengal | - |
| PF-114 | Basava | RA-04 | reformer and poet | 1131 to 1167 CE | DEED | a devotional reform movement against hierarchy | - |
| PF-115 | Bhaskara II | CA-41 | mathematician | 1114 to 1185 CE | DEED | advanced algebra and astronomy treatises | - |
| PF-116 | Prithviraj Chauhan | CA-41 | ruler | c. 1166 to 1192 CE | DEED | a Rajput king fights invaders from the north-west | - |
| PF-117 | Kabir | RA-04 | poet and mystic | c. 1398 to c. 1448 CE | DEED | devotional verse bridging two traditions | - |
| PF-118 | Krishnadevaraya | MA-23 | ruler | r. 1509 to 1529 CE | DEED | a southern empire at its height | - |
| PF-119 | Mirabai | RA-04 | poet | c. 1498 to c. 1547 CE | DEED | devotional poetry of a Rajput princess | - |
| PF-120 | Tulsidas | RA-04 | poet | c. 1532 to 1623 CE | DEED | a vernacular retelling of an epic | - |
| PF-121 | Babur | HA-09 | ruler | 1483 to 1530 CE | DEED | a Timurid prince founds an empire in South Asia | - |
| PF-122 | Akbar | HA-09 | ruler | 1542 to 1605 CE | DEED | an Indo-Persian empire with a policy of religious toleration | - |
| PF-123 | Jahangir | HA-09 | ruler | 1569 to 1627 CE | DEED | patron of miniature painting and natural history | - |
| PF-124 | Shah Jahan | HA-09 | ruler | 1592 to 1666 CE | DEED | a great mausoleum completed | - |
| PF-125 | Aurangzeb | HA-09 | ruler | 1618 to 1707 CE | DEED | an Indo-Persian empire reaches its greatest extent | - |
| PF-126 | Shivaji | MA-21 | ruler | 1630 to 1680 CE | DEED | a Marathi-culture polity founded against an empire | - |
| PF-127 | Baji Rao I | MA-21 | general | 1700 to 1740 CE | DEED | a Maratha general expands north at speed | - |
| PF-128 | Ranjit Singh | MA-20 | ruler | 1780 to 1839 CE | DEED | a Punjabi empire founded | - |
| PF-129 | Tipu Sultan | MA-23 | ruler | 1751 to 1799 CE | DEED | iron-cased war rockets fielded against a paramount power (strategic level) | - |
| PF-130 | Rani Lakshmibai | MA-21 | queen | c. 1828 to 1858 CE | DEED | a queen leads resistance to annexation by a paramount power | - |
| PF-131 | Ram Mohan Roy | MA-19 | reformer | 1772 to 1833 CE | DEED | a reform society founded in a Bengali city | - |
| PF-132 | Ishwar Chandra Vidyasagar | MA-19 | reformer and educator | 1820 to 1891 CE | DEED | widow remarriage law and Bengali primers | - |
| PF-133 | Swami Vivekananda | RA-04 | teacher | 1863 to 1902 CE | DEED | a religious teacher addresses a world parliament of religions | - |
| PF-134 | Jamsetji Tata | MA-48 | industrialist | 1839 to 1904 CE | DEED | a South Asian industrial house founds a steelworks plan | Y |
| PF-135 | Srinivasa Ramanujan | MA-22 | mathematician | 1887 to 1920 CE | DEED | self-taught mathematical genius recognised abroad | - |
| PF-136 | Jagadish Chandra Bose | MA-19 | scientist | 1858 to 1937 CE | DEED | tech:radio_communication: early millimetre-wave research | - |
| PF-137 | Rabindranath Tagore | MA-19 | poet | 1861 to 1941 CE | DEED | a South Asian poet receives a world literary prize | - |
| PF-138 | Mahatma Gandhi | MA-48 | leader | 1869 to 1948 CE | DEED | mass non-violent resistance wins independence | - |
| PF-139 | B. R. Ambedkar | MA-21 | jurist and reformer | 1891 to 1956 CE | DEED | chief drafter of a new national constitution | Y |
| PF-140 | Jawaharlal Nehru | MA-18 | statesman | 1889 to 1964 CE | DEED | first prime minister of a new republic | Y |
| PF-141 | Vallabhbhai Patel | MA-48 | statesman | 1875 to 1950 CE | DEED | integration of princely states into one union | Y |
| PF-142 | C. V. Raman | MA-22 | physicist | 1888 to 1970 CE | DEED | tech:spectroscopy: discovery of light scattering effect | Y |
| PF-143 | Siddhartha Gautama | RA-06 | religious founder | c. 563 to 483 BCE or c. 480 to 400 BCE | BIRTH | born at Lumbini within the window 563 to 480 BCE while the region is held by a CA-39 or CA-41 population with RA-03 present | - |
| PF-144 | Mahavira | RA-05 | religious teacher | c. 599 to 527 BCE (traditional) | BIRTH | born near Vaishali within the window 599 to 540 BCE while the region is held by a CA-41 population with RA-03 present | - |
| PF-145 | Guru Nanak | RA-11 | religious founder | 1469 to 1539 CE | BIRTH | born 1469 CE at Talwandi in the Punjab while the region is held by an MA-20 population with RA-04 and RA-10 present | - |
| PF-146 | Confucius | CA-43 | teacher and philosopher | 551 to 479 BCE | BIRTH | born 551 BCE in the state of Lu (Qufu) while the region is held by a CA-43 population | - |
| PF-147 | Mozi | CA-43 | philosopher | c. 470 to c. 391 BCE | DEED | a school of universal care and defensive engineering | - |
| PF-148 | Mencius | CA-43 | philosopher | c. 372 to c. 289 BCE | DEED | a teacher argues that rulers lose the mandate by misrule | - |
| PF-149 | Qin Shi Huang | CA-43 | ruler | 259 to 210 BCE | DEED | the Chinese states unified with standard writing and measures | - |
| PF-150 | Li Si | CA-43 | chancellor | c. 280 to 208 BCE | DEED | standardisation of script, weights and laws | - |
| PF-151 | Liu Bang | CA-44 | ruler | 256 to 195 BCE | DEED | a commoner founds a lasting dynasty | - |
| PF-152 | Emperor Wu of Han | CA-44 | ruler | 156 to 87 BCE | DEED | state monopolies and expansion to the west | - |
| PF-153 | Zhang Qian | CA-44 | envoy and explorer | d. 113 BCE | DEED | an envoy opens routes to Central Asia | - |
| PF-154 | Sima Qian | CA-44 | historian | c. 145 to c. 86 BCE | DEED | a comprehensive history of the known world | - |
| PF-155 | Cai Lun | CA-44 | official and inventor | c. 50 to 121 CE | DEED | tech:paper_making | - |
| PF-156 | Zhang Heng | CA-44 | scholar | 78 to 139 CE | DEED | a seismoscope or advanced astronomy in a Han-culture polity | - |
| PF-157 | Ban Zhao | CA-44 | historian and scholar | c. 45 to c. 117 CE | DEED | a woman completes a dynastic history | - |
| PF-158 | Cao Cao | CA-44 | warlord and statesman | 155 to 220 CE | DEED | a chancellor dominates a failing dynasty | - |
| PF-159 | Zhuge Liang | CA-44 | chancellor and strategist | 181 to 234 CE | DEED | a chancellor sustains a smaller kingdom by strategy | - |
| PF-160 | Wang Xizhi | CA-44 | calligrapher | 303 to 361 CE | DEED | a model of calligraphy for centuries | - |
| PF-161 | Emperor Taizong of Tang | MA-24 | ruler | 598 to 649 CE | DEED | a cosmopolitan empire consolidated | - |
| PF-162 | Wu Zetian | MA-24 | ruler | 624 to 705 CE | DEED | a woman rules as emperor in her own name | - |
| PF-163 | Xuanzang | MA-24 | monk and traveller | 602 to 664 CE | DEED | a pilgrim brings texts from South Asia and translates them | - |
| PF-164 | Li Bai | MA-24 | poet | 701 to 762 CE | DEED | celebrated court and wandering poetry | - |
| PF-165 | Du Fu | MA-24 | poet | 712 to 770 CE | DEED | poetry of war and hardship | - |
| PF-166 | Bi Sheng | MA-24 | inventor | c. 990 to 1051 CE | DEED | tech:printing_press: movable type invented | - |
| PF-167 | Shen Kuo | MA-24 | scholar | 1031 to 1095 CE | DEED | tech:magnetic_compass described for navigation | - |
| PF-168 | Su Song | MA-24 | scholar and engineer | 1020 to 1101 CE | DEED | an astronomical clock tower built | - |
| PF-169 | Wang Anshi | MA-24 | chancellor | 1021 to 1086 CE | DEED | sweeping fiscal reforms | - |
| PF-170 | Yue Fei | MA-24 | general | 1103 to 1142 CE | DEED | a loyal general executed by his court | - |
| PF-171 | Zhu Xi | MA-24 | philosopher | 1130 to 1200 CE | DEED | a synthesis that becomes the examination canon | - |
| PF-172 | Kublai Khan | CA-47 | ruler | 1215 to 1294 CE | DEED | a steppe dynasty rules all of China | - |
| PF-173 | Hongwu Emperor | MA-24 | ruler | 1328 to 1398 CE | DEED | a peasant rebel founds a dynasty | - |
| PF-174 | Yongle Emperor | MA-24 | ruler | 1360 to 1424 CE | DEED | a new northern capital and a great encyclopaedia | - |
| PF-175 | Zheng He | MA-24 | admiral | 1371 to c. 1433 CE | DEED | great treasure fleets sail to the Indian Ocean | - |
| PF-176 | Wang Yangming | MA-24 | philosopher and official | 1472 to 1529 CE | DEED | a philosophy of the unity of knowledge and action | - |
| PF-177 | Li Shizhen | MA-24 | physician and naturalist | 1518 to 1593 CE | DEED | tech:materia_medica: a great compendium of materia medica | - |
| PF-178 | Song Yingxing | MA-24 | scholar | 1587 to c. 1666 CE | DEED | an illustrated encyclopaedia of technology | - |
| PF-179 | Matteo Ricci | MA-05 | missionary scholar | 1552 to 1610 CE | DEED | a missionary scholar at a Chinese court | - |
| PF-180 | Kangxi Emperor | CA-48 | ruler | 1654 to 1722 CE | DEED | a long reign consolidating a Manchu-ruled empire | - |
| PF-181 | Qianlong Emperor | CA-48 | ruler | 1711 to 1799 CE | DEED | a Manchu-ruled empire at its greatest extent | - |
| PF-182 | Lin Zexu | MA-24 | official | 1785 to 1850 CE | DEED | an official destroys contraband to stop a drug trade | - |
| PF-183 | Zeng Guofan | MA-24 | statesman and general | 1811 to 1872 CE | DEED | a provincial army suppresses a great rebellion | - |
| PF-184 | Empress Dowager Cixi | CA-48 | regent | 1835 to 1908 CE | DEED | a regent dominates a late imperial court | - |
| PF-185 | Sun Yat-sen | MA-25 | revolutionary and statesman | 1866 to 1925 CE | DEED | an imperial dynasty falls and a republic is declared | - |
| PF-186 | Lu Xun | MA-24 | writer | 1881 to 1936 CE | DEED | modern vernacular fiction | - |
| PF-187 | Prince Shotoku | CA-50 | regent | 574 to 622 CE | DEED | a seventeen-article constitution and patronage of RA-06 | - |
| PF-188 | Kukai | MA-26 | monk and scholar | 774 to 835 CE | DEED | an esoteric school of RA-06 founded on a mountain | - |
| PF-189 | Murasaki Shikibu | MA-26 | writer | c. 973 to c. 1014 CE | DEED | a long court novel written | - |
| PF-190 | Sei Shonagon | MA-26 | writer | c. 966 to c. 1025 CE | DEED | a court pillow book written | - |
| PF-191 | Minamoto no Yoritomo | MA-26 | warlord | 1147 to 1199 CE | DEED | the first warrior government (shogunate) founded | - |
| PF-192 | Oda Nobunaga | MA-26 | warlord | 1534 to 1582 CE | DEED | a warlord begins unifying a warring realm | - |
| PF-193 | Toyotomi Hideyoshi | MA-26 | warlord | 1537 to 1598 CE | DEED | a commoner-born warlord completes unification | - |
| PF-194 | Tokugawa Ieyasu | MA-26 | ruler | 1543 to 1616 CE | DEED | a warring Japanese-culture realm unified under a shogunate | - |
| PF-195 | Matsuo Basho | MA-26 | poet | 1644 to 1694 CE | DEED | a master of short verse travels the country | - |
| PF-196 | Katsushika Hokusai | MA-26 | artist | 1760 to 1849 CE | DEED | woodblock prints of landscapes | - |
| PF-197 | Sakamoto Ryoma | MA-26 | reformer | 1836 to 1867 CE | DEED | brokers an alliance that ends a shogunate | - |
| PF-198 | Emperor Meiji | MA-26 | ruler | 1852 to 1912 CE | DEED | rapid modernisation under a restored monarchy | - |
| PF-199 | Fukuzawa Yukichi | MA-26 | educator | 1835 to 1901 CE | DEED | a private school spreads western learning | - |
| PF-200 | Kitasato Shibasaburo | MA-26 | physician | 1853 to 1931 CE | DEED | tech:immunology: antitoxin research | - |
| PF-201 | Noguchi Hideyo | MA-26 | bacteriologist | 1876 to 1928 CE | DEED | research on infectious disease abroad | - |
| PF-202 | Gwanggaeto the Great | MA-27 | ruler | 374 to 413 CE | DEED | a northern Korean kingdom expands widely | - |
| PF-203 | Sejong the Great | MA-27 | ruler | 1397 to 1450 CE | DEED | a new alphabet created by royal programme | - |
| PF-204 | Jang Yeong-sil | MA-27 | engineer | fl. 1420s to 1440s CE | DEED | a rain gauge and water clocks for a royal court | - |
| PF-205 | Yi Sun-sin | MA-27 | admiral | 1545 to 1598 CE | DEED | armoured warships defeat an invading fleet | - |
| PF-206 | Jayavarman VII | CA-51 | ruler | c. 1122 to 1218 CE | DEED | a Khmer-culture ruler builds hospitals and a new capital | - |
| PF-207 | Suryavarman II | CA-51 | ruler | r. 1113 to c. 1150 CE | DEED | a Khmer-culture temple-mountain completed | - |
| PF-208 | Ramkhamhaeng | MA-29 | ruler | c. 1237 to 1298 CE | DEED | a Tai-culture script and kingdom | - |
| PF-209 | Tran Hung Dao | MA-28 | general | 1228 to 1300 CE | DEED | repels steppe-empire invasions | - |
| PF-210 | Le Loi | MA-28 | ruler | 1384 to 1433 CE | DEED | a war of independence founds a dynasty | - |
| PF-211 | Gajah Mada | CA-56 | chancellor | d. c. 1364 CE | DEED | an oath to unite the archipelago | - |
| PF-212 | Hayam Wuruk | CA-56 | ruler | 1334 to 1389 CE | DEED | a Javanese empire at its height | - |
| PF-213 | Abd al-Malik | MA-13 | caliph | 646 to 705 CE | DEED | a single currency and Arabic administration | - |
| PF-214 | Harun al-Rashid | MA-13 | ruler | c. 763 to 809 CE | DEED | a caliphal court sponsors a house of learning | - |
| PF-215 | al-Ma'mun | MA-13 | caliph | 786 to 833 CE | DEED | a translation movement under state patronage | - |
| PF-216 | al-Khwarizmi | MA-12 | scholar | c. 780 to 850 CE | DEED | tech:rhetorical_algebra | - |
| PF-217 | al-Kindi | MA-13 | philosopher and scientist | c. 801 to c. 873 CE | DEED | cryptanalysis by frequency analysis | - |
| PF-218 | al-Razi | MA-12 | physician | c. 865 to 925 CE | DEED | clinical distinction of diseases recorded | - |
| PF-219 | al-Farabi | MA-12 | philosopher | c. 870 to 950 CE | DEED | a synthesis of philosophy and political thought | - |
| PF-220 | Ibn al-Haytham | MA-13 | scientist | c. 965 to c. 1040 CE | DEED | tech:geometrical_optics | - |
| PF-221 | al-Biruni | MA-12 | scholar | 973 to c. 1050 CE | DEED | a study of South Asia and the size of the Earth | - |
| PF-222 | Ibn Sina | MA-12 | physician and scholar | 980 to 1037 CE | DEED | a medical canon written | - |
| PF-223 | Ferdowsi | MA-12 | poet | 940 to 1020 CE | DEED | a national epic in Persian | - |
| PF-224 | Omar Khayyam | MA-12 | mathematician and poet | 1048 to 1131 CE | DEED | a calendar reform and cubic equations | - |
| PF-225 | al-Ghazali | MA-12 | theologian | c. 1058 to 1111 CE | DEED | a revival of religious sciences | - |
| PF-226 | Ibn Rushd | HA-06 | philosopher and jurist | 1126 to 1198 CE | DEED | commentaries on Aristotle | - |
| PF-227 | Maimonides | HA-06 | philosopher and physician | 1138 to 1204 CE | DEED | a guide for the perplexed and a legal code | - |
| PF-228 | Saladin | MA-43 | ruler | 1137 to 1193 CE | DEED | recovers a holy city from crusader states | - |
| PF-229 | al-Jazari | MA-13 | engineer | 1136 to 1206 CE | DEED | tech:crank_connecting_rod: a book of ingenious devices | - |
| PF-230 | Rumi | MA-12 | poet and mystic | 1207 to 1273 CE | DEED | a mystical order and great poetry | - |
| PF-231 | Saadi | MA-12 | poet | c. 1210 to 1291 CE | DEED | moral prose and verse | - |
| PF-232 | Hafez | MA-12 | poet | c. 1315 to 1390 CE | DEED | lyric poetry | - |
| PF-233 | Ibn Battuta | CA-64 | traveller | 1304 to 1368 or 1369 CE | DEED | a journey across most of the known world recorded | - |
| PF-234 | Ibn Khaldun | CA-64 | historian | 1332 to 1406 CE | DEED | a universal history with a theory of societies written | - |
| PF-235 | Timur | CA-46 | conqueror | 1336 to 1405 CE | DEED | a steppe conqueror builds an empire from Samarkand | - |
| PF-236 | Ulugh Beg | CA-46 | ruler and astronomer | 1394 to 1449 CE | DEED | a great observatory and star catalogue | - |
| PF-237 | Mehmed II | MA-11 | ruler | 1432 to 1481 CE | DEED | conquers a great walled capital with heavy cannon | - |
| PF-238 | Selim I | MA-11 | ruler | 1470 to 1520 CE | DEED | conquers Egypt and the holy cities | - |
| PF-239 | Suleiman the Magnificent | MA-11 | ruler | 1494 to 1566 CE | DEED | law codification and an empire at its height | - |
| PF-240 | Mimar Sinan | MA-11 | architect | c. 1488 to 1588 CE | DEED | great domed mosques of an empire | - |
| PF-241 | Piri Reis | MA-11 | admiral and cartographer | c. 1465 to 1553 CE | DEED | tech:portolan_charts: a world map from many sources | - |
| PF-242 | Ismail I | MA-12 | ruler | 1487 to 1524 CE | DEED | founds a dynasty and imposes a state faith | - |
| PF-243 | Shah Abbas I | MA-12 | ruler | 1571 to 1629 CE | DEED | a new capital and army reform | - |
| PF-244 | Nader Shah | MA-12 | ruler | 1688 to 1747 CE | DEED | a conqueror sacks a South Asian capital | - |
| PF-245 | Muhammad Ali of Egypt | MA-13 | ruler | 1769 to 1849 CE | DEED | a governor modernises Egypt and founds a dynasty | - |
| PF-246 | Mustafa Kemal Ataturk | MA-11 | statesman | 1881 to 1938 CE | DEED | a secular republic founded from an empire | - |
| PF-247 | Muhammad | RA-10 | prophet | c. 570 to 632 CE | BIRTH | born c. 570 CE in Mecca while the Hejaz is held by a CA-65 population with RA-08 and RA-09 present in Arabia | - |
| PF-248 | the Bab | RA-32 | religious founder | 1819 to 1850 CE | BIRTH | born 1819 CE in Shiraz while the region is held by an MA-12 population with RA-10 present | - |
| PF-249 | Baha'u'llah | RA-32 | religious founder | 1817 to 1892 CE | BIRTH | born 1817 CE in Tehran while the region is held by an MA-12 population with RA-10 present | - |
| PF-250 | Jesus of Nazareth | RA-09 | religious founder | c. 6 to 4 BCE to c. 30 to 33 CE | BIRTH | born within the window 6 to 4 BCE in Judea (Bethlehem, near Jerusalem) while Judea is held by a CA-26-lineage population with RA-08 present | - |
| PF-251 | Sundiata Keita | CA-61 | ruler | c. 1217 to 1255 CE | DEED | a Mande-culture empire founded | - |
| PF-252 | Mansa Musa | CA-61 | ruler | r. c. 1312 to 1337 CE | DEED | a great pilgrimage of conspicuous wealth | - |
| PF-253 | Sonni Ali | CA-61 | ruler | r. 1464 to 1492 CE | DEED | a Sahel empire built along the Niger | - |
| PF-254 | Askia Muhammad | CA-61 | ruler | c. 1443 to 1538 CE | DEED | a Sahel empire with centres of learning | - |
| PF-255 | Ahmad Baba | CA-61 | scholar | 1556 to 1627 CE | DEED | a scholar of a great Sahel library city | - |
| PF-256 | Lalibela | MA-14 | ruler | r. c. 1181 to 1221 CE | DEED | rock-hewn churches carved | - |
| PF-257 | Zara Yaqob | MA-14 | ruler | 1399 to 1468 CE | DEED | church reform in a highland empire | - |
| PF-258 | Tewodros II | MA-14 | ruler | 1818 to 1868 CE | DEED | reunifies a fragmented highland empire | - |
| PF-259 | Menelik II | MA-14 | ruler | 1844 to 1913 CE | DEED | defeats a colonial invasion and keeps independence | - |
| PF-260 | Afonso I of Kongo | CA-60 | ruler | c. 1456 to 1542 CE | DEED | a Central African king adopts RA-09 and corresponds with Europe | - |
| PF-261 | Nzinga of Ndongo and Matamba | CA-60 | ruler | c. 1583 to 1663 CE | DEED | a queen resists an overseas colonial power | - |
| PF-262 | Osei Tutu | MA-44 | ruler | c. 1660 to 1717 CE | DEED | a forest confederacy united under a sacred stool | - |
| PF-263 | Yaa Asantewaa | MA-44 | queen mother | c. 1840 to 1921 CE | DEED | leads resistance to a colonial power | - |
| PF-264 | Ewuare the Great | MA-46 | ruler | r. c. 1440 to 1473 CE | DEED | a forest kingdom rebuilds its capital with walls | - |
| PF-265 | Usman dan Fodio | MA-45 | reformer and ruler | 1754 to 1817 CE | DEED | a reform movement founds a caliphate | - |
| PF-266 | Samori Ture | CA-61 | ruler | c. 1828 to 1900 CE | DEED | a West African empire resists colonial conquest | - |
| PF-267 | Shaka | MA-17 | ruler | c. 1787 to 1828 CE | DEED | military reform creates a southern African kingdom | - |
| PF-268 | Moshoeshoe I | CA-60 | ruler | c. 1786 to 1870 CE | DEED | a mountain kingdom built by diplomacy | - |
| PF-269 | Cetshwayo | MA-17 | ruler | c. 1826 to 1884 CE | DEED | defeats a colonial army in open battle | - |
| PF-270 | Mutesa I of Buganda | CA-60 | ruler | c. 1837 to 1884 CE | DEED | a lake kingdom opens to foreign envoys | - |
| PF-271 | Ranavalona I | HA-15 | ruler | c. 1778 to 1861 CE | DEED | an island queen resists foreign influence | - |
| PF-272 | Radama I | HA-15 | ruler | c. 1793 to 1828 CE | DEED | an island kingdom adopts a written script | - |
| PF-273 | Samuel Ajayi Crowther | CA-62 | bishop and linguist | c. 1809 to 1891 CE | DEED | a Yoruba-culture bishop translates scripture | - |
| PF-274 | Jaja of Opobo | MA-16 | merchant king | 1821 to 1891 CE | DEED | a merchant founds a trading kingdom | - |
| PF-275 | Haile Selassie | MA-14 | ruler | 1892 to 1975 CE | DEED | a highland emperor appeals to an international body | Y |
| PF-276 | Nelson Mandela | MA-47 | statesman | 1918 to 2013 CE | DEED | apartheid-type order ends by negotiation | Y |
| PF-277 | Clovis I | CA-36 | ruler | c. 466 to 511 CE | DEED | a Frankish king unites the tribes and adopts RA-09 | - |
| PF-278 | Theodoric the Great | CA-36 | ruler | 454 to 526 CE | DEED | a Gothic king rules Italy | - |
| PF-279 | Justinian I | HA-05 | ruler | 482 to 565 CE | DEED | a codification of Roman law and a great domed church | - |
| PF-280 | Theodora | HA-05 | empress | c. 497 to 548 CE | DEED | an empress holds her ground in a city revolt | - |
| PF-281 | Belisarius | HA-05 | general | c. 500 to 565 CE | DEED | reconquers lost western provinces | - |
| PF-282 | Benedict of Nursia | RA-09 | monk | c. 480 to c. 547 CE | DEED | a monastic rule founds an order (S46) | - |
| PF-283 | Gregory the Great | RA-09 | pope | c. 540 to 604 CE | DEED | a supreme see organises missions and estates | - |
| PF-284 | Charles Martel | CA-36 | mayor of the palace | c. 688 to 741 CE | DEED | halts an invasion from the south-west | - |
| PF-285 | Charlemagne | CA-36 | ruler | 742 to 814 CE | DEED | a Germanic-culture empire is crowned by a religious hierarchy | - |
| PF-286 | Alcuin of York | MA-01 | scholar | c. 735 to 804 CE | DEED | a palace school and script reform | - |
| PF-287 | Alfred the Great | MA-01 | ruler | 849 to 899 CE | DEED | fortified towns and vernacular learning against raiders | - |
| PF-288 | Otto I | MA-06 | ruler | 912 to 973 CE | DEED | crowned emperor and founds an elective composite empire (D25) | - |
| PF-289 | Hugh Capet | MA-02 | ruler | c. 940 to 996 CE | DEED | an elected king founds a long dynasty | - |
| PF-290 | Cnut the Great | MA-38 | ruler | c. 990 to 1035 CE | DEED | a North Sea empire of several crowns | - |
| PF-291 | Harald Hardrada | MA-38 | ruler | c. 1015 to 1066 CE | DEED | a Norse king dies invading across the sea | - |
| PF-292 | Leif Erikson | MA-38 | explorer | c. 970 to c. 1020 CE | DEED | Norse voyage reaches a continent across the ocean | - |
| PF-293 | William the Conqueror | HA-07 | ruler | c. 1028 to 1087 CE | DEED | conquest of a kingdom and a great survey of land | - |
| PF-294 | El Cid | MA-03 | warlord | c. 1043 to 1099 CE | DEED | a frontier warlord rules a Mediterranean city | - |
| PF-295 | Gregory VII | RA-09 | pope | c. 1015 to 1085 CE | DEED | asserts the hierarchy's right of investiture over an emperor (S44) | - |
| PF-296 | Urban II | RA-09 | pope | c. 1035 to 1099 CE | DEED | calls the first holy war to the east (D24) | - |
| PF-297 | Innocent III | RA-09 | pope | 1161 to 1216 CE | DEED | a supreme see at the height of its temporal power | - |
| PF-298 | Bernard of Clairvaux | RA-09 | abbot | 1090 to 1153 CE | DEED | a reformed monastic order spreads across a continent | - |
| PF-299 | Hildegard of Bingen | RA-09 | abbess and scholar | 1098 to 1179 CE | DEED | visionary writings, music and natural history | - |
| PF-300 | Francis of Assisi | RA-09 | friar | c. 1181 to 1226 CE | DEED | a mendicant order founded (S46) | - |
| PF-301 | Dominic | RA-09 | friar | 1170 to 1221 CE | DEED | an order of preachers founded (S46) | - |
| PF-302 | Hugues de Payens | RA-09 | knight | c. 1070 to 1136 CE | DEED | a military order founded (S46) | - |
| PF-303 | Thomas Becket | RA-09 | archbishop | c. 1119 to 1170 CE | DEED | an archbishop is killed in a clash with his king | - |
| PF-304 | Frederick Barbarossa | MA-06 | ruler | 1122 to 1190 CE | DEED | an emperor fights the city leagues and dies on holy war | - |
| PF-305 | Frederick II | MA-06 | ruler | 1194 to 1250 CE | DEED | an emperor regains a holy city by treaty | - |
| PF-306 | Henry II of England | HA-07 | ruler | 1133 to 1189 CE | DEED | common-law courts and an empire across the sea | - |
| PF-307 | Eleanor of Aquitaine | MA-02 | queen | c. 1122 to 1204 CE | DEED | a duchess married to two kings | - |
| PF-308 | Richard I | HA-07 | ruler | 1157 to 1199 CE | DEED | a king leads a holy war | - |
| PF-309 | Thomas Aquinas | MA-05 | theologian | 1225 to 1274 CE | DEED | a synthesis of theology and philosophy | - |
| PF-310 | Roger Bacon | MA-01 | scholar | c. 1219 to c. 1292 CE | DEED | an early advocate of experiment | - |
| PF-311 | Fibonacci | MA-05 | mathematician | c. 1170 to c. 1250 CE | DEED | tech:place_value: Hindu-Arabic numerals spread to merchants | - |
| PF-312 | Marco Polo | MA-05 | merchant and traveller | 1254 to 1324 CE | DEED | a merchant's account of a steppe empire's court | - |
| PF-313 | Dante Alighieri | MA-05 | poet | c. 1265 to 1321 CE | DEED | a vernacular epic | - |
| PF-314 | Giotto | MA-05 | painter | c. 1267 to 1337 CE | DEED | naturalistic painting begins | - |
| PF-315 | Petrarch | MA-05 | poet and scholar | 1304 to 1374 CE | DEED | a revival of classical learning | - |
| PF-316 | Boccaccio | MA-05 | writer | 1313 to 1375 CE | DEED | tales written in the plague years | - |
| PF-317 | Geoffrey Chaucer | MA-01 | poet | c. 1343 to 1400 CE | DEED | vernacular verse tales | - |
| PF-318 | John Wycliffe | MA-01 | theologian | c. 1328 to 1384 CE | DEED | scripture translated into the vernacular | - |
| PF-319 | Jan Hus | MA-40 | reformer | c. 1372 to 1415 CE | DEED | a reformer burned at a council; his followers revolt | - |
| PF-320 | Robert the Bruce | MA-39 | ruler | 1274 to 1329 CE | DEED | wins independence for a northern kingdom | - |
| PF-321 | William Wallace | MA-39 | rebel leader | c. 1270 to 1305 CE | DEED | leads a war of independence | - |
| PF-322 | Casimir III the Great | MA-08 | ruler | 1310 to 1370 CE | DEED | a kingdom codified and a university founded | - |
| PF-323 | Jadwiga | MA-08 | ruler | c. 1373 to 1399 CE | DEED | a queen's marriage unites two realms | - |
| PF-324 | Alexander Nevsky | MA-09 | prince | 1221 to 1263 CE | DEED | defends a northern republic against crusading orders | - |
| PF-325 | Yaroslav the Wise | MA-41 | ruler | c. 978 to 1054 CE | DEED | a law code and a great cathedral at Kyiv | - |
| PF-326 | Stefan Dusan | MA-42 | ruler | c. 1308 to 1355 CE | DEED | a Balkan empire and law code | - |
| PF-327 | Ivan III | MA-09 | ruler | 1440 to 1505 CE | DEED | throws off tribute and gathers the lands | - |
| PF-328 | Matthias Corvinus | HA-08 | ruler | 1443 to 1490 CE | DEED | a royal library and standing army | - |
| PF-329 | Brunelleschi | MA-05 | architect | 1377 to 1446 CE | DEED | the largest masonry dome completed | - |
| PF-330 | Cosimo de' Medici | MA-05 | banker and statesman | 1389 to 1464 CE | DEED | a banking family rules a republic | - |
| PF-331 | Lorenzo de' Medici | MA-05 | statesman and patron | 1449 to 1492 CE | DEED | patronage of artists and scholars | - |
| PF-332 | Joan of Arc | MA-02 | military leader | c. 1412 to 1431 CE | DEED | a peasant girl leads an army and is executed | - |
| PF-333 | Johannes Gutenberg | MA-06 | craftsman | c. 1400 to 1468 CE | DEED | tech:printing_press | - |
| PF-334 | Henry the Navigator | MA-04 | prince | 1394 to 1460 CE | DEED | sponsors voyages down an ocean coast | - |
| PF-335 | Bartolomeu Dias | MA-04 | navigator | c. 1450 to 1500 CE | DEED | rounds the southern cape of a continent | - |
| PF-336 | Vasco da Gama | MA-04 | navigator | c. 1460 to 1524 CE | DEED | opens a sea route to South Asia | - |
| PF-337 | Christopher Columbus | MA-05 | navigator | 1451 to 1506 CE | DEED | crosses the ocean to the west and returns | - |
| PF-338 | Isabella I of Castile | MA-03 | ruler | 1451 to 1504 CE | DEED | joint monarchs unite realms and sponsor ocean voyages | - |
| PF-339 | Ferdinand II of Aragon | MA-03 | ruler | 1452 to 1516 CE | DEED | joint monarchs unite realms | - |
| PF-340 | Amerigo Vespucci | MA-05 | navigator | 1454 to 1512 CE | DEED | recognises a new continent | - |
| PF-341 | John Cabot | MA-05 | navigator | c. 1450 to c. 1500 CE | DEED | reaches a northern coast across the ocean | - |
| PF-342 | Ferdinand Magellan | MA-04 | navigator | c. 1480 to 1521 CE | DEED | first circumnavigation expedition | - |
| PF-343 | Leonardo da Vinci | MA-05 | artist and engineer | 1452 to 1519 CE | DEED | a polymath patronised by courts | - |
| PF-344 | Michelangelo | MA-05 | artist | 1475 to 1564 CE | DEED | a great painted chapel ceiling and dome | - |
| PF-345 | Raphael | MA-05 | painter | 1483 to 1520 CE | DEED | frescoes for a supreme see | - |
| PF-346 | Niccolo Machiavelli | MA-05 | political writer | 1469 to 1527 CE | DEED | a treatise on power | - |
| PF-347 | Erasmus | MA-07 | scholar | c. 1466 to 1536 CE | DEED | a critical edition of scripture | - |
| PF-348 | Thomas More | MA-01 | statesman and writer | 1478 to 1535 CE | DEED | an imagined ideal commonwealth | - |
| PF-349 | Martin Luther | MA-06 | reformer | 1483 to 1546 CE | DEED | theses spark a reformation and a schism (S4) | - |
| PF-350 | John Calvin | MA-02 | reformer | 1509 to 1564 CE | DEED | a reformed city-church order | - |
| PF-351 | Huldrych Zwingli | MA-06 | reformer | 1484 to 1531 CE | DEED | a reformation in a confederated city | - |
| PF-352 | Ignatius of Loyola | MA-03 | priest | 1491 to 1556 CE | DEED | a teaching and missionary order founded (S46) | - |
| PF-353 | Teresa of Avila | MA-03 | nun and mystic | 1515 to 1582 CE | DEED | a reformed contemplative order | - |
| PF-354 | Charles V | MA-03 | ruler | 1500 to 1558 CE | DEED | one ruler holds an empire, many crowns and an elective title | - |
| PF-355 | Henry VIII | MA-01 | ruler | 1491 to 1547 CE | DEED | a king breaks with the supreme see | - |
| PF-356 | Elizabeth I | MA-01 | ruler | 1533 to 1603 CE | DEED | a religious settlement and maritime expansion under a queen regnant | - |
| PF-357 | Philip II of Spain | MA-03 | ruler | 1527 to 1598 CE | DEED | an empire on which the sun never sets | - |
| PF-358 | John III Sobieski | MA-08 | ruler | 1629 to 1696 CE | DEED | relieves a besieged imperial capital | - |
| PF-359 | Nicolaus Copernicus | MA-08 | astronomer | 1473 to 1543 CE | DEED | tech:heliocentric_model | - |
| PF-360 | Andreas Vesalius | MA-07 | anatomist | 1514 to 1564 CE | DEED | tech:anatomical_dissection: an illustrated anatomy | - |
| PF-361 | Ambroise Pare | MA-02 | surgeon | c. 1510 to 1590 CE | DEED | ligatures replace cautery in surgery | - |
| PF-362 | Paracelsus | MA-06 | physician | 1493 to 1541 CE | DEED | chemical remedies in medicine | - |
| PF-363 | Gerardus Mercator | MA-07 | cartographer | 1512 to 1594 CE | DEED | tech:map_projections | - |
| PF-364 | Tycho Brahe | MA-38 | astronomer | 1546 to 1601 CE | DEED | precise naked-eye observations at an island observatory | - |
| PF-365 | Johannes Kepler | MA-06 | astronomer | 1571 to 1630 CE | DEED | tech:celestial_mechanics: laws of planetary motion | - |
| PF-366 | Galileo Galilei | MA-05 | scientist | 1564 to 1642 CE | DEED | tech:telescopic_astronomy | - |
| PF-367 | Francis Bacon | MA-01 | philosopher | 1561 to 1626 CE | DEED | tech:scientific_method | - |
| PF-368 | William Harvey | MA-01 | physician | 1578 to 1657 CE | DEED | circulation of the blood demonstrated | - |
| PF-369 | John Napier | MA-39 | mathematician | 1550 to 1617 CE | DEED | tech:logarithms | - |
| PF-370 | Rene Descartes | MA-02 | philosopher | 1596 to 1650 CE | DEED | tech:analytic_geometry | - |
| PF-371 | Blaise Pascal | MA-02 | mathematician | 1623 to 1662 CE | DEED | tech:mechanical_calculator | - |
| PF-372 | Pierre de Fermat | MA-02 | mathematician | 1607 to 1665 CE | DEED | tech:probability_theory | - |
| PF-373 | Christiaan Huygens | MA-07 | scientist | 1629 to 1695 CE | DEED | tech:wave_optics: a pendulum clock and wave theory | - |
| PF-374 | Antonie van Leeuwenhoek | MA-07 | microscopist | 1632 to 1723 CE | DEED | tech:microscope: first observations of microbes | - |
| PF-375 | Robert Boyle | MA-39 | chemist | 1627 to 1691 CE | DEED | tech:gas_laws | - |
| PF-376 | Robert Hooke | MA-01 | scientist | 1635 to 1703 CE | DEED | micrographs and the law of elasticity | - |
| PF-377 | Isaac Newton | MA-01 | scholar | 1643 to 1727 CE | DEED | tech:classical_dynamics | - |
| PF-378 | Gottfried Wilhelm Leibniz | MA-06 | philosopher and mathematician | 1646 to 1716 CE | DEED | tech:calculus | - |
| PF-379 | Edmond Halley | MA-01 | astronomer | 1656 to 1742 CE | DEED | predicts a comet's return | - |
| PF-380 | Otto von Guericke | MA-06 | scientist | 1602 to 1686 CE | DEED | tech:vacuum_pump | - |
| PF-381 | Denis Papin | MA-02 | inventor | 1647 to c. 1713 CE | DEED | tech:pressure_digester | - |
| PF-382 | Thomas Newcomen | MA-01 | ironmonger and inventor | 1664 to 1729 CE | DEED | tech:atmospheric_steam_engine | - |
| PF-383 | Abraham Darby I | MA-01 | ironmaster | 1678 to 1717 CE | DEED | tech:coke_blast_furnace | - |
| PF-384 | William Shakespeare | MA-01 | playwright | 1564 to 1616 CE | DEED | plays for a public playhouse | - |
| PF-385 | Miguel de Cervantes | MA-03 | writer | 1547 to 1616 CE | DEED | a great comic novel | - |
| PF-386 | Moliere | MA-02 | playwright | 1622 to 1673 CE | DEED | court comedies | - |
| PF-387 | Rembrandt | MA-07 | painter | 1606 to 1669 CE | DEED | painting for a merchant republic | - |
| PF-388 | Johannes Vermeer | MA-07 | painter | 1632 to 1675 CE | DEED | interior scenes in light | - |
| PF-389 | Peter Paul Rubens | MA-07 | painter | 1577 to 1640 CE | DEED | painter-diplomat of courts | - |
| PF-390 | Diego Velazquez | MA-03 | painter | 1599 to 1660 CE | DEED | court painting | - |
| PF-391 | Michel de Montaigne | MA-02 | essayist | 1533 to 1592 CE | DEED | the essay as a form | - |
| PF-392 | Gustavus Adolphus | MA-38 | ruler | 1594 to 1632 CE | DEED | a northern kingdom intervenes in a religious war | - |
| PF-393 | Christina of Sweden | MA-38 | ruler | 1626 to 1689 CE | DEED | a queen abdicates and changes faith | - |
| PF-394 | Cardinal Richelieu | MA-02 | chief minister | 1585 to 1642 CE | DEED | a cardinal centralises royal power | - |
| PF-395 | Louis XIV | MA-02 | ruler | 1638 to 1715 CE | DEED | absolutist court at a great palace | - |
| PF-396 | Jean-Baptiste Colbert | MA-02 | minister | 1619 to 1683 CE | DEED | state manufactures and navy | - |
| PF-397 | Vauban | MA-02 | military engineer | 1633 to 1707 CE | DEED | a system of frontier fortresses | - |
| PF-398 | Baruch Spinoza | MA-07 | philosopher | 1632 to 1677 CE | DEED | an ethics in geometric order | - |
| PF-399 | Thomas Hobbes | MA-01 | philosopher | 1588 to 1679 CE | DEED | a theory of the sovereign state | - |
| PF-400 | John Locke | MA-01 | philosopher | 1632 to 1704 CE | DEED | a theory of government by consent | - |
| PF-401 | Peter the Great | MA-09 | ruler | 1672 to 1725 CE | DEED | a westernising reform and a new planned capital | - |
| PF-402 | Catherine the Great | MA-09 | ruler | 1729 to 1796 CE | DEED | an empress expands south and codifies law | - |
| PF-403 | Frederick the Great | MA-06 | ruler | 1712 to 1786 CE | DEED | a small kingdom becomes a great power | - |
| PF-404 | Maria Theresa | MA-06 | ruler | 1717 to 1780 CE | DEED | an heiress defends her inheritance and reforms the state | - |
| PF-405 | Joseph II | MA-06 | ruler | 1741 to 1790 CE | DEED | enlightened reforms and religious toleration | - |
| PF-406 | Moctezuma I | CA-70 | ruler | c. 1398 to 1469 CE | DEED | the Triple Alliance expands | - |
| PF-407 | Itzcoatl | CA-70 | ruler | d. 1440 CE | DEED | a lake city leads a triple alliance | - |
| PF-408 | Nezahualcoyotl | CA-70 | ruler and poet | 1402 to 1472 CE | DEED | a poet-king builds aqueducts and a dike | - |
| PF-409 | Moctezuma II | CA-70 | ruler | c. 1466 to 1520 CE | DEED | ruler of a Mexica-culture empire at first contact with overseas powers | - |
| PF-410 | Cuauhtemoc | CA-70 | ruler | c. 1495 to 1525 CE | DEED | last defender of a besieged lake capital | - |
| PF-411 | K'inich Janaab Pakal | CA-67 | ruler | 603 to 683 CE | DEED | a Maya-culture king's tomb pyramid | - |
| PF-412 | Pachacuti | CA-79 | ruler | r. 1438 to 1471 CE | DEED | an Andean empire built from a city-state | - |
| PF-413 | Topa Inca Yupanqui | CA-79 | ruler | r. 1471 to 1493 CE | DEED | an Andean empire reaches its greatest extent | - |
| PF-414 | Huayna Capac | CA-79 | ruler | d. c. 1527 CE | DEED | rules an Andean empire at its height | - |
| PF-415 | Atahualpa | CA-79 | ruler | c. 1502 to 1533 CE | DEED | wins a civil war and is captured by invaders | - |
| PF-416 | Tupac Amaru II | MA-32 | rebel leader | 1738 to 1781 CE | DEED | a great Andean uprising | - |
| PF-417 | Garcilaso de la Vega | HA-10 | historian | 1539 to 1616 CE | DEED | a mestizo history of the Andean empire | - |
| PF-418 | Sequoyah | MA-50 | scholar | c. 1770 to 1843 CE | DEED | a syllabary created for his people | - |
| PF-419 | Tecumseh | MA-49 | war leader | 1768 to 1813 CE | DEED | a confederacy of nations resists expansion | - |
| PF-420 | Kamehameha I | MA-36 | ruler | c. 1758 to 1819 CE | DEED | unifies an island chain | - |
| PF-421 | Liliuokalani | MA-36 | ruler | 1838 to 1917 CE | DEED | the last monarch of an island kingdom | - |
| PF-422 | Te Rauparaha | MA-35 | war leader | c. 1765 to 1849 CE | DEED | a migration and conquest leader | - |
| PF-423 | Tupaia | CA-55 | navigator and priest | c. 1725 to 1770 CE | DEED | a navigator maps the islands for foreign voyagers | - |
| PF-424 | Voltaire | MA-02 | writer and philosopher | 1694 to 1778 CE | DEED | satire and campaigns for religious toleration | - |
| PF-425 | Montesquieu | MA-02 | political philosopher | 1689 to 1755 CE | DEED | the separation of powers | - |
| PF-426 | Jean-Jacques Rousseau | MA-02 | philosopher | 1712 to 1778 CE | DEED | a social contract of popular sovereignty | - |
| PF-427 | Denis Diderot | MA-02 | editor | 1713 to 1784 CE | DEED | a great encyclopaedia of arts and sciences | - |
| PF-428 | David Hume | MA-39 | philosopher | 1711 to 1776 CE | DEED | an empiricist philosophy and history | - |
| PF-429 | Adam Smith | MA-39 | economist | 1723 to 1790 CE | DEED | tech:political_economy | - |
| PF-430 | Immanuel Kant | MA-06 | philosopher | 1724 to 1804 CE | DEED | a critique of reason | - |
| PF-431 | Carl Linnaeus | MA-38 | naturalist | 1707 to 1778 CE | DEED | tech:binomial_nomenclature | - |
| PF-432 | Leonhard Euler | MA-06 | mathematician | 1707 to 1783 CE | DEED | prolific mathematics across all fields | - |
| PF-433 | Daniel Bernoulli | MA-06 | mathematician | 1700 to 1782 CE | DEED | tech:fluid_mechanics | - |
| PF-434 | Joseph-Louis Lagrange | MA-05 | mathematician | 1736 to 1813 CE | DEED | tech:analytical_mechanics | - |
| PF-435 | Pierre-Simon Laplace | MA-02 | mathematician | 1749 to 1827 CE | DEED | tech:perturbation_theory: celestial mechanics completed | - |
| PF-436 | Carl Friedrich Gauss | MA-06 | mathematician | 1777 to 1855 CE | DEED | tech:differential_geometry | - |
| PF-437 | Antoine Lavoisier | MA-02 | chemist | 1743 to 1794 CE | DEED | tech:quantitative_chemistry | - |
| PF-438 | Joseph Black | MA-39 | chemist | 1728 to 1799 CE | DEED | tech:latent_heat | - |
| PF-439 | James Watt | MA-39 | engineer | 1736 to 1819 CE | DEED | tech:steam_engine_rotary | - |
| PF-440 | Richard Arkwright | MA-01 | industrialist | 1732 to 1792 CE | DEED | tech:spinning_machine: a water-powered spinning mill | - |
| PF-441 | John Harrison | MA-01 | clockmaker | 1693 to 1776 CE | DEED | tech:marine_chronometer | - |
| PF-442 | James Cook | MA-01 | navigator | 1728 to 1779 CE | DEED | charts the southern ocean and its islands | - |
| PF-443 | Benjamin Franklin | MA-37 | scientist and statesman | 1706 to 1790 CE | DEED | tech:lightning_rod | - |
| PF-444 | George Washington | MA-37 | general and statesman | 1732 to 1799 CE | DEED | leads a war of independence and steps down from power | - |
| PF-445 | Thomas Jefferson | MA-37 | statesman | 1743 to 1826 CE | DEED | drafts a declaration of independence | - |
| PF-446 | James Madison | MA-37 | statesman | 1751 to 1836 CE | DEED | designs a federal constitution | - |
| PF-447 | Alexander Hamilton | MA-37 | statesman | c. 1755 to 1804 CE | DEED | founds a national bank and public credit | - |
| PF-448 | Toussaint Louverture | HA-12 | revolutionary leader | 1743 to 1803 CE | DEED | a revolt of the enslaved founds a free state | - |
| PF-449 | Napoleon Bonaparte | MA-02 | ruler | 1769 to 1821 CE | DEED | a revolutionary general crowns himself emperor and codifies law | - |
| PF-450 | Horatio Nelson | MA-01 | admiral | 1758 to 1805 CE | DEED | a decisive naval victory against a coalition fleet | - |
| PF-451 | Duke of Wellington | MA-39 | general and statesman | 1769 to 1852 CE | DEED | defeats an emperor's last campaign | - |
| PF-452 | Simon Bolivar | MA-03 | liberator | 1783 to 1830 CE | DEED | liberates several colonies and founds republics | - |
| PF-453 | Jose de San Martin | MA-03 | liberator | 1778 to 1850 CE | DEED | crosses a great mountain range to liberate colonies | - |
| PF-454 | Miguel Hidalgo | HA-10 | priest and rebel | 1753 to 1811 CE | DEED | a priest's call starts a war of independence | - |
| PF-455 | Benito Juarez | HA-10 | statesman | 1806 to 1872 CE | DEED | an indigenous-born president defeats a foreign-installed emperor | - |
| PF-456 | Pedro II of Brazil | HA-11 | ruler | 1825 to 1891 CE | DEED | a long constitutional reign ends slavery | - |
| PF-457 | Johann Wolfgang von Goethe | MA-06 | writer | 1749 to 1832 CE | DEED | a national literature's great drama | - |
| PF-458 | Friedrich Schiller | MA-06 | writer | 1759 to 1805 CE | DEED | dramas of liberty | - |
| PF-459 | Johann Sebastian Bach | MA-06 | composer | 1685 to 1750 CE | DEED | church and court music | - |
| PF-460 | George Frideric Handel | MA-06 | composer | 1685 to 1759 CE | DEED | oratorios for a public | - |
| PF-461 | Antonio Vivaldi | MA-05 | composer | 1678 to 1741 CE | DEED | concertos of the seasons | - |
| PF-462 | Joseph Haydn | MA-06 | composer | 1732 to 1809 CE | DEED | the symphony and string quartet | - |
| PF-463 | Wolfgang Amadeus Mozart | MA-06 | composer | 1756 to 1791 CE | DEED | operas and symphonies | - |
| PF-464 | Ludwig van Beethoven | MA-06 | composer | 1770 to 1827 CE | DEED | symphonies written while deaf | - |
| PF-465 | Edward Jenner | MA-01 | physician | 1749 to 1823 CE | DEED | tech:vaccination_capability: vaccination against smallpox | - |
| PF-466 | Humphry Davy | MA-01 | chemist | 1778 to 1829 CE | DEED | tech:electrochemistry | - |
| PF-467 | John Dalton | MA-01 | chemist | 1766 to 1844 CE | DEED | tech:atomic_theory | - |
| PF-468 | Alessandro Volta | MA-05 | physicist | 1745 to 1827 CE | DEED | tech:electric_battery | - |
| PF-469 | Hans Christian Orsted | MA-38 | physicist | 1777 to 1851 CE | DEED | tech:electromagnetism_discovery | - |
| PF-470 | Andre-Marie Ampere | MA-02 | physicist | 1775 to 1836 CE | DEED | the mathematics of electrodynamics | - |
| PF-471 | Georg Ohm | MA-06 | physicist | 1789 to 1854 CE | DEED | tech:circuit_laws | - |
| PF-472 | Michael Faraday | MA-01 | scientist | 1791 to 1867 CE | DEED | tech:electromagnetic_induction | - |
| PF-473 | Joseph Fourier | MA-02 | mathematician | 1768 to 1830 CE | DEED | tech:fourier_analysis | - |
| PF-474 | Sadi Carnot | MA-02 | engineer and physicist | 1796 to 1832 CE | DEED | tech:thermodynamics_cycles | - |
| PF-475 | James Prescott Joule | MA-01 | physicist | 1818 to 1889 CE | DEED | the mechanical equivalent of heat | - |
| PF-476 | Lord Kelvin | MA-39 | physicist | 1824 to 1907 CE | DEED | an absolute temperature scale and transatlantic cable | - |
| PF-477 | Rudolf Clausius | MA-06 | physicist | 1822 to 1888 CE | DEED | entropy defined | - |
| PF-478 | James Clerk Maxwell | MA-39 | physicist | 1831 to 1879 CE | DEED | tech:field_theory | - |
| PF-479 | Ludwig Boltzmann | MA-06 | physicist | 1844 to 1906 CE | DEED | tech:statistical_thermo | - |
| PF-480 | Hermann von Helmholtz | MA-06 | physicist and physiologist | 1821 to 1894 CE | DEED | conservation of energy | - |
| PF-481 | Gustav Kirchhoff | MA-06 | physicist | 1824 to 1887 CE | DEED | tech:spectroscopy | - |
| PF-482 | Robert Bunsen | MA-06 | chemist | 1811 to 1899 CE | DEED | a laboratory burner and spectral analysis | - |
| PF-483 | Heinrich Hertz | MA-06 | physicist | 1857 to 1894 CE | DEED | tech:em_waves | - |
| PF-484 | Dmitri Mendeleev | MA-09 | chemist | 1834 to 1907 CE | DEED | tech:periodic_system | - |
| PF-485 | Nikolai Lobachevsky | MA-09 | mathematician | 1792 to 1856 CE | DEED | a non-Euclidean geometry | - |
| PF-486 | Evariste Galois | MA-02 | mathematician | 1811 to 1832 CE | DEED | tech:group_theory | - |
| PF-487 | Augustin-Louis Cauchy | MA-02 | mathematician | 1789 to 1857 CE | DEED | rigorous analysis | - |
| PF-488 | Bernhard Riemann | MA-06 | mathematician | 1826 to 1866 CE | DEED | a geometry of curved spaces | - |
| PF-489 | George Boole | MA-01 | mathematician | 1815 to 1864 CE | DEED | tech:boolean_logic | - |
| PF-490 | Georg Cantor | MA-06 | mathematician | 1845 to 1918 CE | DEED | tech:set_theory | - |
| PF-491 | Charles Babbage | MA-01 | mathematician and engineer | 1791 to 1871 CE | DEED | tech:difference_engine | - |
| PF-492 | Ada Lovelace | MA-01 | mathematician | 1815 to 1852 CE | DEED | tech:programmable_mechanical: a programmable mechanical computer described | - |
| PF-493 | George Stephenson | MA-01 | engineer | 1781 to 1848 CE | DEED | tech:steam_locomotive | - |
| PF-494 | Isambard Kingdom Brunel | MA-01 | engineer | 1806 to 1859 CE | DEED | great railways, bridges and steamships | - |
| PF-495 | Charles Darwin | MA-01 | naturalist | 1809 to 1882 CE | DEED | tech:evolution_theory | - |
| PF-496 | Alfred Russel Wallace | MA-01 | naturalist | 1823 to 1913 CE | DEED | tech:biogeography | - |
| PF-497 | Gregor Mendel | MA-06 | scientist and abbot | 1822 to 1884 CE | DEED | tech:heredity_laws | - |
| PF-498 | Louis Pasteur | MA-02 | scientist | 1822 to 1895 CE | DEED | tech:germ_theory | - |
| PF-499 | Robert Koch | MA-06 | physician | 1843 to 1910 CE | DEED | tech:microbiology_culture | - |
| PF-500 | Joseph Lister | MA-01 | surgeon | 1827 to 1912 CE | DEED | tech:antisepsis | - |
| PF-501 | Ignaz Semmelweis | HA-08 | physician | 1818 to 1865 CE | DEED | tech:hand_hygiene | - |
| PF-502 | Florence Nightingale | MA-01 | nurse and statistician | 1820 to 1910 CE | DEED | tech:nursing_profession | - |
| PF-503 | John Snow | MA-01 | physician | 1813 to 1858 CE | DEED | tech:public_health_records: a disease map traces an outbreak | - |
| PF-504 | Rudolf Virchow | MA-06 | pathologist | 1821 to 1902 CE | DEED | cellular pathology and public health | - |
| PF-505 | Justus von Liebig | MA-06 | chemist | 1803 to 1873 CE | DEED | tech:soil_chemistry | - |
| PF-506 | Henry Bessemer | MA-01 | engineer | 1813 to 1898 CE | DEED | tech:steelmaking_converter | - |
| PF-507 | Werner von Siemens | MA-06 | industrialist | 1816 to 1892 CE | DEED | tech:dynamo | Y |
| PF-508 | Alfred Krupp | MA-06 | industrialist | 1812 to 1887 CE | DEED | a great steel and engineering works | Y |
| PF-509 | Alfred Nobel | MA-38 | chemist and industrialist | 1833 to 1896 CE | DEED | commercial blasting agents and world prizes (strategic level) | Y |
| PF-510 | Samuel Morse | MA-37 | inventor | 1791 to 1872 CE | DEED | tech:electric_telegraph | - |
| PF-511 | Robert Fulton | MA-37 | engineer | 1765 to 1815 CE | DEED | tech:steamship: commercial steamboat service | - |
| PF-512 | Eli Whitney | MA-37 | inventor | 1765 to 1825 CE | DEED | tech:interchangeable_parts | - |
| PF-513 | Cyrus McCormick | MA-37 | inventor | 1809 to 1884 CE | DEED | tech:mechanical_reaper | - |
| PF-514 | Charles Goodyear | MA-37 | inventor | 1800 to 1860 CE | DEED | tech:natural_rubber_processing | Y |
| PF-515 | Elisha Otis | MA-37 | inventor | 1811 to 1861 CE | DEED | tech:elevators | Y |
| PF-516 | Alexander Graham Bell | MA-39 | inventor | 1847 to 1922 CE | DEED | tech:telephone | Y |
| PF-517 | Thomas Edison | MA-37 | inventor | 1847 to 1931 CE | DEED | tech:incandescent_lamp | Y |
| PF-518 | Nikola Tesla | MA-42 | inventor | 1856 to 1943 CE | DEED | tech:electric_motor_induction | Y |
| PF-519 | George Westinghouse | MA-37 | industrialist | 1846 to 1914 CE | DEED | tech:ac_grid | Y |
| PF-520 | Nikolaus Otto | MA-06 | engineer | 1832 to 1891 CE | DEED | tech:internal_combustion_engine | - |
| PF-521 | Karl Benz | MA-06 | engineer | 1844 to 1929 CE | DEED | tech:motor_vehicle | Y |
| PF-522 | Gottlieb Daimler | MA-06 | engineer | 1834 to 1900 CE | DEED | a high-speed petrol engine | Y |
| PF-523 | Rudolf Diesel | MA-06 | engineer | 1858 to 1913 CE | DEED | tech:diesel_engine | - |
| PF-524 | Charles Parsons | MA-39 | engineer | 1854 to 1931 CE | DEED | tech:steam_turbine | - |
| PF-525 | John Boyd Dunlop | MA-39 | inventor | 1840 to 1921 CE | DEED | tech:pneumatic_tyres | Y |
| PF-526 | Wilbur Wright | MA-37 | aviation pioneer | 1867 to 1912 CE | DEED | tech:powered_flight | - |
| PF-527 | Orville Wright | MA-37 | aviation pioneer | 1871 to 1948 CE | DEED | tech:powered_flight (with his brother) | - |
| PF-528 | Guglielmo Marconi | MA-05 | inventor | 1874 to 1937 CE | DEED | tech:radio_communication | - |
| PF-529 | George Eastman | MA-37 | industrialist | 1854 to 1932 CE | DEED | tech:photography: roll film for everyone | Y |
| PF-530 | Herman Hollerith | MA-37 | inventor | 1860 to 1929 CE | DEED | tech:tabulating_machine | - |
| PF-531 | Andrew Carnegie | MA-39 | industrialist | 1835 to 1919 CE | DEED | a steel empire and great philanthropy | - |
| PF-532 | John D. Rockefeller | MA-37 | industrialist | 1839 to 1937 CE | DEED | an oil refining trust | - |
| PF-533 | J. P. Morgan | MA-37 | financier | 1837 to 1913 CE | DEED | a banker rescues a national financial system | Y |
| PF-534 | Cornelius Vanderbilt | MA-37 | industrialist | 1794 to 1877 CE | DEED | shipping and railway empire | - |
| PF-535 | Henry Ford | MA-37 | industrialist | 1863 to 1947 CE | DEED | tech:mass_production | Y |
| PF-536 | Wilhelm Rontgen | MA-06 | physicist | 1845 to 1923 CE | DEED | tech:medical_xray | - |
| PF-537 | Henri Becquerel | MA-02 | physicist | 1852 to 1908 CE | DEED | tech:radioactivity | - |
| PF-538 | Marie Curie | MA-08 | physicist and chemist | 1867 to 1934 CE | DEED | tech:radioactivity research with two world prizes | - |
| PF-539 | Pierre Curie | MA-02 | physicist | 1859 to 1906 CE | DEED | piezoelectricity and radioactivity | - |
| PF-540 | J. J. Thomson | MA-01 | physicist | 1856 to 1940 CE | DEED | tech:cathode_rays: the electron | - |
| PF-541 | Ernest Rutherford | MA-01 | physicist | 1871 to 1937 CE | DEED | tech:atomic_structure | - |
| PF-542 | Max Planck | MA-06 | physicist | 1858 to 1947 CE | DEED | tech:quantum_theory | - |
| PF-543 | Albert Einstein | MA-06 | physicist | 1879 to 1955 CE | DEED | tech:special_relativity | Y |
| PF-544 | Niels Bohr | MA-38 | physicist | 1885 to 1962 CE | DEED | tech:quantum_mechanics_formal: atomic model and school | Y |
| PF-545 | Erwin Schrodinger | MA-06 | physicist | 1887 to 1961 CE | DEED | wave mechanics | Y |
| PF-546 | Werner Heisenberg | MA-06 | physicist | 1901 to 1976 CE | DEED | matrix mechanics and uncertainty | Y |
| PF-547 | Emmy Noether | MA-06 | mathematician | 1882 to 1935 CE | DEED | tech:abstract_algebra | - |
| PF-548 | David Hilbert | MA-06 | mathematician | 1862 to 1943 CE | DEED | tech:proof_theory | - |
| PF-549 | Henri Poincare | MA-02 | mathematician | 1854 to 1912 CE | DEED | tech:dynamical_systems: chaos in celestial mechanics | - |
| PF-550 | Ivan Pavlov | MA-09 | physiologist | 1849 to 1936 CE | DEED | conditioned reflexes | - |
| PF-551 | Konstantin Tsiolkovsky | MA-09 | scientist | 1857 to 1935 CE | DEED | the rocket equation | - |
| PF-552 | Robert Goddard | MA-37 | engineer | 1882 to 1945 CE | DEED | tech:rocketry (civil, strategic level) | - |
| PF-553 | Alexander Fleming | MA-39 | bacteriologist | 1881 to 1955 CE | DEED | tech:antibiotics_production: discovery of a mould antibiotic | Y |
| PF-554 | Alan Turing | MA-01 | mathematician | 1912 to 1954 CE | DEED | tech:computability_theory | Y |
| PF-555 | John von Neumann | HA-08 | mathematician | 1903 to 1957 CE | DEED | tech:electronic_computer: stored-program architecture | Y |
| PF-556 | Claude Shannon | MA-37 | engineer | 1916 to 2001 CE | DEED | tech:information_theory | Y |
| PF-557 | Abraham Lincoln | MA-37 | statesman | 1809 to 1865 CE | DEED | a union preserved and slavery abolished | - |
| PF-558 | Otto von Bismarck | MA-06 | statesman | 1815 to 1898 CE | DEED | a nation unified by war and diplomacy, with social insurance | - |
| PF-559 | Giuseppe Garibaldi | MA-05 | general | 1807 to 1882 CE | DEED | volunteers unify a divided peninsula | - |
| PF-560 | Camillo Cavour | MA-05 | statesman | 1810 to 1861 CE | DEED | diplomacy unifies a divided peninsula | - |
| PF-561 | Queen Victoria | MA-01 | ruler | 1819 to 1901 CE | DEED | a queen reigns over a global empire | - |
| PF-562 | Winston Churchill | MA-01 | statesman | 1874 to 1965 CE | DEED | a wartime prime minister refuses to surrender | Y |
| PF-563 | Franklin D. Roosevelt | MA-37 | statesman | 1882 to 1945 CE | DEED | a new deal and wartime leadership | - |
| PF-564 | Victor Hugo | MA-02 | writer | 1802 to 1885 CE | DEED | great social novels | - |
| PF-565 | Leo Tolstoy | MA-09 | writer | 1828 to 1910 CE | DEED | great novels of war and peace | - |
| PF-566 | Fyodor Dostoevsky | MA-09 | writer | 1821 to 1881 CE | DEED | psychological novels | - |
| PF-567 | Alexander Pushkin | MA-09 | poet | 1799 to 1837 CE | DEED | founder of a modern literary language | - |
| PF-568 | Charles Dickens | MA-01 | writer | 1812 to 1870 CE | DEED | serial novels of industrial cities | - |
| PF-569 | Jane Austen | MA-01 | writer | 1775 to 1817 CE | DEED | novels of manners | - |
| PF-570 | Mirza Ghalib | MA-18 | poet | 1797 to 1869 CE | DEED | ghazals of a fading empire | - |

## 9. Great work archetypes (GW)

A great work (R32) takes its real name when its type, region and builder culture match an archetype (S42). Otherwise it gets a generated name. A partial match is noted as "akin to" the archetype. Real names are used at most once per world.

| ID | Real name | Type | Region | Builder archetype |
|---|---|---|---|---|
| GW-01 | Gobekli Tepe | megalithic ritual enclosure | upper Mesopotamia | CA-07 |
| GW-02 | Stonehenge | stone circle | southern Britain | UNATT |
| GW-03 | Great Pyramid of Giza | monumental pyramid tomb | lower Nile | CA-18 |
| GW-04 | Great Sphinx of Giza | colossal sculpture | lower Nile | CA-18 |
| GW-05 | Ziggurat of Ur | stepped temple platform | southern Mesopotamia | CA-16 |
| GW-06 | Great Bath of Mohenjo-daro | ritual bath | Indus | CA-19 |
| GW-07 | Ishtar Gate | ceremonial city gate | Babylonia | CA-29 |
| GW-08 | Hanging Gardens of Babylon | terraced royal garden | Babylonia | CA-29 |
| GW-09 | Persepolis | palace complex | Fars | CA-30 |
| GW-10 | Parthenon | temple | Attica | CA-32 |
| GW-11 | Temple of Artemis at Ephesus | temple | Ionia | CA-32 |
| GW-12 | Statue of Zeus at Olympia | colossal cult statue | Peloponnese | CA-32 |
| GW-13 | Mausoleum at Halicarnassus | monumental tomb | Caria | CA-32 |
| GW-14 | Colossus of Rhodes | colossal statue | Aegean islands | CA-32 |
| GW-15 | Lighthouse of Alexandria | lighthouse | Nile delta coast | HA-13 |
| GW-16 | Library of Alexandria | great library | Nile delta coast | HA-13 |
| GW-17 | Great Wall | frontier wall | northern China | CA-44 |
| GW-18 | Terracotta Army | funerary complex | Wei valley | CA-43 |
| GW-19 | Grand Canal | trunk canal | eastern China | CA-44 |
| GW-20 | Colosseum | amphitheatre | Latium | CA-34 |
| GW-21 | Pantheon | domed temple | Latium | CA-34 |
| GW-22 | Pont du Gard | aqueduct bridge | southern Gaul | CA-34 |
| GW-23 | Petra | rock-cut city | northern Arabia | CA-65 |
| GW-24 | Great Stupa at Sanchi | stupa | central India | CA-41 |
| GW-25 | Stelae of Aksum | monumental stelae | Ethiopian highlands | CA-58 |
| GW-26 | Pyramid of the Sun | stepped pyramid | Basin of Mexico | CA-68 |
| GW-27 | Tikal Temple I | temple pyramid | Maya lowlands | CA-67 |
| GW-28 | Hagia Sophia | domed great church | Bosporus | HA-05 |
| GW-29 | Borobudur | Buddhist monument | central Java | CA-56 |
| GW-30 | Angkor Wat | temple-mountain | Mekong basin | CA-51 |
| GW-31 | Great Zimbabwe | dry-stone enclosure | Zimbabwe plateau | CA-63 |
| GW-32 | El Castillo, Chichen Itza | temple pyramid | Yucatan | CA-67 |
| GW-33 | Brihadisvara Temple | great temple | Kaveri delta | MA-22 |
| GW-34 | Great Mosque of Cordoba | great mosque | Andalusia | HA-06 |
| GW-35 | Alhambra | palace fortress | Andalusia | HA-06 |
| GW-36 | Notre-Dame de Paris | cathedral | northern Gaul | MA-02 |
| GW-37 | Forbidden City | palace complex | northern China | MA-24 |
| GW-38 | Machu Picchu | mountain royal estate | central Andes | CA-79 |
| GW-39 | Templo Mayor | twin temple pyramid | Basin of Mexico | CA-70 |
| GW-40 | Moai of Rapa Nui | monumental statues | eastern Polynesia | CA-55 |
| GW-41 | Todai-ji Great Buddha Hall | great temple hall | Yamato basin | CA-50 |
| GW-42 | Potala Palace | palace monastery | Tibetan plateau | HA-18 |
| GW-43 | Taj Mahal | mausoleum | Gangetic plain | HA-09 |
| GW-44 | St Peter's Basilica | great church | Latium | MA-05 |
| GW-45 | St Basil's Cathedral | cathedral | East European plain | MA-09 |
| GW-46 | Great Mosque of Djenne | earthen great mosque | inner Niger delta | CA-61 |
| GW-47 | Suez Canal | ship canal | Isthmus of Suez | MA-02 |
| GW-48 | Eiffel Tower | iron tower | northern Gaul | MA-02 |
