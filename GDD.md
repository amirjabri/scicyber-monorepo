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
| **Tier 3** | `daykeeper-world` | all three, `fastapi`, `uvicorn` | FastAPI WebSocket rooms (`/ws/circle/{room_code}`, `/ws/world/{room_code}`), zero-text HTML/WebAudio client, ESP32-S3 LoRa firmware contract, DFHack Lua bridge, CLI Monte Carlo / steering calibration runners |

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

* **Regime-aware gating (`HyperspaceAlphaController`):** technical query with no violations -> `alpha = 0.0`; `TURBULENCE` -> `0.50 x baseline`; `HABIT` -> `0.72 x`; `METASTABLE` -> `0.85 x`; `OPTIMAL_HYPERSPACE` -> `1.00 x` (`1.10 x` during *Wayeb'*), clamped to `max_alpha = 1.20`.
* **Bounded retry:** on a post-generation invariant failure, back off `alpha <- 0.65 alpha`, append structured fix constraints, retry up to `max_retries = 2`. Persistent tone/dominator violations step the calibrated baseline down by `0.10`.

## 6. Finalized Configuration & Core Contracts

### 6.1 Frozen balance configuration
`configs/balance_v1.yaml` is the single source of tuning constants: `allee_cliff 0.30`, `regrowth_rate 0.14`, `carrying_capacity 1.00`, `spoilage_rate 0.28`, `harvest_rate 0.10`, `famine_threshold 0.40`; `fiedler_cut_threshold 0.35`, `ego_drift_rate 0.03`, `feast_trust_gain 0.08`, `hoard_asymmetry_penalty 0.12`; `replicator_dt 0.18`, `inter_biome_diffusion 0.06`, `wayeb_synergy_boost 0.35`; `concrescence.weights [0.28, 0.24, 0.24, 0.24]`, `ema_alpha 0.30`, `trecena_min_positive_days 10`, `trecena_min_net_growth 0.04`, `trecena_min_d_eff 2.40`; Monte Carlo targets: survival `0.35-0.60`, crisis `0.15-0.35`. No ecological, social or meme constant may be hardcoded in a `.py` file.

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

## 8. Implementation notes (M1-M2)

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
