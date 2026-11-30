# ATLASIV Creative 01: Language family seeds and naming conventions

Version 0.1.0, 30 Nov 2026. Status: owner-directed content, values proposed. Drives P40 to P42 and S41 (owner OS-CULTURE). Built in Pass 7a. Owner decisions recorded here:
- **Place names are generated** from in-game languages. An optional "Modern names" overlay shows real present-day names on the map. The overlay is presentation only (OS-UI), sourced from the GIS names acquired in G3-a. It never enters the simulation or the world hash.
- **English is the only shipped interface language.** Generated names are rendered in a Latin romanisation (section 4).

## 1. What a seed is

A seed is a compact, generative profile modelled on the typology of a real language family. The data comes from published comparative linguistics and typology: WALS, Glottolog, PHOIBLE, and standard family handbooks.

At the 10,000 BCE start, most real families did not yet exist in their reconstructed forms. Proto-Indo-European, for example, is usually placed millennia later. A seed is therefore an ancestral *lineage profile*. It is assigned to start populations in its plausible zone, and descendants then diverge through drift, contact and shift (P41).

A seed never forces its real descendants to appear. If history diverges, the same seed yields different languages.

Populations in zones no seed covers get an **unattested lineage**. This is a profile drawn from the nearest seed, with high drift and no real-world label. It reflects the many prehistoric languages that left no trace.

Each seed holds:
- **Typology:** consonant and vowel inventory sketch, syllable shape, tone, stress or harmony, morphology, alignment and word order.
- **Sound-change palette:** changes typical of the real family, applied with dates as drift (P41).
- **Name patterns:** how personal names and place names are formed (section 3 codes).
- **Attested name elements:** a few real, well-known name-forming words. They are used *only* for cultures matched to a real archetype of this family (Creative 02, section 4). All other cultures use generated vocabulary only.
- **Drift class:** S (slow), M (medium) or F (fast), meaning the relative rate of sound change. It is calibrated in Pass 7a.

The start zones below are descriptive. They are bound to natural zones once the coarse 10,000 BCE palaeogeography (CARTO-02) exists.

## 2. The 40 seeds

### LF-01 Afroasiatic
- Real-world basis: Semitic, Egyptian, Berber, Cushitic, Chadic and Omotic.
- Start zone: northeast Africa, the Horn and the southern Levant.
- Typology: consonantal roots (often three consonants) with vowel patterns carrying grammar; emphatic or pharyngeal consonants; small vowel systems (a i u, with length); grammatical gender; verb-initial or verb-medial order.
- Sound-change palette: loss of pharyngeals, spirantisation of stops after vowels, merger of emphatics, vowel colouring.
- Name patterns: PN-THEO (sentence names, for example "the god has given"), PN-PATR, PL-FEAT, PL-SACR.
- Attested elements: Semitic *bayt/beth* "house", *ʿayn* "spring", *tall/tell* "mound".
- Drift: M.

### LF-02 Atlantic-Congo (Niger-Congo)
- Real-world basis: Bantu, Volta-Niger, Kwa, Atlantic.
- Start zone: the West African forest and savanna margin.
- Typology: noun-class prefixes with agreement; lexical and grammatical tone; mostly consonant-vowel syllables; labial-velars *kp gb* in the west; vowel harmony by tongue root; subject-verb-object.
- Sound-change palette: class-prefix erosion, tone splits, nasal assimilation, vowel-harmony collapse.
- Name patterns: PN-CIRC (circumstance of birth), PN-ORDER, PN-THEO, PL-FOUND, class prefix + root for peoples and places.
- Attested elements: Bantu class prefixes *mu-/ba-* for persons and peoples, *bu-/u-* for lands.
- Drift: M.

### LF-03 Nilo-Saharan (contested grouping)
- Real-world basis: Nilotic, Central Sudanic, Saharan, Songhay.
- Start zone: the Middle Nile, Lake Chad basin and the Green Sahara margins.
- Typology: tone; vowel harmony by tongue root; implosives in some branches; rich number marking; varied word order.
- Sound-change palette: tone simplification, vowel-length shifts, consonant mutation.
- Name patterns: PN-CIRC, PN-ORDER, PN-ANIM (cattle and colour names in pastoral cultures), PL-FEAT.
- Drift: F. This is a contested grouping, so the seed is broad and drifts fast.

### LF-04 Khoe-Kwadi
- Real-world basis: Khoe languages of southern Africa.
- Start zone: southern and eastern African savanna.
- Typology: click consonants; root shape CVCV or CVN; tone; gender and number suffixes; subject-object-verb.
- Sound-change palette: click replacement by plain consonants under contact, tone mergers.
- Name patterns: PN-DESC, PN-CIRC, PL-FEAT.
- Drift: M.

### LF-05 Southern African click languages (Tuu and Kx'a, an areal seed)
- Real-world basis: Tuu and Kx'a languages. This is an areal seed for two unrelated families.
- Start zone: the Kalahari and southern Africa.
- Typology: some of the largest consonant inventories known, with many click series; restricted root shapes; tone.
- Sound-change palette: click-series reduction.
- Name patterns: PN-DESC, PL-FEAT, PL-EVENT.
- Drift: S.

### LF-06 Indo-European
- Real-world basis: Indo-Iranian, Hellenic, Italic, Celtic, Germanic, Balto-Slavic, Armenian, Albanian, Anatolian, Tocharian.
- Start zone: the Pontic-Caspian steppe and its southern margins (ancestral lineage).
- Typology: three stop series; vowel alternation e/o for grammar (ablaut); fusional case and verb inflection; consonant clusters allowed; early subject-object-verb.
- Sound-change palette: Grimm-type stop shifts, satemisation (velars becoming sibilants), loss of laryngeals, vowel mergers, final-syllable loss.
- Name patterns: PN-DITH (two-element compounds, as in Germanic and Slavic names), PN-PATR, PL-HYDR (river names persist longest), PL-FORT, PL-GEN.
- Attested elements: Germanic *-burg* "fort", *-heim/-ham* "home"; Slavic *-grad/-gorod* "town"; Celtic *dun-* "fort"; Iranian *-stan* "place of".
- Drift: M.

### LF-07 Uralic
- Real-world basis: Finnic, Sámi, Mordvinic, Permic, Ugric, Samoyedic.
- Start zone: the forest belt west of the Urals (ancestral lineage).
- Typology: vowel harmony; agglutinative suffixes with many cases; word-initial stress; few initial consonant clusters; subject-object-verb.
- Sound-change palette: consonant gradation, vowel-harmony loss, palatalisation.
- Name patterns: PN-DESC, PN-ANIM, PL-FEAT (lake and river elements), PL-GEN.
- Attested elements: Finnic *järvi* "lake", *joki* "river".
- Drift: S.

### LF-08 Turkic
- Real-world basis: Oghur and Common Turkic.
- Start zone: the eastern steppe and the Altai margins (ancestral lineage).
- Typology: front/back and rounding vowel harmony; strictly suffixing agglutination; subject-object-verb; few initial clusters.
- Sound-change palette: r/z and l/sh alternations (Oghur versus Common), vowel reduction, initial-consonant voicing.
- Name patterns: PN-ANIM, PN-DESC, PN-TITLE, PL-FEAT, PL-COLOR (colour plus feature, such as "black water").
- Attested elements: *tagh/dagh* "mountain", *köl* "lake", *su* "water", *kara* "black".
- Drift: S.

### LF-09 Mongolic
- Real-world basis: Mongolian, Buryat, Oirat, Daur.
- Start zone: the Mongolian plateau and the Amur margins (ancestral lineage).
- Typology: vowel harmony; agglutinative suffixing; subject-object-verb; long vowels from consonant loss.
- Sound-change palette: loss of the middle consonant with vowel lengthening, palatal shifts.
- Name patterns: PN-ANIM, PN-DESC, PN-PROT (protective names), PL-FEAT, PL-COLOR.
- Attested elements: *nuur* "lake", *gol* "river", *uul* "mountain".
- Drift: S.

### LF-10 Tungusic
- Real-world basis: Evenki, Nanai, Manchu.
- Start zone: Manchuria and the Amur basin.
- Typology: vowel harmony; agglutinative; subject-object-verb.
- Sound-change palette: vowel-harmony reduction, initial-consonant lenition.
- Name patterns: PN-ANIM, PN-CLAN, PL-FEAT.
- Drift: M.

### LF-11 Kartvelian
- Real-world basis: Georgian, Mingrelian, Laz, Svan.
- Start zone: the southern Caucasus.
- Typology: long consonant clusters; ejective stops; split-ergative alignment; agglutinating verb prefixes and suffixes.
- Sound-change palette: cluster simplification, vowel reduction.
- Name patterns: PN-DESC, PN-PATR (patronymic suffixes), PL-FEAT, PL-FORT.
- Drift: S.

### LF-12 Northwest Caucasian
- Real-world basis: Abkhaz, Adyghe, Kabardian, Ubykh.
- Start zone: the northwest Caucasus and Black Sea coast.
- Typology: very large consonant inventories and two or three vowels; heavily prefixing verbs; ergative.
- Sound-change palette: consonant-series mergers, vowel splitting.
- Name patterns: PN-DESC, PN-CLAN, PL-FEAT.
- Drift: M.

### LF-13 Northeast Caucasian
- Real-world basis: Chechen, Avar, Lezgian, Lak, Dargwa.
- Start zone: the eastern Caucasus.
- Typology: ejectives; gender classes; many spatial cases; ergative; subject-object-verb.
- Sound-change palette: lateral-consonant loss, vowel nasalisation.
- Name patterns: PN-DESC, PN-CLAN (lineage names), PL-FEAT.
- Drift: M.

### LF-14 Dravidian
- Real-world basis: Tamil, Malayalam, Kannada, Telugu, Brahui, Gondi.
- Start zone: the Indian peninsula and the western Indus margins (ancestral lineage).
- Typology: retroflex consonants; agglutinative suffixing; subject-object-verb; vowel length; no initial clusters in native words.
- Sound-change palette: palatalisation of velars, initial-consonant loss, retroflex shifts.
- Name patterns: PN-THEO, PN-PATR (father's name or initial), PN-TOPO (village of origin), PL-GEN, PL-SACR.
- Attested elements: *-ūr* "village, town", *-palli* "hamlet", *-pattinam* "port town", *malai* "hill".
- Drift: M.

### LF-15 Sino-Tibetan
- Real-world basis: Sinitic, Tibetic, Lolo-Burmese, Bodo-Garo, Kuki-Chin.
- Start zone: the upper and middle Yellow River (ancestral lineage).
- Typology: monosyllabic roots; tone that develops later from lost consonants; prefixes in early stages; subject-object-verb in Tibeto-Burman, subject-verb-object in Sinitic; classifiers.
- Sound-change palette: development of tone from final-consonant loss, voicing loss with register split, cluster reduction.
- Name patterns: PN-CLAN (surname first), PN-DESC, PN-VIRT (virtue names), PL-FEAT, PL-DIR (compass names).
- Attested elements (Mandarin romanisation, for matched modern archetypes only): *shan* "mountain", *he/jiang* "river", *zhou* "prefecture".
- Drift: M.

### LF-16 Hmong-Mien
- Real-world basis: Hmong and Mien languages.
- Start zone: the middle Yangtze and southern China uplands.
- Typology: large tone inventories; prenasalised stops; monosyllabic roots; subject-verb-object.
- Sound-change palette: tone splits, consonant mergers.
- Name patterns: PN-CLAN, PN-ORDER, PL-FEAT.
- Drift: M.

### LF-17 Kra-Dai
- Real-world basis: Tai, Kam-Sui, Hlai.
- Start zone: the south China coast and uplands.
- Typology: tone; monosyllabic roots; classifiers; subject-verb-object; head-first noun phrases.
- Sound-change palette: tone splits by initial voicing, initial-cluster loss.
- Name patterns: PN-DESC, PN-PROT, PL-GEN (generic word first, as in "town-X").
- Attested elements: Tai *mueang* "town, polity", *ban* "village", *nam* "water/river".
- Drift: M.

### LF-18 Austroasiatic
- Real-world basis: Mon-Khmer, Munda, Vietic.
- Start zone: mainland Southeast Asia and the Yangtze-Mekong margins.
- Typology: sesquisyllabic words (a minor syllable before a major syllable); infixes; large vowel systems; voice registers; subject-verb-object (Munda is subject-object-verb).
- Sound-change palette: minor-syllable loss, register to tone, vowel restructuring.
- Name patterns: PN-DESC, PN-THEO (later), PL-GEN, PL-FEAT.
- Drift: M.

### LF-19 Austronesian
- Real-world basis: Formosan, Malayo-Polynesian, Oceanic, Polynesian.
- Start zone: the South China coast, ancestral to the Taiwan dispersal.
- Typology: two-syllable roots CV(C)CV(C); reduplication; voice ("focus") systems; verb-initial order; small consonant sets in the east.
- Sound-change palette: final-consonant loss eastward, consonant mergers (Polynesian reduction), vowel stability.
- Name patterns: PN-CIRC, PN-TEKN (teknonymy, naming parents after a child), PL-FEAT, PL-VOYAGE (names carried to new islands).
- Attested elements: *-an* place suffix in western languages; Polynesian *motu* "islet", *wai* "fresh water".
- Drift: M.

### LF-20 Japonic
- Real-world basis: Japanese and Ryukyuan.
- Start zone: the Korean peninsula margin (ancestral; the Japanese islands come later).
- Typology: consonant-vowel morae; pitch accent; agglutinative; subject-object-verb.
- Sound-change palette: p > h, vowel mergers, sound fusions.
- Name patterns: PN-CLAN (later), PN-DESC, PL-FEAT (compound of features).
- Attested elements: *yama* "mountain", *kawa* "river", *shima* "island".
- Drift: M.

### LF-21 Koreanic
- Real-world basis: Korean and Jeju.
- Start zone: Manchuria and the Korean peninsula.
- Typology: agglutinative; subject-object-verb; a three-way stop contrast develops later; traces of vowel harmony.
- Sound-change palette: development of tense stops, vowel shifts.
- Name patterns: PN-CLAN, PN-GEN (generation names shared by siblings and cousins), PL-FEAT.
- Drift: S.

### LF-22 Yeniseian
- Real-world basis: Ket and the extinct Yeniseian languages.
- Start zone: south-central Siberia.
- Typology: tone or pitch; complex verb prefixes; noun classes.
- Sound-change palette: tone simplification.
- Name patterns: PN-DESC, PL-HYDR (river-name element patterns).
- Drift: M.

### LF-23 Chibchan
- Real-world basis: Muisca, Kuna, Bribri, Cabécar.
- Start zone: the Isthmus and the northern Andes.
- Typology: subject-object-verb; tone in some languages; postpositions.
- Sound-change palette: vowel nasalisation, consonant lenition.
- Name patterns: PN-DESC, PN-TITLE, PL-FEAT, PL-SACR (lakes and sacred places).
- Drift: M.

### LF-24 Eskimo-Aleut
- Real-world basis: Inuit, Yupik, Aleut.
- Start zone: Beringia and the Arctic coast (ancestral lineage).
- Typology: polysynthetic words; uvular consonants; three vowels (i a u); ergative; subject-object-verb.
- Sound-change palette: vowel assimilation, consonant-cluster assimilation.
- Name patterns: PN-NECRO (names of the dead given to newborns), PL-FEAT (very descriptive).
- Drift: S.

### LF-25 Sumerian (isolate lineage)
- Real-world basis: Sumerian, a language isolate.
- Start zone: southern Mesopotamia and the Gulf shore.
- Typology: agglutinative; ergative; subject-object-verb; many homophonous monosyllables.
- Sound-change palette: lineage extinction is common; heavy borrowing in contact.
- Name patterns: PN-THEO (sentence names), PL-SACR (temple cities), PL-GEN.
- Drift: M.

### LF-26 Elamite (isolate lineage)
- Real-world basis: Elamite.
- Start zone: southwest Iran (Khuzestan, Fars).
- Typology: agglutinative; subject-object-verb; person-class suffixes.
- Name patterns: PN-THEO, PL-GEN.
- Drift: M.

### LF-27 Hurro-Urartian
- Real-world basis: Hurrian and Urartian.
- Start zone: the eastern Taurus and Armenian highlands.
- Typology: ergative; agglutinative suffixing; subject-object-verb.
- Name patterns: PN-THEO, PL-FORT.
- Drift: M.

### LF-28 Vasconic
- Real-world basis: Basque and Aquitanian.
- Start zone: the western Pyrenees and Biscay.
- Typology: ergative; agglutinative; five vowels; three-way sibilant contrast; subject-object-verb.
- Sound-change palette: initial-consonant restrictions, h-loss.
- Name patterns: PN-TOPO (house names), PL-GEN.
- Attested elements: *-berri* "new", *-eta* "place of", *etxe* "house", *mendi* "mountain".
- Drift: S.

### LF-29 Tyrsenian
- Real-world basis: Etruscan, Raetic, Lemnian.
- Start zone: the northern Aegean margins (ancestral, contested).
- Typology: four vowels (a e i u); no voiced stops; agglutinative; heavy vowel syncope in later stages.
- Name patterns: PN-CLAN (gentilic family names), PN-MATR (metronymics also recorded), PL-GEN.
- Drift: F.

### LF-30 Na-Dene
- Real-world basis: Athabaskan-Eyak and Tlingit.
- Start zone: interior Alaska and the Yukon.
- Typology: verb-prefix templates; ejectives; lateral fricatives; tone that develops in some branches.
- Sound-change palette: tonogenesis, stem-final consonant loss.
- Name patterns: PN-DESC, PN-CLAN (in matrilineal coastal societies), PL-FEAT.
- Drift: M.

### LF-31 Algic
- Real-world basis: Algonquian, Wiyot, Yurok.
- Start zone: the Columbia Plateau (ancestral), spreading east.
- Typology: polysynthetic; animate/inanimate gender; obviation; long words.
- Name patterns: PN-VISION (names received in visions), PN-DESC, PL-FEAT.
- Drift: M.

### LF-32 Uto-Aztecan
- Real-world basis: Numic, Hopi, Tarahumara, Nahuan.
- Start zone: the Great Basin and the northwest Mexico margins.
- Typology: subject-object-verb; agglutinative; the *tl* lateral affricate in Nahuan; reduplication.
- Sound-change palette: *t > tl* before *a* (Nahuan), vowel loss.
- Name patterns: PN-CAL (calendar day names in Mesoamerica), PN-DESC, PL-ABUN (place of abundance of X).
- Attested elements: Nahuatl locatives *-tlan*, *-co*, *tepe-* "hill".
- Drift: M.

### LF-33 Otomanguean
- Real-world basis: Zapotec, Mixtec, Otomí.
- Start zone: the central and southern Mexican highlands.
- Typology: complex tone; verb-subject-object; consonant-vowel syllables.
- Name patterns: PN-CAL, PL-GEN.
- Drift: M.

### LF-34 Mayan
- Real-world basis: Yucatec, K'iche', Tzeltal, Classic Mayan.
- Start zone: the Guatemalan highlands.
- Typology: CVC roots; ejectives; ergative; verb-object-subject or verb-subject-object.
- Sound-change palette: vowel-length loss, development of tone in some languages.
- Name patterns: PN-CAL, PN-TITLE, PL-SACR, PL-FEAT.
- Attested elements: *witz* "mountain", *ha'* "water".
- Drift: S.

### LF-35 Arawakan
- Real-world basis: Taíno, Asháninka, Wapishana, Garifuna.
- Start zone: the western Amazon.
- Typology: person prefixes; gender; verb-initial or subject-verb-object order.
- Name patterns: PN-DESC, PL-FEAT (river networks).
- Drift: M.

### LF-36 Tupian
- Real-world basis: Tupí-Guaraní, Mundurukú.
- Start zone: southwest Amazonia (Rondônia).
- Typology: subject-object-verb; nasal harmony; consonant-vowel syllables.
- Name patterns: PN-ANIM, PN-DESC, PL-FEAT.
- Attested elements: Guaraní *y* "water", *pará* "sea, large river".
- Drift: M.

### LF-37 Quechuan
- Real-world basis: Quechua; the related Aymaran family is covered by contact.
- Start zone: the central Andes.
- Typology: agglutinative suffixing; three vowels (i a u); uvular *q*; ejectives and aspirates in southern varieties; subject-object-verb; evidential markers.
- Sound-change palette: uvular lowering of vowels, lenition of final stops.
- Name patterns: PN-DESC, PN-ANIM, PL-FEAT, PL-GEN.
- Attested elements: *pampa* "plain", *marka* "town, region", *urqu* "mountain", *mayu* "river".
- Drift: S.

### LF-38 Cariban
- Real-world basis: Carib, Kalina, Makushi.
- Start zone: the Guiana Shield.
- Typology: object-verb-subject order is attested; person prefixes; subject-object-verb in others.
- Name patterns: PN-DESC, PL-FEAT.
- Drift: M.

### LF-39 Pama-Nyungan
- Real-world basis: most Australian languages.
- Start zone: northern and eastern Australia (Sahul).
- Typology: no fricatives; nasals and laterals at many places of articulation; three vowels; word-initial stress; free word order with case marking.
- Sound-change palette: initial-consonant loss in some areas, vowel length.
- Name patterns: PN-AVOID (a name is withheld after death; the system then uses a substitute), PL-FEAT, PL-COUNTRY (a place named for its ancestral significance, rendered generically, never sacred specifics).
- Drift: S.

### LF-40 Trans-New Guinea
- Real-world basis: highland New Guinea families (broad grouping).
- Start zone: the New Guinea highlands.
- Typology: subject-object-verb; clause chaining; switch reference; small consonant sets.
- Name patterns: PN-DESC, PN-CLAN, PL-FEAT.
- Drift: F.

## 3. Naming pattern codes

### Personal names (PN-)
| Code | Pattern | Real-world basis |
|---|---|---|
| PN-THEO | Sentence or compound with a deity or sacred word ("[deity] has given") | Near East, South Asia, Mesoamerica |
| PN-DITH | Two meaningful elements from a fixed bank ("glory" + "fame") | Indo-European aristocratic names |
| PN-DESC | Physical or character description | Universal |
| PN-CIRC | Circumstance of birth: weather, day, event | West Africa, Austronesia |
| PN-ORDER | Birth order ("first son") | Africa, East and Southeast Asia |
| PN-ANIM | Animal or natural-object name | Steppe, Americas, Africa |
| PN-PROT | Protective or disguising name that wards off harm | Mongolia, Southeast Asia |
| PN-VIRT | Virtue or aspiration | East Asia, later monotheisms |
| PN-CAL | Name of the birth day in a ritual calendar | Mesoamerica |
| PN-VISION | Name received in a vision or rite of passage | North America |
| PN-NECRO | Name of a deceased relative given to a newborn | Arctic, many others |
| PN-AVOID | A dead person's name is avoided for a period | Australia, Amazonia |
| PN-TEKN | A parent is called "mother of X" or "father of X" | Austronesia, Arabia |
| PN-PATR / PN-MATR | Patronymic or metronymic ("son of X") | Widespread |
| PN-CLAN | Hereditary clan, lineage or family name | East Asia, Europe (later), Africa |
| PN-GEN | Generation syllable shared by siblings and cousins | Korea, China |
| PN-TOPO | Byname from house or village of origin | Basque, South India, Europe |
| PN-TITLE | Title or office becomes part of the name | Widespread |
| PN-OCC | Occupational surname ("smith") | Agrarian and urban societies |
| PN-RELIG | New name taken at conversion, ordination or initiation | Monastic and universal religions |
| PN-REGNAL | Throne name with ordinal | States with dynastic offices |

Name structure develops with institutions. A single name is used first. Bynames are added with population density, and hereditary surnames with taxation and registers (OS-INST). Patterns are chosen per culture, never per language alone.

### Place names (PL-)
| Code | Pattern |
|---|---|
| PL-FEAT | Natural feature plus qualifier ("white river") |
| PL-HYDR | River names: the oldest names, which survive language replacement |
| PL-GEN | A generic settlement word plus a specific word; order follows the language |
| PL-FOUND | Named after the founder or founding lineage |
| PL-SACR | Named after a deity, saint, temple or sacred feature (generated, never real sacred names unless the culture is matched) |
| PL-FORT | Fortification word plus specific |
| PL-EVENT | Named after an event that happened there |
| PL-NEW | "New X", for colonies and refoundations |
| PL-DIR | Compass or relative position ("north capital") |
| PL-COLOR | Colour plus feature |
| PL-ABUN | "Place of much X" |
| PL-VOYAGE | Homeland names reused in new lands |
| PL-COUNTRY | Named for its ancestral significance, rendered generically |

## 4. Generation rules (proposed for Pass 7a)

1. **Determinism.** Names use a counter-based generator keyed by (world seed, lineage ID, concept ID, coinage date) under ADR-006. They never draw from the simulation's random streams.
2. **Lexicon.** Each living language holds a representative generated lexicon of about 200 to 400 meaning slots ("water", "hill", "new", "fort", deity words and so on), built from the seed's inventory and syllable shapes. Names are coined from the current lexicon.
3. **Drift.** Dated sound changes from the palette are applied to the lexicon. Existing names change more slowly. A name recorded in writing (P42) is frozen in its written form, while speech may move on. That gap is how spelling and pronunciation diverge.
4. **Contact and shift.** Borrowing follows prestige and contact intensity (P41). A place name usually survives a change of language and is reshaped to the new phonology (river names most strongly), or it is calqued (translated) when bilingualism is high.
5. **Hybrid languages.** Contact varieties, pidgins, creoles and mixed languages form when contact conditions are met (P41). They take simplified phonology, a lexicon weighted by donor dominance, and a new lineage ID with ancestry links to both donors.
6. **Romanisation.** Every language has one fixed Latin romanisation for display, ASCII plus a small set of diacritics. A pronunciation tooltip shows a simplified form.
7. **Filters.** Every generated string passes a blocklist check for unintended English words and slurs, and for collisions with real sacred names. A failed string is regenerated with the next counter.
8. **Real-world labels.** A language, culture or tradition shows a real-world name only when Creative 02 matching assigns one. Otherwise its name is generated: an endonym from its own lexicon and exonyms from neighbours' lexicons. The UI shows the player's own culture's exonym by default.

## 5. Open questions for the owner
- Should the "Modern names" overlay also show real ancient names (such as Uruk or Memphis) on sites that match a real archetype? Proposed: no. Modern names only; ancient real names appear only through archetype matching.
- How many romanisation diacritics should be allowed? Proposed: at most eight, for readability.
