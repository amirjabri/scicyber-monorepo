# Game Design Document: Daykeeper World & The Singing Circle

**Version:** 1.0 (Finalized Architecture & Mechanics)
**Core Stack:** `glyphlang` (Tier 0) -> `scicyber` (Tier 1) -> `shamanic-engine` (Tier 2) -> `daykeeper-world` (Tier 3)

> Every constant, formula and message in this document is authoritative. Where the
> implementation and this file disagree, this file wins and the code is wrong.

---

## 1. Executive Vision & Core Philosophy

**Daykeeper World** is a living neuro-symbolic simulacrum designed to recreate the
anthropological crucible in which human tribal society, language, and mythology
emerged. Inspired by Terence McKenna's concepts of **Concrescence**, **Visible
Language**, and **Symbolic Telepathy**, the system eliminates conventional game
abstractions (text chat, currency, omniscient spreadsheets, static tech trees) in
favour of a closed dynamical feedback loop.

### The Five Crucible Forces
1. **Perishable Surplus:** food spoils at **28% per cycle**. Hoarding is a dead end; the only reliable storage is social reciprocity ("in your neighbour's stomach") via cross-valley feast relief.
2. **Reverse-Dominance & Humor:** an autonomous **Trickster** voice plus hard non-dominator invariants disrupt ego inflation, predictability and coercive language before hierarchy can calcify.
3. **Fission-Fusion Across Ecological Niches:** three coupled biomes (`River-Clay`, `Brine-Flats`, `Oak-Ridge`) depend on open trade bridges to survive localized droughts and ecological Allee cliffs.
4. **Synchronized Ritual & Non-Verbal Song:** trust, healing and ideology are negotiated strictly through beat-quantized pentatonic call-and-response (*The Singing Circle*) and structured symbolic packets.
5. **Externalized Cultural Memory (The Eschaton Ratchet):** breakthroughs compile into cryptographically sealed **Clay Tablets** (8-fold and 12-fold polar mandalas) and SQLite **Cultural Epochs** that permanently rewrite social compatibility equations ($C_{kl}$) and raise skill ceilings for Generation II.

## 2. Four-Tier Monorepo Architecture

Strict DAG: lower tiers never import upper tiers.

| Tier | Package | Dependencies | Core Responsibilities |
| :--- | :--- | :--- | :--- |
| **Tier 0** | `glyphlang` | Python 3.11+ stdlib only | Frozen contracts (`SCHEMA_VERSION = "1.0"`), 32-byte `MeshBeacon` codec, dual-phase RTA invariants, *Wayeb'* covenant rewrites, `GlyphUtterance`/`ClayTablet`, 16x16 polar dihedral loom codec |
| **Tier 1** | `scicyber` | `glyphlang` (optional `[torch]`, `[llm]`) | Pure-Python Jacobi eigensolver, Graph Laplacian Fiedler unity ($\tilde{\lambda}_2$), 4-pillar Empirical Concrescence ($\mathcal{N}$), Ingression Velocity ($\dot{\mathcal{N}}$), 4D Participation Ratio ($D_{\text{eff}}$), regime-gated middle-layer LLM steering (`HyperspaceAlphaController`), SunVox/WebAudio sensory mapping |
| **Tier 2** | `shamanic-engine` | `glyphlang`, `scicyber`, `PyYAML` | Deterministic seeded `WorldRunner`, Maya Daykeeper calendar, 3-biome coupled-map lattice, asymmetric $N \times N$ trust graph, 5-norm replicator meme ecology, beat-quantized `SingingCircleSession`, SQLite `oral_archive.py` with the 13-day *Trecena* Kiln Gate |
| **Tier 3** | `daykeeper-world` | all three, `fastapi`, `uvicorn` | FastAPI room hub (`/ws/room/{room_id}`), zero-text HTML/WebAudio client (M5), ESP32-S3 LoRa firmware contract, DFHack Lua bridge, CLI Monte Carlo / steering calibration runners |

## 3. Core Gameplay Mechanics

### 3.1 The Singing Circle (Zero-Text Visible Language)
Seven seats: human/AI seats `0..5` plus the autonomous **Trickster** at seat `6`, driven by five pentatonic tones (`A S D F G` -> `D4 E4 G4 A4 B4`).

* **Habit:** high pitch/rhythm monotony, or one soloist dominating the 16-beat window. Flattens the central mandala to low-contrast rigid geometry and dulls the drone filter.
* **Fracture:** button-mashing (**> 60%** beat density) or simultaneous same-beat collisions across seats. Emits angular shards, raises friction, cancels all healing credit.
* **Interlock & Bloom:** answering another seat **1 to 4 beats** later (optimal gap **2 to 3**) with a complementary interval (**+2 or +3 mod 5**) forms luminous bridges and raises **Bloom**.
* **Trickster Harmonization:** when Habit rises or Kairos susceptibility ($\chi$) peaks, the Trickster fires an off-beat disruption. Drowning it out in unison triggers pushback; answering cleanly on an open 4th/5th harmonizes it and charges *Wayeb'* covenant synthesis.
* **World Coupling:** `SingingCircleSession.harvest_world_impulse()` emits a bounded `CircleWorldImpulse` that `WorldRunner.apply_circle_impulse()` applies to the biome's weakest Fiedler cut edge, healing dyadic trust symmetrically, softening one-sided grudges, and unlocking dialectical covenants during *Wayeb'*.

### 3.2 Three-Biome Coupled-Map Lattice & Maya Daykeeper Clock
* **Biomes:** `River-Clay` (eco `0.78`, surplus `0.30`), `Brine-Flats` (`0.68`, `0.24`), `Oak-Ridge` (`0.72`, `0.26`).
* **Ecological dynamics:** logistic regrowth (`0.14`) gated by an Allee cliff (`0.30`); surplus food decays at `0.28` per cycle, incentivizing open-hearth relief along positive-trust links.
* **Calendar:** 260-day *Tzolk'in* (13 tones x 20 signs), 365-day *Haab'* (18 x 20 + 5-day *Wayeb'*), lunar phase `29.53`, Venus cycle `584`, mapping to Kairos susceptibility $\chi \in [0.15, 1.0]$.
* **5-Norm Replicator Meme Ecology:** replicator dynamics with inter-biome diffusion `0.06`. Incompatible norms (`open_hearth_feast` vs `crock_vaulting`, $C_{kl} = -0.45$) generate Clash Friction $\Phi$. Mediating during *Wayeb'* calls `CovenantRegistry.synthesize_covenant()`, rewriting $C_{kl}$ to `+0.35` (`sacred_commons_larder`).

### 3.3 Empirical Concrescence ($\mathcal{N}$) & Sensory Mapping
`scicyber.concrescence` computes $\mathcal{N} \in [0, 1]$ as the Allee-gated smoothed geometric mean ($\epsilon = 0.02$, weights `0.28, 0.24, 0.24, 0.24`) of four pillars:
1. **Graph Complexity (G):** $\tilde{\lambda}_2^{0.5} \cdot H_{\text{VN}}(L) \cdot (1 - 0.5 A)$, where $\tilde{\lambda}_2 = \min(1, \lambda_2 / (0.65 N))$.
2. **Inter-Biome Trade (B):** regional $\tilde{\lambda}_2(G_B) \cdot (0.35 + 0.65 \, \phi_{\text{flow}} \, H_{\text{flux}})$.
3. **Craft Skill Diversity (S):** $M_{\text{gm}} \cdot (0.50 H_{\text{coll}} + 0.50 \sqrt{\text{JSD}}) \cdot (0.80 + 0.20 \tau_{\text{rom}})$.
4. **Dialectical Synthesis (D):** $(1 - m_{\text{excl}}) \cdot (1 - \Phi) \cdot (0.50 H_{\text{meme}} + 0.50 (1 - e^{-0.60 |C_{\text{syn}}|}))$.

**Sensory translation:**
* **Audio tiers:** unison drone ($\mathcal{N} < 0.35$) -> transitional harmonic ($0.35 \le \mathcal{N} \le 0.55$) -> fifth & octave overtones ($0.55 < \mathcal{N} \le 0.75$) -> Bjorklund Euclidean polyrhythmic chimes $E(5,8)$ & $E(7,12)$ ($\mathcal{N} > 0.75$).
* **Velocity filter:** log-scaled low-pass from `320 Hz` ($\dot{\mathcal{N}} \le -0.03$) to `3400 Hz` ($\dot{\mathcal{N}} \ge +0.05$), slew $\tau = 0.25\text{--}0.30$ s.
* **16x16 polar dihedral loom:** $\mathcal{N} < 0.40 \to D_2$; $0.40 \le \mathcal{N} < 0.70 \to D_4$; $0.70 \le \mathcal{N} < 0.85 \to D_8$; $\mathcal{N} \ge 0.85 \to D_{12}$.

> **Implementation note (measured):** on a 16x16 Cartesian lattice the exact
groups are **D2** for fold 2 and **D4** for folds 4, 8 and 12, because 90-degree
rotation is a lattice isometry and `pi/2` is an exact multiple of `2*pi/fold` for
those folds. Fold 12 divides 16 but not as a pixel group, so a literal C12 is not
realisable; the loom enforces D4 structurally and the tests assert exactly that.

## 4. `glyphlang` Visual Grammar, Protocol & Invariants

Three primitives compose every interaction and generational artifact:
1. **Glyphs (symbolic atoms):** six non-dominator `IntentGlyph` opcodes (`OFFER_FEAST`, `WARN_DROUGHT`, `CALL_MIRROR`, `REQUEST_BRIDGE`, `PROPOSE_COVENANT`, `GIFT_TABLET`) plus 2/4/8/12-fold polar mandalas.
2. **Connectors (active topology):** Fiedler Bridges, Harmonic Interlocks, Trickster Pulses, Covenant Knots.
3. **Membranes (selective boundaries):** Invariant Membranes, Separatrix Membranes, Wayeb' Portal Membranes, Kiln-Fired Seals (permanent SHA-256 `ClayTablet` ROM).

### Dual-Phase Runtime Invariants
| Code | Severity | Pre-send check | Post-generation check |
| :--- | :--- | :--- | :--- |
| **GL-NONDOM-01** | `block` | Always active guardrail. | Blocks coercive verbs (`command`, `force`, `obey`, `punish`, `banish`). |
| **GL-GROUND-02** | `block` | Captures live `known_entities`. | Flags invented proper nouns not anchored in world state. |
| **GL-CUT-03** | `require_reconcile` | Fires when weakest Fiedler cut `< 0.35`. | Verifies output addresses the fractured pair or bridge mediation. |
| **GL-ECO-04** | `require_reconcile` | Fires when eco margin `< 0.12` or `famine_stress > 0.40`. | Rejects abstract trance rhetoric that omits land, drought or food sharing. |
| **GL-TONE-05** | `warn` | Monitors steering strength against turbulence. | Catches sermonizing diction or length `> 140` words; triggers alpha backoff. |
| **GL-HONEST-06** | `block` | Validates `GlyphUtterance` against the live `BiomeSnapshot` (blocks `OFFER_FEAST` if `surplus_food < 0.15`; blocks `PROPOSE_COVENANT` outside *Wayeb'*; blocks `GIFT_TABLET` without a sealed hash). | N/A (enforced before broadcast). |

## 5. Closed-Loop Neural Steering (`scicyber`)

Norm-preserving middle-layer residual-stream steering:

$$\mathbf{h}'_t = \frac{\|\mathbf{h}_t\|_2}{\|\mathbf{h}_t + \alpha \mathbf{v}\|_2} \left(\mathbf{h}_t + \alpha \mathbf{v}\right)$$

* **Regime-aware gating (`HyperspaceAlphaController`):** technical query with no violations -> `alpha = 0.0`; `TURBULENCE` -> `0.50 x baseline`; `HABIT` -> anchors at `0.72 x`, rising continuously to `0.85 x` at the habit boundary; `METASTABLE` -> `0.85 x`; `OPTIMAL_HYPERSPACE` -> rising continuously from `0.85 x` at novelty `0.55` to `1.00 x` at novelty `0.75`, and `1.10 x` during *Wayeb'*, clamped to `max_alpha = 1.20`. Turbulence is a hard safety override; the technical-query check returns exactly `0.0` before any gain is evaluated.
* **Bounded retry:** on a post-generation invariant failure, back off `alpha <- 0.65 alpha`, append structured fix constraints, retry up to `max_retries = 2`. Delays are `0.25 s` and then `0.50 s`, capped by `max_delay_s = 4.0 s`; tests inject a no-op sleep. Persistent tone/dominator violations step the calibrated baseline down by `0.10`.

## 6. Finalized Configuration & Core Contracts

### 6.1 Frozen balance configuration
`configs/balance_v1.yaml` is the single source of tuning constants: `allee_cliff 0.30`, `regrowth_rate 0.14`, `carrying_capacity 1.00`, `spoilage_rate 0.28`, `harvest_rate 0.10`, `famine_threshold 0.40`; `fiedler_cut_threshold 0.35`, `ego_drift_rate 0.03`, `feast_trust_gain 0.08`, `hoard_asymmetry_penalty 0.12`; `replicator_dt 0.18`, `inter_biome_diffusion 0.06`, `wayeb_synergy_boost 0.35`; `concrescence.weights [0.28, 0.24, 0.24, 0.24]`, `ema_alpha 0.30`, `trecena_min_positive_days 10`, `trecena_min_net_growth 0.04`, `trecena_min_d_eff 2.40`; the M4 Singing Circle section `circle` (`window_beats 16`, interlock gaps `1..4` with one grace beat at weight `0.50`, complementary steps `[2,3]`, `fracture_density 0.60`, `dominance_threshold 0.45`, `damping_balance_max 0.70`, `damping_depth 0.60`, `damping_min_gain 0.35`, trust gains `0.02/0.02/0.01/0.02`, `bridge_gain 0.10`, `max_notes_per_seat_per_window 8`, `max_glyphs_per_seat_per_window 1`); Monte Carlo targets: survival `0.35-0.60`, crisis `0.15-0.35`. No ecological, social or meme constant may be hardcoded in a `.py` file. Tier 1 steering and retry constants are the exception in form only: because Tier 1 cannot read YAML, they live as frozen stdlib defaults in `ControllerConfig` and `RetryConfig`, and are recorded in §8.

### 6.2 32-byte hardware wire contract (`glyphlang/contracts.py`)
`BEACON_MAGIC = b"SCYC"`, `BEACON_FMT = "!4sHBB4B3Bb3BH3s6sH"` -- `4s(magic) + H(day) + B(biome|wayeb) + B(N) + 4B(G,B,S,D) + 3B(loom_seed) + b(dN) + 3B(Deff,Fiedler,Phi) + H(covenant_mask) + 3s(motif) + 6s(node_id) + H(crc16)`. Exactly **32 bytes**, CRC-16/CCITT-FALSE. The contract is the byte stream: `unpack(pack(x)).pack() == pack(x)`.

### 6.3 Unified communication & clay-tablet protocol (`glyphlang/protocol.py`)
`IntentGlyph` (StrEnum), `GlyphUtterance` (sender/target biome, day, intent, 4-8 motif tones in `0..4`, loom seed, novelty), `ClayTablet` (hash, origin, day, tzolkin label, fold, seed, N, dN, D_eff, motif, covenant, sorted skills, sorted lineage, title, verse, schema), `validate_utterance` (GL-HONEST-06), `fire_clay_tablet` (Kiln Gate: fold `>= 8` and `D_eff >= 2.4`), `verify_and_render_tablet -> (valid, fold, grid)`.

> **Tamper semantics (decided):** one canonical SHA-256 over the payload (first 16 hex chars). There are **no per-field hashes**; verification reports `valid=False` on any mutation and cannot attribute the field. Order is part of the payload, so reordering stored `lineage_names` or `preserved_skills` is detected.

### 6.4 Singing Circle -> WorldRunner coupling
`apply_circle_impulse(impulse)` heals the biome's weakest Fiedler cut symmetrically, applies Fracture stress (asymmetrically: the receiver takes half), and -- when `unlock_covenant_ready` and the date is *Wayeb'* -- calls `CovenantRegistry.synthesize_covenant()` on the worst clash, returning `bridge_before`, `bridge_after`, `unlocked_covenant`, `clash_phi_before`, `clash_phi_after`.

## 7. Verification, Testing & Maintenance Protocol

1. **Unit & contract suite:** Jacobi eigenvalues on `K4` and disconnected graphs; pixel-exact loom symmetry per fold; 32-byte `MeshBeacon` CRC round-trips; dual-phase invariants; Singing Circle anti-spam and Fiedler healing.
2. **Determinism & replay suite:** two runs with identical `(seed, action_log)` yield byte-identical `BiomeSnapshot` JSON hashes.
3. **100-seed Monte Carlo balance regression:** 100 unguided 365-day runs against `configs/balance_v1.yaml`; pass at 35-60% survival, 15-35% Habit/Faction-Split crises, zero NaN/unclipped probabilities.
4. **Steering A/B calibration audit:** compare `alpha = 0` against adaptive steering over `configs/eval_dilemmas.jsonl`; pass at improved stewardship, `< 2%` drop on technical controls, and `>= 95%` post-retry acceptance.

## 8. Implementation notes (M1-M3)

Three functional forms the GDD specifies by constant but not by equation, now
fixed in code and recorded here so the document stays authoritative:

1. **Ego drift is erosion, not mean reversion.** `t <- t * (1 - ego_drift_rate)`.
   Absolute trust loss is proportional to the level (half-life `ln2/0.03 = 23.1`
   days). The mean-reverting reading (`t += r(0.5 - t)`) was rejected because it
   lets warm relationships repair themselves for free and would fight feast
   healing.
2. **The Allee cliff is a strong-Allee logistic.**
   `dEco = r * eco * (1 - eco/cap) * (eco - A) / A` with `r = 0.14`, `A = 0.30`.
   Continuous at the cliff (zero velocity = critical slowing down), sign-flipping
   exactly at `A`, and cap-aware. Per-capita collapse accelerates below the cliff
   even though absolute `dEco` peaks near `eco = 0.15`.
3. **`norm_eff_dim` is not `D_eff`.** The meme ecology's diversity index is
   `exp(H)` over the five norms, in `[1, 5]`, exposed as `meme.eff_dim`. `D_eff`
   stays reserved for Tier 1's 4-D participation ratio, in `[1, 4]`.

### Harvest term (resolved before M3)

With spoilage (`0.28/day`) and relief alone, every surplus decayed to about
`1e-5` by day 30 (`0.30 * 0.72^30`): food was spoiled and redistributed but never
produced, so the Monte Carlo survival band was unreachable.

`ecology.harvest_rate = 0.10` now yields `harvest_rate * eco` per day, taken from
the **pre-step** snapshot alongside spoilage and clamped with it to `[0, cap]`:

```
available = clamp(surplus * (1 - spoilage_rate) + harvest_rate * eco, 0, cap)
```

The yield is eco-linked on purpose: a biome below the Allee cliff has almost no
`eco`, so it cannot harvest its way out of collapse. Steady state is
`harvest_rate * eco / spoilage_rate = 0.10 * eco / 0.28`.

Measured, no relief, three GDD biomes: day 1 surpluses `0.2408-0.2940` (the
level quoted for the starting eco); by day 30 `eco` reaches the cap and every
surplus settles at `0.3571` (= `0.10 / 0.28`). A biome seeded at `eco 0.20`,
`surplus 0.10` decays to `eco 0.0111`, `surplus 0.0071` -- it dries out.

### M3 implementation notes (Tier 1 harness)

4. **Participation ratio (`D_eff`).** For a four-vector `v`, `D_eff = (sum v_i^2)^2 / sum v_i^4`, in `[1, 4]`. The helper normalises by `max|v_i|` first; an all-zero vector returns `1.0` rather than raising or producing NaN. `TopologyState` validates `d_eff` in `[1, 4]`, separately from Tier 2's `norm_eff_dim` in `[1, 5]`.
5. **Regime classification and gain.** Turbulence if `strain >= 0.65` or `coherence <= 0.30`; habit if `novelty <= 0.35` and `strain <= 0.35`; optimal if `novelty >= 0.55` and `coherence >= 0.55`; otherwise metastable. `lambda_2` is carried on `TopologyState` as spectral telemetry; M3 classification uses only `(novelty, coherence, strain)`. The gain anchors are habit `0.72 -> 0.85` over novelty `0..0.35`, metastable `0.85`, optimal `0.85 -> 1.00` over novelty `0.55..0.75`, turbulence `0.50`, resonance `x1.10` only in the optimal band, baseline `1.00`, clamp `[0, 1.20]`. A technical query returns exactly `0.0` before any gain is evaluated. `ControllerConfig` owns every threshold and scale; no literal is buried in the function.
6. **Truth seam.** Tier 1's `GlyphRuleSet` validates an opaque JSON object (`symbol`, `tones`, `fields`) and accepts only when its bound `TruthValidator` returns OK. Tier 2's `glyphlang_truth_validator` maps that object to `GlyphUtterance`/`BiomeSnapshot` and calls `validate_utterance`; this is how `GL-HONEST-06` is enforced without Tier 1 naming a domain entity or importing `BiomeSnapshot`.
7. **Adapter mapping.** `snapshot_to_topology` sets `lambda_2` from the Fiedler telemetry (clamped to `[0, 2]`), `d_eff` from the snapshot or the four-signal participation ratio when the snapshot carries `0.0`, `coherence` from mean trust (falling back to the weakest cut), `novelty` from `novelty_n`, and `strain` from `max(1 - eco, famine_stress, clash_phi)` unless supplied explicitly. Early in a run the starting surpluses are below `famine_threshold`, so `famine_stress = 1.0` and the adapter honestly reports turbulence; the synthetic regime sweep in `demo_m3` exercises the other bands.
8. **Retry and trace.** `RetryConfig` defaults to `max_retries = 2`, delays `0.25 s` then `0.50 s` (capped at `4.0 s`), `alpha <- 0.65 alpha`, and a `0.10` step-down after consecutive tone/dominance rejections. Exhaustion returns a structured `HarnessOutcome(accepted=False, ...)` and never raises. `StepTrace` is canonical JSONL (`sort_keys=True`, compact separators), one line per attempt, with topology values, regime, gain, candidate, verdict and reason. Two fresh interpreters produce byte-identical traces and the global `random` state is unchanged because the mock backend uses only its injected `random.Random(seed)`.

### M4 implementation notes (Tier 3 live hub)

9. **Room and seats.** Seven seats in fixed order: `river_clay`, `brine_flats`,
   `oak_ridge` (first slot each), the same three valleys (second slot), then the
   playable Human Trickster at seat 6 (home ridge). Joins take the lowest free
   seat, so 1–3 players always cover all three valleys, 4–6 fill the second
   slots, and the Trickster enters last. `seat_token` is opaque; a disconnect
   holds the seat for `reconnect_grace_s`, and a token reconnect reclaims it.
10. **Server beat clock.** One 16-beat ritual window is one world day. `BeatClock`
    is a pure counter; production sleeps only through the injected
    `ServerConfig.sleep_fn`, while tests set `manual_clock=True` and use
    `POST /api/rooms/{room_id}/tick?beats=n`. No wall-clock sleep exists in the
    analyzer, session, rooms, archive or server modules.
11. **Locked analyzer wording.** `phase_coherence = Σ answer weights / notes`,
    counting **answers only** (a chain of six notes answered five times scores
    `5/6 = 0.833`). A note answers a different seat when the cyclic gap is
    `1..4`; gap `5` is accepted once at `grace_weight = 0.50`; gap `0` is a
    collision. Notes are analysed in `(beat_phase, seat, arrival)` order, so
    arrival order cannot change a metric. Other pillars: turn-taking balance is
    `H(seat counts)/ln(K)`, motif entropy is `H(stone counts)/ln(5)`,
    non-dominance is `1 - clamp((share - 1/K)/(1 - 1/K))`. Fracture is
    `density > 0.60` or any collision; damping requires `share >= 0.45` and
    `balance <= 0.70`, with `gain = max(0.35, 1 - 0.60·excess)`.
12. **Live bridge (M4 proxy).** `novelty_n = bloom`, an EMA (`concrescence.ema_alpha`)
    of the weighted four-pillar mean using `concrescence.weights`;
    `velocity_dn = bloom_t - bloom_{t-1}`; `d_eff` is the Tier 1 participation
    ratio of the four behavioral pillars. The adapter's input coherence is the
    circle's mean trust, `lambda_2` is the world trust graph's Fiedler value, and
    the explicit strain is `max(1 - mean_eco, clash_phi, normalized_dominance,
    fracture)`; famine is reported per biome and drives glyph availability rather
    than being double-counted as controller strain. Until Tier 1's `concrescence`
    module lands, this bloom is an explicitly documented proxy (M6 replaces it).
13. **Glyph effects (D8).** `offer_feast` forces the next `WorldRunner.step_day`
    feast (the only Tier 2 seam, `feast: bool | None = None`; `None` preserves
    M2/M3 replay digests); `warn_drought` is informational (next-day warnings and
    one-sided trust from the warned valley) and never conjures food;
    `request_bridge` lifts the weakest world cut by `bridge_gain`;
    `call_mirror` symmetrises the worst schism; `propose_covenant` (wire alias
    `seal_covenant`) pre-synthesises the canonical clash pair. Every glyph is
    validated through Tier 1 `GlyphRuleSet` + Tier 2 `glyphlang_truth_validator`
    first (GL-HONEST-06), then by server availability. One glyph per seat per
    window; availability is recomputed on every state broadcast for M5's icons.
14. **Hub archive.** Tier 3 `ArchiveStore` keeps a room-scoped `oral_archive`
    table (canonical `ClayTablet` payload, full payload SHA-256, sealed hash,
    parent lineage hash, timestamp, verified flag) and leaves Tier 2's frozen M1
    `OralArchive` untouched. A new session bootstraps the newest tablet's
    skills/lineage/title; a fired tablet's `parent_hash` continues the chain. At
    most one tablet fires per Wayeb' window, after `evaluate_trecena` and the
    Kiln Gate both pass.

### M5 implementation notes (Tier 3 sensory client)

15. **Live mandala vs verified tablet.** The hub broadcasts no live 16x16 grid,
    so the central mandala is client-synthesised. Its fold comes from
    `circle.bloom` through the Tier 0 thresholds (`0.40/0.70/0.85`), and its
    16x16 cells use the same D2/D4 orbit canonicalisation as `glyphlang.loom`
    so the on-screen symmetry is exact for the fold. `alpha.regime` shapes
    motion and colour temperature, not geometry. The Clay Tablet overlay is the
    only mandala rendered from server truth: it draws the `tablet` frame's
    `grid` verbatim and never re-folds it.
16. **Audio tiers and damping.** The client mirrors §3.3: one unison drone below
    `N = 0.35`, transitional harmonics to `0.55`, fifth/octave overtones to
    `0.75`, and Euclidean `E(5,8)`/`E(7,12)` chimes above it. `circle.velocity`
    drives the log-scaled low-pass (`320 Hz` at `dN <= -0.03` to `3400 Hz` at
    `dN >= +0.05`, `tau = 0.28 s`). `circle.damping.gain` is applied to the
    damping seat's voices only (local and incoming), never to the whole mix, so
    one spamming seat recedes without ducking innocent players.
17. **Honest solo practice.** `SoloPracticeTransport` never fabricates peer
    seats, trust edges or a world economy. It shows the three valleys as unlit
    contours, lights only the local seat, and labels its note-variety/density
    "practice bloom" in the optional telemetry drawer. It runs at 120 BPM and
    keeps the instrument responsive while the socket retries quietly; the 60 s
    warm-up only adds a gentle share affordance, never an error toast.
18. **Static route.** `GET /` serves `apps/daykeeper-world/web/index.html`;
    `GET /manifest.json` and `GET /icon.svg` are same-origin text assets loaded
    once at startup. A missing/oversized/mis-encoded asset returns `503` JSON on
    those three routes while `/health`, `/api/tablets`, `/tick` and
    `/ws/room/{room_id}` stay up. The document is room-agnostic: it accepts and
    ignores `?room=`, because the client validates and rewrites the room id.
19. **Motifs and limits.** A ritual motif is its fixed four-tone base plus up to
    four recent local stones (4-8 tones in `0..4`). The client's note cap is
    read from its protocol contract and asserted against
    `circle.max_notes_per_seat_per_window`; the server remains the authority and
    a `note_flood`/`glyph_limit` rejection produces a dull thud, not text.
20. **Lifecycle guards.** The room id lives in `localStorage` and the
    `seat_token` in per-tab `sessionStorage`; `history.replaceState` is skipped
    on `file:` and wrapped against `SecurityError`. `BeatSync.phase` clamps
    `dt = max(0, now - at)` so the phase is always in `[0, 16)`. A backgrounded
    tab closes its socket without sending `leave`, leaving the 45 s reconnect
    grace intact; `bye(replaced)` goes to honest solo instead of a tab war. The
    client is a single file with no external scripts, styles, fonts, audio files
    or service worker.

### M5.1 implementation notes (reference parity and live-play fixes)

21. **Reference parity is presentation only.** The M5.1 client ports the reference
    prototype's slate palette, regime/Trecena HUD, HTML/SVG ritual seals and
    carved stone pads, whole-veil entry, right-side drawer and sealed tablet
    card, plus its canvas craft (valley sectors, orbiting beads, drought cracks,
    quadratic trust, polar sacred geometry, seat halos, ripples, travel waves).
    The reference's local `CONFIG` world, `advanceDay`, `executeFeast`,
    `computeFiedler`, `scheduleCompanionEcho`, `triggerKilnFiring`, sandbox
    triggers and canvas seat switching are deliberately not ported; biomes,
    trust, alpha, Trecena, archive and legal glyphs remain server state.
22. **Live-play fixes.** A local note is counted once (the pre-M5.1 client
    double-counted its own echo and hit the 8-note cap after four taps). A
    transient socket close now falls back to honest solo while keeping the
    WebSocket retrying; only `bye` or a fatal error closes it. Glyph frames send
    `{intent, tones}` without a guessed `target`, so the server's legal set and
    authoritative distressed biome always agree. Frame-handler errors are
    reported to the drawer instead of being swallowed, solo fallback preserves
    the player's seat/biome, ended voices disconnect, and both make targets use
    `daykeeper_world.server:app`.
23. **Reference voice recipes.** The client ports the reference's warm clay
    drum/ocarina, glassy FM chime, wooden marimba and bent-pluck envelopes, but
    all audible pitches snap to the GDD pentatonic `[62,64,67,69,71]`
    (octaves/ratios are allowed). A soft `82 -> 38 Hz` heartbeat follows the
    server's 500 ms beat (68 Hz in Wayeb'), is toggleable, and is independent of
    the concrescence tier. The FDN reverb (`createDelay`) and per-seat
    `circle.damping.gain` remain; there is no global damping bus and no audio
    file.
24. **Mandala composition.** The live mandala uses the GDD fold exactly
    (`2/4/8/12` from `circle.bloom`) as a 16x16 polar lattice with the
    reference's five highlighted polygon rings, spokes, glowing lattice nodes,
    beat breath and note energy. The tablet overlay remains the only
    server-verified 16x16 grid; it is drawn verbatim and never re-folded by the
    client.

### M5.2 implementation notes (live-room presence)

25. **Join/leave fan-out and replacement ownership.** Every membership change
    (`join`, `leave`, reconnect with a valid `seat_token`) is serialized under
    the room lock and broadcasts the resulting state to all sockets. A new
    socket replaces the old one on the same seat; the old socket's finalizer
    releases the seat only when it is still the registered socket. This closes
    the live race where a phone's old socket disconnected the newly reclaimed
    seat and made the peer disappear from every client.
26. **Measured ceremony stage.** `resizeCanvas` measures the actual
    `.top-hud` and `.bottom-dock` `getBoundingClientRect()` bounds, then centers
    and clamps the arc/seat/mandala radii inside the clear zone. All seven seat
    icons and the three valley arcs stay above the ritual glyphs and stone pads
    on desktop and portrait mobile, including safe-area padding.
27. **Seat presence.** Empty seats are faint hollow dashed campfires; connected
    peers are solid valley-colored orbs with a crisp outer presence halo, a
    bright inner core and a distinct diamond/third-eye mark on the Trickster
    seat. The local seat uses the same orb plus a pulsing double halo. Every
    incoming peer note pulses the source seat, expands a ripple and draws a lit
    thread back to the previous speaker; compatible 1-4 beat interlocks add the
    stronger gold flare. All of this is driven by server `state`/`note` frames.
28. **Circle Voices.** The `I` drawer renders a read-only `Circle Voices (N/7)`
    list for every connected seat: color dot, seat number, display name,
    biome/role, `(you)` on the local seat and the live per-window note count.
    Names are inserted with `textContent`, never `innerHTML`; there are no
    inputs, chat controls or client-side membership edits.

### M5.3 implementation notes (staged loop and fractal horizon)

29. **Two buffers, one authoritative bar.** Each seat has a `staged` next-bar
    pattern and an `active` committed pattern. `stage` is validated against the
    balance note cap, unique phases, and a per-window edit cap. At beat 15 -> 0
    the server unconditionally copies staged to active for connected stage-mode
    seats, ingests the active steps into the analyzer once, persists the pattern
    across bars, and re-runs GL-HONEST-06 for the armed glyph. `note` remains
    valid for M5 clients; a stage-mode seat sending a live note gets `bad_stage`
    rather than a double-counted analyzer event.
30. **Trust-filtered previews, honest committed score.** A `draft` is built from
    the directional `trust.circle.matrix[sender][recipient]`: full at or above
    `draft_full_trust` (0.60), rhythm-only with null stones at or above
    `draft_rhythm_trust` (0.35), and an empty hidden frame below it. The committed
    `state.score` is intentionally unfiltered across connected seats so every
    client can schedule the same active loop. Thresholds and the stage update cap
    live in `balance_v1.yaml`; the wire remains v1 and additive.
31. **Anchored horizon and fractal zoom.** The measured HUD/dock clear zone fixes
    the 16 x 5 horizon ring; stone 0 is the inner ring and stone 4 the outer ring,
    but taps are brush-first and target only the 16 wedges. The surrounding
    fractal uses `r_k = R0 * rho^(k + phi_zoom)`, `R0 = R_h / rho`, fold from
    bloom, octave depth/contrast from `d_eff`, and regime-driven phi/shear.
    Committed patterns imprint on outgoing octaves; the verified 16 x 16 tablet
    grid imprints on the core. Audio is scheduled at absolute
    `barStart + phase * step` values with an 80-100 ms first-bar cushion, a
    persistent bar origin, and soft drift resync; ambient chimes yield to the
    active score while the heartbeat remains.
32. **Bounded client craft.** No CDN, font, audio file, text input, service
    worker, local world simulation, or sandbox cheat returned. The single file
    remains below 160 KiB; the size, seam, external-resource, text-chat and
    per-seat damping guards remain part of `make check`.
33. **Meme ecology telemetry (M5.4).** `state.memes` carries `clash` (normalised
    `MemeState.clash_phi()`), `harmony` (normalised `harmony_phi()`, exactly `0`
    before a covenant), `norms` (five biome-averaged frequencies) and `covenants`
    (synthesised pair count). `clash` splits alternating fractal octaves by a
    chromatic angular offset and applies a per-seat micro-detune scaled by
    `PROTOCOL.micro_detune_cents`; `harmony` widens the filter and overtone
    warmth. A covenant increment eases the split to zero (clean phase-lock) and
    fires a brief golden/indigo bloom. Reduced motion forces the split and bloom
    to zero.
34. **Autonomous Trickster (M5.4).** While Seat 6 has no human, `RoomSession`
    evaluates the previous closed bar. If `trickster_habit_trigger` is set, the
    controller regime is `habit`, and the analyzer flags motif monotony, or if a
    single active seat's share exceeds `trickster_dominance_threshold`, it places
    `trickster_injected_steps` (2–3) deterministic counter-steps into the
    least-occupied phases (fixed syncopation priority), answering the nearest
    predecessor with a `complementary_steps` offset. The steps are ingested
    before the window closes and published as seat-6 rows in `state.score`. A
    human taking Seat 6 suppresses them on the next broadcast. No RNG is used.
35. **Cultural-ROM ancestor (M5.4).** `state.ancestor` is `null` on Generation I
    and the room's most recent sealed tablet on Generation II+: `{generation: 1 +
    archive.count(room_id), digest, motif, grid}` rebuilt with
    `verify_and_render_tablet`. The grid is drawn verbatim at low alpha inside
    the deepest octave (`k = D`, side clamped to `R_h * 0.46` so a low `D_eff`
    never stretches it over the horizon). During *Wayeb'* the synth plays one or
    two ultra-quiet motif tones through the reverb bus on `beat % 8 == 0`,
    beneath an active score.
36. **Client size budget.** The single file is kept below the 160 KiB gate with
    structural reclamation (shared score/roster helpers, one `byId` alias,
    minified protocol JSON, compacted CSS/body indentation, dead-helper removal);
    every M5/M5.3 static guard remains asserted.

### M5.5 implementation notes (Hearth / stage mode)

37. **Zero-seat observers.** `join.observer: true` is the only wire addition
    (`WIRE_VERSION` stays **1**). The server registers observer sockets in a
    separate `RoomHub.observers` collection under `room.lock`, never calls
    `Room.join`, and returns `welcome` with `seat: null`, `seat_token: null`,
    `observer: true`. Observers therefore cannot change `connected` counts,
    seats `0..6`, the trust matrix, dominance or the autonomous Trickster. The
    handshake calls `room.ensure_session()` first, so a TV that opens
    `?room=night&mode=stage` before any phone sees the empty temple/ancestor
    snapshot immediately; `_pump` still skips rooms with zero connected players.
38. **Draft privacy and read-only guard.** `state`, `note`, `glyph` and `tablet`
    broadcasts include observers, while every `draft` send is addressed through
    `hub.socket_for(room_id, seat)` and remains player-only. `stage`, `note`,
    `glyph` and `reset` from an observer receive `reject` /
    `observer_readonly` with zero session mutation. Observer finalizers never
    call `room.disconnect` or release a seat.
39. **Hearth presence.** `state.stage_present` is copied from the hub under the
    room lock before every state snapshot (join, pump, `/tick`, disconnect). It
    is transport metadata, never part of RNG, scoring, archive payloads or replay
    digests. The server broadcasts a fresh state only when the boolean crosses
    `false <-> true`; with two observers, releasing one leaves `true` and emits
    no redundant fan-out.
40. **Wide-display stage math.** In `?mode=stage`, `resizeCanvas` hides the dock
    from its clear zone (`dockTop = h - 24`) and raises the desktop radius clamp
    to `max(118, min(0.36h, 0.20w))` while keeping the `1.32` halo factor. A
    1920x1080 TV yields `R_h ~= 360.6` (was capped at 205); 1280x720 yields
    `224`; 2560x1440 yields `496.9`, with the halo clearing the bottom edge by
    18 px. The join badge shows `<origin>/?room=<room>` immediately on the
    observer welcome and fades once two players are connected.
41. **Controller Audio.** On a player phone, a `stage_present` false -> true
    transition auto-selects Controller Audio when the player has not made a
    manual audio choice: `scheduleTick` returns before score/heartbeat/shimmer/
    ambient chimes, the valley drone gate closes, and non-local `playNote`,
    `playInterlock`, `playRitual` and `fracture` are suppressed; local
    stone-brush previews (`playLocal`) remain. A manual HUD cycle
    Full -> Controller -> Muted sets an in-session override. Stage mode never
    enters Controller mode, ignores persisted mute on boot, and exposes a
    two-state FULL/MUTED control so a TV host cannot get trapped silent.
42. **M5.5 byte budget.** The M5.5 feature work was paired with a measured
    structural reclamation pass: safe CSS whitespace minification with exact
    `touch-action: none;`, `user-select: none;` and `prefers-reduced-motion:
    reduce` spacing preserved; stone-pad transforms moved from ten selectors to
    two variable-driven rules; JS block/line comments, dead constants
    (`STONE_LETTERS`, `GLYPH_META`), redundant `window.` prefixes and two levels
    of JS indentation removed. The final file is **155,793 bytes**, leaving
    **8,047 bytes** free under 160 KiB for the upcoming icaro DSP upgrade, and
    every M5/M5.3/M5.4 static guard remains asserted.

### M5.5b implementation notes (icaro WebAudio DSP)

43. **Master headroom, Just Intonation, shacapa and formants.** The old
    `-18/6` compressor is retuned in place as `masterComp` (`-14/12/4`,
    `0.008` attack, `0.18` release) between the final synth sum and the
    destination; `applyDamping`, `voiceGain(seat)` and the mute gain are
    unchanged. `JI12` is the twelve pure ratios `[1,16/15,9/8,6/5,5/4,4/3,
    45/32,3/2,8/5,5/3,9/5,15/8]`; `stoneHz` derives the semitone offset and
    octave from `PROTOCOL.pentatonic_midi[0]` and blends 12-TET to JI by
    `jiMix = clamp((0.65*harmony + 0.35*(d_eff-1)/3) * (1 - 0.7*clash), 0, 1)`.
    Ensemble voices and phone `playLocal` previews both use `stoneHz`. One
    shared 0.4 s smoothed-noise buffer drives sample-accurate shacapa flicks
    (`2400 -> 4600 Hz`, `Q 2.6`, 85 ms, phases `&3`) and back-swishes
    (`4800 -> 3000 Hz`, `Q 3.2`, 55 ms, phases `&1`, deterministic ±5 ms),
    scaled by `circle.velocity`. River-Clay voices use two parallel formants
    (`Q 5.5`/`7.5 x 0.65`) across `mm/oo/ah/ee`, a 75 ms previous-pitch scoop
    clamped ±5 semitones, a 6 % sigh above 0.42 s, and one shared 5.2 Hz
    vibrato oscillator with explicit per-note detune disconnects.
44. **Theta anti-leak and byte budget.** One persistent sine LFO snaps to the
    nearest integer beat multiple inside `4.5..6.8 Hz` and modulates the drone
    filter (`thetaF`) and a unity `amp` node downstream of `setGate`
    (`thetaA`). `setController(true)` / `setMuted(true)` ramp both taps to
    `0` (`setTargetAtTime(0, now, 0.12)`), so Controller phones stay silent
    between local touches. The feature adds 4 static guards and lands the
    client at **158,616 bytes** (2,823 bytes net over the 155,793 baseline,
    under the untouched `<=159,500` gate), with 5,224 bytes free under 160 KiB;
    the measured reclamation is a level of JS body dedent in BeatSync,
    Reverb/Drone, StageRenderer, TelemetryDrawer, SynthEngine,
    TabletOverlay/App and the transport classes, with every test anchor
    indentation preserved.

### M5.6 implementation notes (native Vega 64 Vulkan stage)

45. **Read-only observer transport.** `apps/daykeeper-stage` joins with the M5.5
    handshake `{"t":"join","v":1,"name":"Hearth-Vulkan","observer":true}` and
    never sends `seat_token`, `note`, `stage`, `glyph` or `reset`. `net.py`
    ingests `welcome`/`state`/`note`/`glyph`/`tablet`, **hard-drops every
    `draft` frame**, and tracks decaying rising-edge flashes for
    `memes.covenants` (`covenant_bloom`) and autonomous Seat 6
    (`trickster_pulse`). The latest `16×16 ancestor.grid` is stored verbatim.
46. **Uniform and plane layout.** `StageUniforms` is seven `vec4<f32>` (exactly
    112 bytes, 16-byte std140) shared by all passes. `score_steps` is 56 vec4
    rows `[seat, phase, stone, weight]`; `trust_mat` is 49 row-major floats
    (from the symmetrized circle edges); `seats_buf` is 8 vec4 rows
    `[connected, valley_id, active_or_notes, is_auto_trickster]` for seats 0..6
    with slot 7 reserved for `weakest_cut`; `ancestor_tex` is a 16×16 `r8unorm`
    byte-verbatim, un-folded ROM (integer-coordinate `textureLoad`, decoded with
    `u32(round(v*255))`).
47. **Four passes.** Pass 1 dispatches `kene_step` `(8,8,1)` over 1024×1024
    ping-pong `rgba16float` with the CFL stencil `2*0.2 + 2*0.2 + 4*0.05 = 1.0`
    (startup `R=1.0` plus a centre `G=0.5` ring, per-beat score seeding) and
    `spore_step` `(64,1,1)` advecting `--spores` particles along `grad(V)`,
    `trust_mat` peer currents and the shacapa/sub FFT impulses. Pass 2 is a
    hoisted-rotation tetrahedral KIFS raymarch with a dihedral fold per step,
    continuous `d_eff` depth, regime motion, a 2-tap `textureSampleLevel` clash
    prism, and the live kené corridors projected onto the walls. Pass 3 adds
    velocity-stretched spore quads, the horizon ring, seat orbs, the purple
    Seat-6 Trickster diamond and the `weakest_cut` arc. Pass 4 runs half-res
    Kawase bright/blur and ACES onto the surface; an `SRGB` pipeline constant
    (1.0 on `*-srgb`, else 0.0) guarantees `pow(col, 1/2.2)` is applied once.
    The internal HDR target is `--render-scale` (default 0.67) of the physical
    size, then composed to native 4K.
48. **1-to-1 icaro FFT.** `audio_fft.py` maps the monitor to the M5.5b DSP:
    `fft_sub 35–90 Hz` (heartbeat/theta), `fft_low 90–400 Hz` (valley drones),
    `fft_vocal 400–2400 Hz` (formants) and `fft_shacapa 2400–8000 Hz` (leaf
    rattle). `auto` resolves the default sink with `pactl get-default-sink` +
    `.monitor`, else scans `sounddevice.query_devices()` for a monitor input;
    without PortAudio/numpy it returns deterministic beat-clock envelopes.
49. **Packaging, CLI and gates.** `pyproject.toml` declares `wgpu>=0.33`
    (0.33.0), `rendercanvas`, `glfw`, `numpy`, `websockets`, an `[audio]`
    extra (`sounddevice`) and the `daykeeper-stage` script. WGSL ships as
    package data under `daykeeper_stage.shaders` and loads only through
    `importlib.resources.files`. `make install-stage`, `make stage` and
    `make run-hearth` (Ctrl-C-safe server + browser + fullscreen stage) are the
    Vega 64 path. Fullscreen is a guarded GLFW `set_window_monitor` on the
    rendercanvas window with a maximized fallback (rendercanvas 3.x exposes no
    public fullscreen API); `F11` toggles and `Escape` closes. Tests:
    **538 passed + 1 skipped** (the headless WGSL suite skips without
    `wgpu`/adapter), `ruff` and `mypy packages apps` clean, and the browser
    client is untouched at **158,616 bytes**.
