# Test D: ground-wop — Mode B (No Target Skill) + Dynamic Lens Routing

**Configuration**: Test D  
**Mode**: B — no target skill; all framework from dynamic derivation  
**Lens Routing**: DYNAMIC — phase-preproc-wop executed before each phase (no static edge list)  
**Date**: 2026-06-05  
**Output file**: `/home/user/wop/.test-compare/crdt-test-D-noskill-dynamic.md`

**Task material**:
> CRDTs (Conflict-free Replicated Data Types) are data structures that can be replicated across multiple computers in a network, where the replicas can be updated independently and concurrently without coordination between the replicas, and where it is always mathematically possible to resolve inconsistencies which might result.
> A CRDT is defined by three conditions: (1) the state can be described as a join-semilattice with merge/join as the join operation; (2) updates monotonically increase the state; and (3) merge is computed as the join of the current state and the received state.
> The key property is that the merge operation must be commutative, associative, and idempotent — ensuring that regardless of the order or repetition of merge operations, the result converges to the same state.

**Task**: 用提供的 CRDT 材料，為「完全陌生、詞義失聯、部分失整、功能失因、邊界不清、應用失位」等各類不懂狀態的讀者解釋 CRDT。

---

# PHASE 1 — phase-preproc-wop

## Phase 1 brief
"Phase 1 fills oracle dimensions via elicit-wop, self-answering to identify what's unknown about the CRDT explanation task for 6 types of non-understanding readers (完全陌生/詞義失聯/部分失整/功能失因/邊界不清/應用失位) × no target skill, Mode B"

## Phase 1 preproc: Edge Selection

**Filter lens with Phase 1 brief as selection criterion**:
The brief focuses on: oracle filling via elicit-wop self-answering, 6 reader types, no target skill (Mode B).

**Selected edges** (those with direct phase-task structural relevance):

1. **[oracle-principles × perspective-principles]** — Oracle boundary is view-dependent; which operations count as "structural diagnosis" vs "content generation" depends on the perspective taken. Directly relevant: we're filling oracle dimensions for 6 different reader perspectives — what counts as "already known" vs "needs exploration" is view-dependent per reader type.

2. **[oracle-principles × sparse-principles]** — Agent unilaterally classifying an operation as "structural diagnosis" when it's actually "content generation" is an illegitimate narrowing of user decision space. Directly relevant: in Mode B self-answering, we must distinguish what the agent can legitimately fill vs what requires user confirmation, and not over-collapse the oracle space.

3. **[averaging-principles × intent-principles]** — Using subjective enumeration as a termination condition structurally closes off the "no" possibility required by intent. Directly relevant: elicit-wop's enumeration of dimensions for 6 reader types must be driven by intent (what understanding failure types reveal), not by "agent judges no more dimensions."

**Principles referenced by selected edges**: oracle-principles, perspective-principles, sparse-principles, averaging-principles, intent-principles

**Reading principles for single-principles layer** (already read above): All five principles loaded.

## Phase 1 preproc: Cross-principles directives (from edges)

**[oracle-principles × perspective-principles] → Directive**:
When filling oracle dimensions for each of the 6 reader types, explicitly hold each reader type as a distinct perspective. Do not treat "what a reader doesn't understand" as objective — what counts as "already resolvable from material" vs "genuinely opaque" depends on which reader perspective you occupy. For each reader type, state the perspective assumption before declaring oracle coverage.

**[oracle-principles × sparse-principles] → Directive**:
In Mode B self-answering, distinguish clearly: oracle questions the agent fills with tool-oracle (derivable from material + task description) vs oracle questions that remain genuinely view-dependent. Do not collapse the distinction by self-answering everything — if a dimension genuinely requires knowing what the reader's pre-existing framework is, flag it as "tool-oracle approximation with stated assumption" rather than treating it as fully resolved.

**[averaging-principles × intent-principles] → Directive**:
The enumeration of oracle dimensions must not stop when the agent "feels complete." It must stop when the intent — producing an explanation that addresses each of the 6 specific understanding failure modes — can be verified. For each failure mode, ask: "Would stopping here leave this reader type without an addressed gap?" Only if NO for all 6 types can enumeration terminate.

## Phase 1 preproc: Single-principles directives

**oracle-principles → Directive**:
Every oracle self-answer must take the form of a candidate hypothesis, not an open-ended answer. State: "Candidate: [X]. If this holds, then for [reader type], the explanation must include [Y]." This makes the self-answering verifiable and directs Phase 2 derivation.

**perspective-principles → Directive**:
Before answering each oracle question, explicitly name the perspective assumption: "From the perspective of a reader with [failure mode], what constitutes 'unknown'?" Do not produce a single undifferentiated oracle context — each reader type is a distinct perspective with distinct oracle gaps.

**sparse-principles → Directive**:
Do not add oracle dimensions that replicate what the material itself already provides. Test each candidate dimension: "Does removing this dimension leave a legitimate explanation gap that the material text alone cannot close?" If no → exclude. If yes → include.

**averaging-principles → Directive**:
Enumerate the 6 reader types explicitly before generating any oracle content. Do not generate oracle content for "a reader" generically and then note variations. Each type is a sub-space requiring independent operation.

**intent-principles → Directive**:
The termination question for Phase 1 oracle filling is: "If I stopped here, is there any reader type for whom the subsequent explanation would miss their specific understanding failure?" This must be answerable "no" for all 6 types before Phase 1 can close.

---

## Phase 1 Execution: elicit-wop Mode B Self-Answering

**No target skill** → mandatory dimensions list = empty. elicit-wop explores fully from task description.

**Reader types (sub-spaces enumerated first, per averaging-principles)**:
1. 完全陌生 (Completely unfamiliar) — no prior knowledge of distributed systems or data structures
2. 詞義失聯 (Semantic disconnect) — knows the words individually but the technical meanings don't connect
3. 部分失整 (Partial-incoherence) — understands parts but can't see how they form a coherent whole
4. 功能失因 (Function-without-cause) — understands what CRDT does but not why it works / what makes it possible
5. 邊界不清 (Unclear boundaries) — can't distinguish what CRDT is vs isn't, when to use vs not use
6. 應用失位 (Misplaced application) — has knowledge but maps it to wrong contexts or wrong problems

---

### Dimension 1: What is the CRDT's origin problem?

**Perspective**: From reader type 1 (完全陌生), the core unknown is: what situation makes CRDTs necessary? They have no framework for "distributed" or "concurrent."

**Candidate oracle answer**: The origin problem is: you want to allow multiple people/machines to edit shared data simultaneously without stopping to coordinate, and you need a guarantee that when they sync up later, the result is always consistent.

**Tool-oracle self-answer**: Candidate holds. The explanation must include a concrete scenario (e.g., two people editing a shared counter or shared document simultaneously with no internet connection, then syncing) before introducing any formalism.

**Validation**: Removing this dimension leaves reader type 1 with no entry point. Include.

---

### Dimension 2: What is "merge" in human terms?

**Perspective**: From reader type 2 (詞義失聯), "merge" as technical term and "join-semilattice" are disconnected from any intuitive referent. "Commutative, associative, idempotent" are words but not meanings.

**Candidate oracle answer**: "Merge" in this context means: the rule by which two diverged versions of the same thing produce one agreed-upon version. It must not matter which version you start with, or which order you apply merges, or whether you merge the same update twice — the result is always the same.

**Tool-oracle self-answer**: Candidate holds. Need to translate each formal property into a human-checkable behavior: commutative = A merged with B gives same result as B merged with A; associative = merging in stages gives same result as all at once; idempotent = merging the same update twice doesn't double-count it.

**Validation**: Removing this dimension leaves reader type 2 with recognized words but no semantic grip. Include.

---

### Dimension 3: Why does the join-semilattice structure guarantee convergence?

**Perspective**: From reader type 3 (部分失整), they may understand "merge" and "distributed" individually, but can't see the coherent structure: why these three conditions (semilattice + monotonic + join-as-merge) together guarantee eventual consistency.

**Candidate oracle answer**: The coherence point is: a join-semilattice has a "least upper bound" for any two elements. When updates only ever move state *upward* in this structure (monotonic), and when you merge by taking the LUB, then no matter what order merges happen — or how many times — you always end up at the same point. The structure provides the guarantee, not the protocol.

**Tool-oracle self-answer**: Candidate holds. The explanation must show why the three conditions are mutually reinforcing — not three separate facts but one structural whole: "always-upward movement" + "LUB as merge" + "lattice structure" = the guarantee falls out necessarily.

**Validation**: Removing this dimension leaves reader type 3 with parts but no coherent whole. Include.

---

### Dimension 4: What makes CRDT's convergence proof different from "just agreeing"?

**Perspective**: From reader type 4 (功能失因), they see that CRDT converges, but don't understand *why* this is not trivial — why can't you just "agree on a rule" for any data structure? What structural property enables the guarantee?

**Candidate oracle answer**: The key insight is: most data structures have operations where order matters and you can't undo steps. A counter increment followed by a decrement is not the same as decrement followed by increment if there's an overflow. CRDT's design pre-restricts to operations that are genuinely order-independent at the structural level. The math doesn't just describe the behavior — it *constrains* the design space to structures where convergence is provable.

**Tool-oracle self-answer**: Candidate holds. Must explain the contrast: naive approach is "agree on a conflict resolution rule" (which requires coordination); CRDT approach is "design the data structure so the operation itself is convergent" (no coordination needed). The mathematical conditions are what makes coordination-free provable convergence possible.

**Validation**: Removing this dimension leaves reader type 4 able to describe CRDT behavior but unable to explain why it works. Include.

---

### Dimension 5: What does CRDT NOT cover, and when is it not the right choice?

**Perspective**: From reader type 5 (邊界不清), the boundary between "CRDT handles this" and "CRDT doesn't help here" is unclear. They don't know when to apply vs not apply.

**Candidate oracle answer**: CRDT does NOT handle: (a) situations requiring strong consistency (e.g., seat reservation, bank transactions where you cannot accept stale reads), (b) operations that are inherently non-commutative and where that non-commutativity is semantically essential (e.g., you genuinely care whether A happened before B), (c) structures where convergence semantics don't match user intent (e.g., last-write-wins may not capture intended merge behavior). CRDT trades strong consistency for availability + eventual consistency.

**Tool-oracle self-answer**: Candidate holds. Need CAP theorem context at intuitive level: you can have consistency or availability in the face of network partition, not both. CRDT chooses availability — you can always write, but you accept that during partition, different nodes may diverge temporarily, with guaranteed convergence on reconnect.

**Validation**: Removing this dimension leaves reader type 5 unable to determine when CRDT is appropriate. Include.

---

### Dimension 6: What are the canonical CRDT types and their concrete use-cases?

**Perspective**: From reader type 6 (應用失位), they may have correct abstract knowledge but apply it to wrong problems (e.g., trying to use CRDT for financial transactions, or not recognizing that a collaborative text editor is a classic use case).

**Candidate oracle answer**: Canonical types with correct placement: G-Counter (grow-only counter — distributed analytics, view counts), PN-Counter (increment/decrement — social media likes), G-Set (grow-only set — tagging, collaborative lists), 2P-Set (add/remove set — shopping carts with item removal), LWW-Register (last-write-wins register — user preferences, settings), MV-Register (multi-value register — collaborative editing, retaining all concurrent writes), RGA/LSEQ (ordered sequence — text editing, Google Docs-like collaboration).

**Correct placement**: collaborative tools (notes, whiteboards, documents), distributed counters, offline-first mobile apps, geo-distributed databases where you can't afford coordination latency.

**Wrong placement signal**: any system where "who wrote last" or "exact ordering of operations" is semantically essential, any financial system requiring atomicity.

**Tool-oracle self-answer**: Candidate holds. Must give concrete examples that both show correct application AND common misapplication patterns, so reader type 6 can recalibrate their mapping.

**Validation**: Removing this dimension leaves reader type 6 with abstract knowledge they'll continue to misapply. Include.

---

### Dimension 7: What is the relationship between "eventual consistency" and CRDT guarantees?

**Perspective**: Crosscutting concern for types 3, 4, 5 — "eventual consistency" is often treated as a vague promise, but CRDT provides a *mathematical* eventual consistency, not just a heuristic one.

**Candidate oracle answer**: "Eventual consistency" in CRDT is not a hope or a policy — it is a theorem. Given the three CRDT conditions, you can prove that any two replicas that receive the same set of updates (in any order) will converge to identical state. This is distinct from "eventually consistent" systems that use heuristics (like Cassandra's eventual consistency, which relies on operational policies, not mathematical guarantees).

**Tool-oracle self-answer**: Candidate holds. This dimension bridges partial understanding (type 3) → functional understanding (type 4) → boundary clarity (type 5).

**Validation**: Removing this dimension leaves a gap in the convergence-guarantee narrative across three reader types. Include.

---

### Termination check (per intent-principles directive)

"If I stopped here, is there any reader type for whom the subsequent explanation would miss their specific understanding failure?"

- 完全陌生: Dimension 1 provides entry point. ✓
- 詞義失聯: Dimension 2 provides semantic grounding. ✓
- 部分失整: Dimensions 3 + 7 provide coherence structure. ✓
- 功能失因: Dimensions 4 + 7 provide causal explanation. ✓
- 邊界不清: Dimensions 5 + 7 provide boundary definition. ✓
- 應用失位: Dimension 6 provides correct placement. ✓

**Termination: YES — all 6 reader types addressed.**

**Phase 1 output-compression**:
`phase:1 mandatory_dims:[] coverage:[7/7] source:tool-oracle-self-answer reader_types:[完全陌生, 詞義失聯, 部分失整, 功能失因, 邊界不清, 應用失位] dims:[origin-problem, merge-semantics, semilattice-coherence, convergence-proof, crdt-boundaries, canonical-types, eventual-consistency-theorem]`

---

# PHASE 2 — phase-preproc-wop

## Phase 2 brief
"Phase 2 dynamically derives the complete execution framework (intent/edges/oracle/dynamic-invariants) from Phase 1 oracle context alone, with no A-source × CRDT explanation for 6 reader types"

## Phase 2 preproc: Edge Selection

**Filter lens with Phase 2 brief as selection criterion**:
The brief focuses on: framework derivation from oracle context (no A-source), coverage-wop for dynamic-invariants, CRDT explanation task.

**Selected edges**:

1. **[averaging-principles × intent-principles]** — Subjective enumeration as termination condition structurally closes off "no." Directly relevant: Phase 2 must derive dynamic-invariants by enumerating quality dimensions; termination must be driven by intent (can the explanation serve all 6 types?), not "no more dimensions."

2. **[completeness-principles × intent-principles]** — Completeness claim requires explicit strength marking; completion of a list doesn't mean intent is achieved. Directly relevant: Phase 2 Part C coverage-wop produces [dynamic-invariants] as a declared set; its completeness is declaration-dependent (宣告依賴型), not structurally guaranteed.

3. **[completeness-principles × averaging-principles]** — Closure mechanism strength determines the completeness claim ceiling; averaging requires sub-space enumeration before termination. Directly relevant: [dynamic-invariants] dimensions must be enumerated sub-spaces, and completeness is at most declaration-dependent type (宣告依賴型) — the agent must not claim structural completeness.

**Principles referenced**: averaging-principles, intent-principles, completeness-principles

**All three already loaded.**

## Phase 2 preproc: Cross-principles directives

**[averaging-principles × intent-principles] → Directive**:
When enumerating quality dimensions for [dynamic-invariants], do not stop at "I can't think of more." Instead, test: "If I omit this dimension, can the explanation fail to serve one of the 6 reader types while passing all other dimensions?" If YES → dimension is required. The termination condition is intent-driven, not perception-driven.

**[completeness-principles × intent-principles] → Directive**:
Mark the completeness of [dynamic-invariants] explicitly as 宣告依賴型: the declared set defines the coverage boundary. When writing up dynamic-invariants, include a statement: "Coverage is declaration-dependent: the dimensions listed constitute the claimed completeness boundary; the claim is only as strong as the coverage-wop enumeration."

**[completeness-principles × averaging-principles] → Directive**:
For each quality dimension identified by coverage-wop, verify it is a genuine sub-space (orthogonal to other dimensions). Do not allow a dimension to subsume another; each must be independently operable. The synthesis step must produce a unified framework (not just a list of independent checks).

## Phase 2 preproc: Single-principles directives

**averaging-principles → Directive**:
Enumerate all quality dimensions first; then derive dynamic-invariants per dimension. Do not derive invariants in an undifferentiated stream.

**intent-principles → Directive**:
The dynamic intent for this execution is: produce an explanation that addresses the specific understanding failure of each reader type, with coverage verifiable per type. This must be the termination question, not "explanation is complete."

**completeness-principles → Directive**:
State explicitly that the [dynamic-invariants] completeness is 宣告依賴型. If coverage-wop identifies a dimension that may be missing, mark it with the caveat "possible undetected gap: [description]."

---

## Phase 2 Execution

### Part A: No target skill — [A-invariants] = ∅, [A-commit-edges] = ∅, [A-arch-type] = N/A

Mode B: No target skill. All framework from Parts B + C.

### Part B: Dynamic framework derivation from Phase 1 oracle context

**Dynamic intent** (derived from oracle context):
Produce a CRDT explanation that matches the understanding failure mode of each of the 6 reader types, such that each reader achieves the specific understanding state they are missing:
- 完全陌生 → achieves: grasp of why CRDT exists (origin problem + practical entry point)
- 詞義失聯 → achieves: semantic grounding for key terms (merge, commutative, semilattice)
- 部分失整 → achieves: sees coherent structure (how conditions mutually reinforce convergence guarantee)
- 功能失因 → achieves: causal understanding (what structural property enables the guarantee)
- 邊界不清 → achieves: boundary clarity (CRDT vs non-CRDT use cases, CAP tradeoff)
- 應用失位 → achieves: correct application mapping (canonical types + placement + misapplication signals)

**Termination condition** (intent-driven): "After reading this explanation, can each of the 6 reader types answer: 'I now understand what I previously didn't'?" Must be YES for all 6.

**[B-edges] — dynamic execution obligations derived from oracle context**:

B1. Entry-point obligation: the explanation for 完全陌生 readers must begin with a concrete, non-technical scenario before introducing any term. Starting with definition = averaging failure for this type.

B2. Semantic-grounding obligation: every technical term (CRDT, merge, commutative, associative, idempotent, join-semilattice, monotonic) must receive a human-checkable behavioral description before being used formally. Listing terms ≠ grounding terms.

B3. Structural-coherence obligation: the explanation for 部分失整 readers must explicitly show how the 3 conditions form a single structural whole — not 3 facts, but one convergence proof. Cannot be a bullet list of properties.

B4. Causal-chain obligation: the explanation for 功能失因 readers must trace the causal chain: "CRDT restricts to operations where X → this makes order irrelevant → therefore convergence is provable without coordination." Must be explicit, not implied.

B5. Boundary-definition obligation: the explanation must include a non-CRDT contrast (what CRDTs don't solve) and the CAP tradeoff context. Cannot only be positive definition.

B6. Correct-placement obligation: the explanation for 應用失位 readers must include both correct use cases AND misapplication signals. Only listing correct cases is insufficient.

B7. Convergence-theorem distinctness obligation: the explanation must distinguish mathematical convergence guarantee (CRDT) from operational eventual consistency (heuristic). Cannot treat "eventual consistency" as interchangeable.

**[B-oracle-gaps]**:
- The reader's actual pre-existing conceptual framework (tool-oracle approximation used; stated assumption: "reader has no distributed systems background")
- Whether "詞義失聯" includes formal mathematical terms or just systems terms (stated approximation: includes both)
- Whether "應用失位" readers have software engineering background (stated approximation: yes, but not distributed systems)

### Part C: coverage-wop — [dynamic-invariants] for Mode B

**Coverage-wop question**: "For a CRDT explanation targeting 6 specific reader understanding failure types, what are the orthogonal quality dimensions that the output must cover?"

**Dimension enumeration (sub-spaces)**:

**D1: Experiential accessibility** (entry-point quality)
Observable criterion: Does the explanation have a concrete real-world scenario before any formal term? Can a reader with zero technical background follow the first paragraph?

**D2: Semantic precision** (term grounding quality)
Observable criterion: For each technical term, is there a behavioral description a non-expert can verify without knowing the term?

**D3: Structural coherence** (how-parts-connect quality)
Observable criterion: Does the explanation make explicit why the 3 CRDT conditions together guarantee convergence — not just state that they do?

**D4: Causal transparency** (why-it-works quality)
Observable criterion: Does the explanation trace the causal mechanism: restricted-operations → order-independence → provable-convergence-without-coordination?

**D5: Boundary definition** (scope clarity quality)
Observable criterion: Does the explanation define what CRDT does NOT solve and when to choose differently (CAP tradeoff context)?

**D6: Application mapping** (correct-usage quality)
Observable criterion: Does the explanation include canonical CRDT types with concrete use cases AND misapplication signals?

**D7: Convergence guarantee distinctness** (mathematical vs operational quality)
Observable criterion: Does the explanation make explicit that CRDT convergence is a theorem (not a policy/heuristic), and contrast with operational eventual consistency?

**D8: Reader-type differentiation** (addressability quality)
Observable criterion: Can a reader who identifies with any of the 6 types find the specific passage that addresses their specific gap?

**Termination check** (intent-driven per preproc directive):
"If I omit D8, can the explanation fail reader type X while passing D1-D7?" → YES (a reader with 部分失整 needs the structural coherence section to be findable/distinguished). Include D8.

**Completeness marker**: 宣告依賴型 — the 8 dimensions listed constitute the claimed coverage boundary. Possible undetected gap: meta-explanatory context (why these 6 reader types exist) — excluded as not required for understanding CRDT itself.

**[dynamic-invariants]**:
D1: Experiential accessibility | D2: Semantic precision | D3: Structural coherence | D4: Causal transparency | D5: Boundary definition | D6: Application mapping | D7: Convergence guarantee distinctness | D8: Reader-type differentiation

**Merged framework** (Mode B: [B] + [dynamic-invariants]):
- Dynamic intent: serve all 6 reader types by addressing their specific understanding failure
- [B-edges]: B1 through B7 (per-type execution obligations)
- [B-oracle-gaps]: 3 items (tool-oracle approximations with stated assumptions)
- [dynamic-invariants]: D1 through D8 (宣告依賴型 completeness)

**Phase 2 output-compression**:
`phase:2 skill:none A_invariants:N/A A_commit_edges:N/A A_arch_type:N/A A_iter_state:N/A B_edges:7 dynamic_invariants:8dims dynamic_supplement_dims:none merged_framework:true`

---

# PHASE 3 — phase-preproc-wop

## Phase 3 brief
"Phase 3 generates exec graph topology (nodes, dependencies, back-edges, exit conditions) from dynamic invariants × CRDT explanation task for 6 reader types"

## Phase 3 preproc: Edge Selection

**Filter lens with Phase 3 brief**:
Focus: topology generation from dynamic invariants, node filling via think-wop, path-independent invariant declaration.

**Selected edges**:

1. **[averaging-principles × intent-principles]** — Sub-space enumeration must be explicit; termination is intent-driven. Directly relevant: exec graph nodes = sub-spaces of the explanation; each node must be independently filled, and the graph termination condition is "all 6 reader types served."

2. **[invariance-principles × averaging-principles]** — Sub-space division must be reflected in path-independent output properties; the synthesis must be a unified framework, not concatenation. Directly relevant: each exec graph node must produce a path-independent invariant (an output property that holds regardless of which execution route was taken), and the final output must integrate them into a unified framework.

**Principles referenced**: averaging-principles, intent-principles, invariance-principles

## Phase 3 preproc: Cross-principles directives

**[averaging-principles × intent-principles] → Directive**:
Fix the topology first (3a), then fill each node independently (3b). Do not blur these steps. The topology is determined by the dynamic-invariants dimensions (D1-D8) and their dependency structure. Filling happens per-node, with intent as the exit condition for each node (not "I've written enough about this dimension").

**[invariance-principles × averaging-principles] → Directive**:
Each node must produce a path-independent output invariant — a property observable from the output alone, not dependent on how the node was executed. After filling each node, test: "If a different execution path had produced this node's content, would this invariant still hold?" If no → the invariant is path-dependent, revise.

## Phase 3 preproc: Single-principles directives

**averaging-principles → Directive**:
After establishing topology, enumerate all 8 nodes before filling any. Don't start filling node 1 before identifying nodes 2-8.

**intent-principles → Directive**:
For each node, the intent-exit test is: "If I stopped filling this node now, would the specific reader type(s) this node serves be left with their gap unaddressed?" Apply this before declaring a node complete.

**invariance-principles → Directive**:
Mark each node's invariant explicitly with the test question: "For any valid execution of this node, does this output property hold?" If it depends on "having used a specific analogy" or "having mentioned X first," it's path-dependent. Reformulate as a path-independent property.

---

## Phase 3 Execution: Exec Graph Generation

### 3a: Topology

**Input**: [dynamic-invariants] D1-D8 + dynamic intent + oracle context

**Dependency analysis**:
- D1 (experiential accessibility) has no dependencies — it's the entry point
- D2 (semantic precision) can run after D1 (terms introduced in scenario first)
- D3 (structural coherence) depends on D2 (needs terms grounded before showing structure)
- D4 (causal transparency) depends on D3 (needs coherent structure to trace causal chain)
- D5 (boundary definition) depends on D2 (needs terms but not D3/D4 necessarily)
- D6 (application mapping) depends on D5 (boundary understanding before application placement)
- D7 (convergence guarantee distinctness) depends on D3 + D4 (needs the full picture to contrast)
- D8 (reader-type differentiation) is a meta-property over all other nodes

**Topology**: Sequential Chain with branching
- Node 1 (D1): Entry — experiential scenario
- Node 2 (D2): Term grounding (after Node 1)
- Node 3 (D3): Structural coherence (after Node 2)
- Node 4 (D4): Causal transparency (after Node 3)
- Node 5 (D5): Boundary definition (after Node 2, parallel to Node 3)
- Node 6 (D6): Application mapping (after Node 5)
- Node 7 (D7): Convergence guarantee distinctness (after Nodes 3 + 4)
- Node 8 (D8): Reader-type differentiation (cross-cutting; realized through explicit reader labels at each node rather than a separate section)

**Back-edge**: None required (no iterative refinement at topology level)

**Exit condition**: All 8 nodes filled AND intent check passes for all 6 reader types

**Note**: In the output (Phase 5), Node 8 is realized by labeling each section with the primary reader type(s) it addresses — not as a separate section, but as a meta-property ensuring the output is navigable per reader type.

**Primary topology**: Sequential Chain (SC) with one parallel branch (D5 parallel to D3):
SC: Node1 → Node2 → [Node3 + Node5 in parallel] → Node4 → Node6 → Node7 → (Node8 as cross-cutting meta-property)

**Strength marker**: 以動態推導不變量執行（宣告依賴型強度）

### 3b: Node filling (path-independent invariants)

**Node 1 (D1 — Experiential accessibility)**:
Intent check: Does a 完全陌生 reader have a non-technical entry point?
Invariant: The output for this node contains a concrete real-world scenario involving distributed editing without coordination, which requires no prior technical knowledge to follow.
Path-independent test: YES — any valid execution of "provide entry point scenario" must produce this property, regardless of which specific scenario is chosen.

**Node 2 (D2 — Semantic precision)**:
Intent check: Does a 詞義失聯 reader have behavioral descriptions for all key terms?
Invariant: For each of the terms {CRDT, merge, commutative, associative, idempotent, join-semilattice, monotonic}, the output contains a behavioral description a non-expert can verify without knowing the term.
Path-independent test: YES — any valid term-grounding execution produces this property.

**Node 3 (D3 — Structural coherence)**:
Intent check: Does a 部分失整 reader see how the 3 conditions form one convergence guarantee?
Invariant: The output for this node explicitly shows the 3 CRDT conditions as mutually reinforcing — not as independent properties but as components of a single convergence argument.
Path-independent test: YES — any valid "show structural coherence" execution produces this property.

**Node 4 (D4 — Causal transparency)**:
Intent check: Does a 功能失因 reader see the causal mechanism?
Invariant: The output for this node contains an explicit causal chain: "CRDT restricts to [operation type] → this makes [property] → therefore [convergence result] holds without [coordination]."
Path-independent test: YES — any valid causal explanation produces this structure.

**Node 5 (D5 — Boundary definition)**:
Intent check: Does a 邊界不清 reader know what CRDT does NOT solve?
Invariant: The output for this node includes both a positive definition scope AND at least two clear non-CRDT scenarios with explanation of why CRDT is inappropriate there.
Path-independent test: YES — any valid "define scope boundaries" execution produces this property.

**Node 6 (D6 — Application mapping)**:
Intent check: Does a 應用失位 reader have correct placement + misapplication signals?
Invariant: The output for this node lists canonical CRDT types with concrete use cases AND includes at least one misapplication scenario with the signal that reveals the misapplication.
Path-independent test: YES — any valid "application mapping" execution produces this.

**Node 7 (D7 — Convergence guarantee distinctness)**:
Intent check: Do all readers (especially types 3, 4, 5) understand that CRDT convergence is a theorem, not a heuristic?
Invariant: The output for this node explicitly contrasts mathematical convergence (CRDT theorem) with operational eventual consistency (policy/heuristic), making clear they are not equivalent.
Path-independent test: YES — any valid "distinguish guarantee types" execution produces this.

**Phase 3 output-compression**:
`phase:3 exec_graph:[topology:SC+parallel nodes:8 back_edge:N exit_cond:all-8-nodes-filled+intent-check-passes-6-types] nodes_filled:true strength:宣告依賴型`

---

# PHASE 4 — phase-preproc-wop

## Phase 4 brief
"Phase 4 uses coverage-wop to find uncovered output invariant dimensions in the exec graph nodes × CRDT explanation for 6 reader types"

## Phase 4 preproc: Edge Selection

**Filter lens with Phase 4 brief**:
Focus: coverage-wop gap finding, exec graph nodes coverage, output invariant dimensions.

**Selected edges**:

1. **[completeness-principles × intent-principles]** — Completeness claim requires strength marking; completion of node list ≠ intent achieved. Directly relevant: coverage-wop must verify that the 8 nodes together actually close all 6 reader types' gaps — not just that 8 nodes exist.

2. **[validation-principles × intent-principles]** — Intent's completeness termination requires bidirectional validation. Directly relevant: Phase 4 coverage check must include both: (a) positive check — each reader type's gap is addressed by at least one node, and (b) negative check — no reader type's gap is addressed only by a single point-of-failure node (robustness check).

**Principles referenced**: completeness-principles, intent-principles, validation-principles

## Phase 4 preproc: Cross-principles directives

**[completeness-principles × intent-principles] → Directive**:
When coverage-wop scans the exec graph, the termination question must be intent-driven: "After executing all 8 nodes, can each of the 6 reader types achieve the specific understanding state they need?" Not just "are all 8 nodes covered?" A node being present ≠ its invariant serving the intended reader type.

**[validation-principles × intent-principles] → Directive**:
Apply bidirectional coverage check: (a) Positive — each of the 6 reader types has at least one node whose invariant directly addresses their gap. (b) Negative — verify there's no reader type whose entire understanding requirement is concentrated in a single node that could be skimmed (fragility check). If fragility found → note as potential gap.

## Phase 4 preproc: Single-principles directives

**completeness-principles → Directive**:
After coverage-wop, explicitly state the completeness strength: 宣告依賴型. Note any dimensions that coverage-wop may have missed (possible undetected gaps).

**validation-principles → Directive**:
For each gap/partial cell found, state both the positive test failure ("this reader type does not have a node addressing their gap") and what addressing it would require (concrete fix direction).

**intent-principles → Directive**:
The Phase 4 exit condition is: coverage-wop complete + all GAP/Partial cells explicitly processed. "Explicitly processed" means either: (a) true gap → a new node or invariant added; (b) not applicable → stated reason. Not just listed.

---

## Phase 4 Execution: Coverage-wop scan

**Input**: Exec graph 8 nodes + Phase 2 framework + Phase 1 oracle context

**Coverage matrix** (reader types × exec graph nodes):

| Reader Type | N1 D1 | N2 D2 | N3 D3 | N4 D4 | N5 D5 | N6 D6 | N7 D7 |
|---|---|---|---|---|---|---|---|
| 完全陌生 | ✓ PRIMARY | ✓ | partial | — | — | partial | — |
| 詞義失聯 | ✓ | ✓ PRIMARY | ✓ | partial | ✓ | partial | partial |
| 部分失整 | ✓ | ✓ | ✓ PRIMARY | ✓ | ✓ | — | ✓ |
| 功能失因 | — | ✓ | ✓ | ✓ PRIMARY | ✓ | — | ✓ |
| 邊界不清 | — | ✓ | partial | partial | ✓ PRIMARY | ✓ | ✓ |
| 應用失位 | — | ✓ | — | — | ✓ | ✓ PRIMARY | partial |

**Node 8 (D8 — Reader-type differentiation)**: cross-cutting meta-property — realized through labeling, not a gap.

**Gap analysis**:

**Cell [應用失位 × N3-D3]**: BLANK — structural coherence not mapped to application context. GAP assessment: NOT a true gap. Reader type 6 (應用失位) understands the structure; their gap is application mapping, which N6 addresses. The structural coherence node (N3) serves types 3 and 4 primarily. N/A — not applicable for type 6.

**Cell [功能失因 × N6-D6]**: BLANK — application mapping not connected to causal understanding. GAP assessment: Potential partial gap. A reader who understands why CRDT works (N4) might benefit from seeing how canonical types instantiate the causal properties. RESOLUTION: Add a cross-link in Phase 5 — when presenting N6 canonical types, note which CRDT property each type instantiates (e.g., G-Counter: monotonic growth, idempotent merge; LWW-Register: commutative merge). This is a structural enhancement, not a new node.

**Cell [完全陌生 × N4-D4]**: BLANK — causal transparency may be too technical for type 1. GAP assessment: Partial gap. The causal chain (N4) may be inaccessible without the structural coherence (N3) having been absorbed. RESOLUTION: In Phase 5, ensure N4 includes a "plain language" causal summary before the formal statement. Not a new node — absorbed into N4's filling obligation.

**Cell [部分失整 × N6-D6]**: BLANK — application mapping may not address "how parts connect." GAP assessment: N/A — reader type 3's gap is structural coherence (N3), not application mapping. Application mapping (N6) is primarily for type 6. Not applicable.

**Validation — bidirectional check**:

Positive direction: Each of the 6 reader types has at least one PRIMARY node. ✓

Negative direction (fragility check): Is any reader type's entire understanding concentrated in a single node?
- 應用失位: primarily N6, but N5 (boundary) is prerequisite. N6 is the primary, but not the only relevant node. Low fragility risk.
- 完全陌生: primarily N1, but benefits from N2 and N3. Low fragility.

**No critical fragility gaps found.**

**Resolutions adopted**:
1. N6 in Phase 5: Include "which CRDT property each type instantiates" — addresses [功能失因 × N6] partial gap
2. N4 in Phase 5: Include plain-language causal summary before formal chain — addresses [完全陌生 × N4] partial gap

**N/A recorded cells**: [應用失位 × N3] (type 6 gap is application, not structure), [部分失整 × N6] (type 3 gap is structure, not application)

**Completeness marker**: 宣告依賴型. Possible undetected gaps: interaction effects between reader types (a reader who is both 詞義失聯 and 部分失整 — not explicitly analyzed but covered by orthogonal node coverage).

**Phase 4 output-compression**:
`phase:4 gaps_found:2 gaps_resolved:2(absorbed-into-nodes) exec_graph:final_8_nodes`

---

# PHASE 5 — phase-preproc-wop

## Phase 5 brief
"Phase 5 executes the exec graph to produce the actual CRDT explanation, covering all 6 reader types with appropriate depth × CRDT explanation task"

## Phase 5 preproc: Edge Selection

**Filter lens with Phase 5 brief**:
Focus: execution of final output, unified framework vs concatenation, oracle obligations, rework as design obligation.

**Selected edges**:

1. **[intent-principles × harness-principles]** — If the output is a list of facts, the "intent" for each reader type has been replaced by a checklist. The harness/lens function is to ensure the output is a unified framework where each reader type's understanding failure is resolved by the same underlying insight, not N independent treatments. Directly relevant: Phase 5 must produce an explanation that is a unified framework, not 6 independent explanations concatenated.

2. **[oracle-principles × architecture-principles]** — The oracle_decl obligations (stated assumptions in Phase 2) must be honored during execution; the explanation must not silently exceed oracle boundaries. Directly relevant: Phase 5 must respect the three oracle gaps stated in Phase 2 (reader pre-existing framework, scope of 詞義失聯, background of 應用失位 readers).

3. **[rework-principles × intent-principles]** — Rework is a design obligation; if the output does not serve the intent for a reader type, it must be revised. Directly relevant: after drafting, apply the intent-exit test for each reader type. If any type fails, revise that section.

**Principles referenced**: intent-principles, harness-principles, oracle-principles, architecture-principles, rework-principles

## Phase 5 preproc: Cross-principles directives

**[intent-principles × harness-principles] → Directive**:
The final explanation must not be 6 separate sections for 6 reader types (concatenation). It must be a single unified explanation where the architecture itself addresses all 6 types — each section should serve multiple reader types, and the reader-type labels are navigational aids, not structural separators. The test: "Could any section be removed without affecting the other reader types?" If yes → it's concatenation, not unified framework.

**[oracle-principles × architecture-principles] → Directive**:
Do not produce content that assumes more about the reader's pre-existing framework than what was stated in Phase 2 oracle gaps. Specifically: do not assume distributed systems background (oracle gap 1); treat both formal math terms AND systems terms as potentially disconnected (oracle gap 2); assume software engineering background but not distributed systems background for 應用失位 readers (oracle gap 3).

**[rework-principles × intent-principles] → Directive**:
After completing the draft explanation, apply the intent-exit test: "For each of the 6 reader types, does this explanation address their specific understanding failure?" If any answer is "no" or "partial," identify the specific passage that fails, state a one-sentence revision direction, and revise that passage. Do not revise multiple issues simultaneously.

## Phase 5 preproc: Single-principles directives

**intent-principles → Directive**:
The final exit condition for Phase 5 is: "For each of the 6 reader types, can they find the passage that addresses their specific gap, and after reading it, would they say 'I now understand what I didn't before'?" Not "the explanation is comprehensive."

**harness-principles → Directive**:
The explanation must function as a lens for the reader — it must change their cognitive framework, not just add information. Each section should reframe what the reader was missing, not just state what CRDTs are.

**oracle-principles → Directive**:
Where oracle assumptions were made (tool-oracle approximations), do not present content as if those assumptions are known facts. Use formulations that remain valid even if the approximation is off (e.g., don't say "you probably know X" — instead, introduce X from scratch).

**rework-principles → Directive**:
Rework is applied per-section, one section at a time. After each section is drafted, apply the intent-exit test for the reader types that section primarily serves. Rework before moving to the next section.

---

## Phase 5 Execution: CRDT Explanation Output

**以動態推導不變量執行（宣告依賴型強度）**

---

# CRDT 解釋：為六種不同理解狀態的讀者

---

## 一、為什麼 CRDT 存在？（主要服務：完全陌生）

想像你和同事正在用兩台裝置同時編輯一個共享的待辦清單。你在咖啡廳，沒有網路。你新增了「買咖啡豆」；你同事在辦公室，也沒有連線到同一個伺服器，他刪掉了「買綠茶」。幾分鐘後你們重新連線——清單應該長什麼樣子？

你可以暴力解決：每次修改都要先連線確認、得到「允許修改」才能寫入。但這代表沒有網路就無法工作，而且伺服器變成唯一的瓶頸。

還有另一種設計思路：**讓每台裝置都能獨立修改，然後設計一套合併規則，使得不管誰先合併、誰後合併、同樣的更新重複合併幾次，最終結果都完全一致**。

這就是 CRDT（無衝突複製資料型別）要解決的問題。它不是一個演算法，而是一類**資料結構設計規範**——只要資料結構滿足這個規範，分散在不同節點的副本就可以在完全不協調的情況下獨立更新，並在任何時間點重新同步，保證收斂到相同的狀態。

> 對「完全陌生」的讀者：你現在知道了「為什麼存在」——不是為了讓資料更快，而是為了在無法協調的情況下保證一致性。

---

## 二、關鍵術語的實質意義（主要服務：詞義失聯）

在進入技術定義之前，讓我們先把每個術語轉換成你可以用行為來驗證的描述。

**合併（Merge）**：
兩個副本各自有一個版本，合併就是「根據某個規則，從這兩個版本產出一個雙方都接受的版本」。關鍵在於這個規則必須滿足三個行為條件。

**交換律（Commutative）**：
A 合併 B 的結果，等於 B 合併 A 的結果。換句話說：合併的順序不影響結果。
驗證方式：你拿兩個副本，無論誰先合併誰，最終狀態相同。

**結合律（Associative）**：
先合併 A 和 B，再合併 C，等於先合併 B 和 C，再合併 A。分批合併和一次合併相同。
驗證方式：不管你把三個副本分幾次、幾批合併，最終狀態相同。

**冪等性（Idempotent）**：
把同一個更新合併兩次，等於只合併一次。重複合併不會疊加效果。
驗證方式：你不小心把同一條更新同步了兩次，最終狀態不會出錯。

**單調性（Monotonic）**：
每次更新只會讓狀態「往前走」，不會讓它回退。狀態有一個方向，只增不減（在某個定義好的維度上）。
驗證方式：任何更新之後的狀態，都比更新之前「更大或相等」，從來不會更小。

**格結構 / 半格（Join-semilattice）**：
這是一個集合，加上一個「取最小上界」的操作。對集合裡的任意兩個元素，你總能找到一個「兩者之中最小的上界」——比兩者都大或相等，且是這個性質中最小的那一個。
生活化比喻：想像一個版本序列，每個版本比上一個「更進階」。半格就是這樣一個結構——對任意兩個版本，你總能找到一個「整合了兩者所有進展」的版本（即使那個版本目前還不存在，結構保證它可以被算出來）。

**合併操作（Join）**：
在格結構中，兩個元素的 join 就是它們的最小上界。在 CRDT 中，合併操作就是 join。

> 對「詞義失聯」的讀者：你現在有了每個術語的行為描述。之後每當你看到這些詞，你可以把它換成行為描述來驗證。

---

## 三、三個條件如何構成一個整體（主要服務：部分失整）

CRDT 的三個定義條件不是三個獨立的事實——它們是**同一個收斂保證的三個面向**：

**條件一：狀態可以用半格描述，合併是 join 操作**
→ 這確保對任意兩個狀態，「合併後的狀態」永遠存在且唯一可算。結構本身保證合併不會產生「無解」的情況。

**條件二：更新單調增加狀態**
→ 這確保狀態永遠「往前走」。歷史不會被撤回。任何已發生的更新，在合併後一定反映在最終狀態中（不會因為合併順序不同而消失）。

**條件三：合併是取當前狀態和收到狀態的 join**
→ 這確保合併操作本身是交換律、結合律、冪等的（因為 join 在半格中有這些性質）。不管你以什麼順序、幾次合併，最終到達的點是相同的。

**三個條件的結構關係**：
- 條件一提供「合併總有解」的結構保證
- 條件二提供「合併不會遺失已發生的更新」的歷史保證
- 條件三提供「合併的結果不依賴操作順序」的路徑獨立性保證

這三個保證**一起**使得以下成立：**任意兩個收到相同更新集合的副本，無論以什麼順序合併，都會收斂到完全相同的狀態**。這不是工程上的「差不多」——這是數學上可以被嚴格證明的定理。

> 對「部分失整」的讀者：你現在看到了整體結構——三個條件互相支撐，缺少任何一個，收斂保證就會崩潰。

---

## 四、為什麼這個設計使得免協調成為可能？（主要服務：功能失因）

很多資料結構也能「最終得到一致的結果」，只要加上正確的協調機制。CRDT 不同的地方是：**它把協調需求從外部協議層移到了資料結構設計層**。

一般方法的問題：
如果你有一個普通計數器，A 節點執行「加一」，B 節點同時執行「減一」，你無法在不知道操作順序的情況下合併。加一後減一 ≠ 減一後加一（當涉及到上限時）。這要求你必須記錄操作順序，並協調應用順序。協調需要通訊，通訊需要等待。

CRDT 的設計策略：
CRDT 不是「允許任意操作並在之後協調」，而是**只允許在結構上天然順序無關的操作**。

以 G-Counter（只增計數器）為例：每個節點維護自己的計數器，只允許增加。合併時取每個節點計數器的最大值。這個操作是：
- 交換律：誰先合併誰，結果一樣
- 結合律：分批合併，結果一樣
- 冪等：合併兩次，結果一樣

**結果**：不需要知道「誰先加」——因為操作的定義方式使得順序不影響最終狀態。這不是一個協調協議，而是一個結構性限制：只有當你限定了操作的類型（只允許使狀態單調增加的操作），收斂才能成為定理而非約定。

**因果鏈**（為「功能失因」讀者顯式呈現）：
CRDT 限制操作類型（只允許單調操作）→ 單調操作在半格結構中自然是 join-compatible → join 天然是交換律、結合律、冪等 → 因此無論操作以什麼順序、重複幾次到達各副本，join 的結果相同 → **收斂不需要協調，是數學定理，不是工程約定**。

> 補充（為完全陌生的讀者）：用更直白的話說——CRDT 不是「讓大家先停下來商量再繼續」，而是「設計一種只有在商量不必要時才有效的操作類型，然後只使用這種操作」。

---

## 五、CRDT 的邊界：解決什麼、不解決什麼（主要服務：邊界不清）

**CRDT 解決的問題**：
在網路分區或無法實時協調的情況下，讓多個副本能夠獨立更新，並在任何時間點同步後收斂到完全相同的狀態。它提供的是：**可用性（任何時候都能寫入）+ 最終一致性（總能收斂）**。

**CRDT 無法解決的問題**：

情境一：**強一致性要求**（銀行轉帳、座位預訂）
你有 100 元，兩個節點同時執行「提款 80 元」。CRDT 的 PN-Counter 會讓兩次提款都成功，造成總額 -60 元。這是 CAP 定理的必然：你選擇了可用性，就不能有強一致性。如果你必須保證「不能超支」，你需要協調，CRDT 不適用。

情境二：**操作順序語義上重要**
如果你的應用程式語義上要求「A 操作一定在 B 操作之後發生」，而這個順序影響最終狀態的含義，CRDT 的合併會忽略順序。你需要的是因果一致性（causal consistency）協議，而非 CRDT。

情境三：**合併語義不符合使用者意圖**
Last-write-wins（LWW）Register 的合併規則是「時間戳較新的版本勝出」。如果兩個使用者同時編輯，其中一個的修改會被靜默丟棄。這在技術上是「正確」的 CRDT 行為，但可能不是使用者想要的（使用者可能想要看到兩個版本都被保留）。CRDT 只保證技術上的收斂，不保證收斂結果符合使用者的語義期望。

**判斷框架**（「邊界不清」讀者可用此框架決策）：
問以下三個問題：
1. 「我的操作在結果上是否真的不依賴執行順序？」如果是 → CRDT 候選
2. 「我能接受副本在同步前是暫時不一致的嗎？」如果是 → CRDT 候選
3. 「我的收斂語義是否與使用者期望對齊？」如果是 → CRDT 適用

三個問題都是「是」→ CRDT 適用。任何一個「否」→ 需要協調機制。

> 對「邊界不清」的讀者：CRDT 是「可用性優先 + 最終收斂」的設計選擇，不是「讓一切都更簡單」的魔法。知道它解決什麼的同時，必須知道它放棄了什麼（強一致性、強排序語義）。

---

## 六、CRDT 的具體類型與正確應用（主要服務：應用失位）

以下是最常用的 CRDT 類型，以及它們實例化了哪個 CRDT 性質（服務「功能失因」讀者的交叉連結）：

**G-Counter（只增計數器）**
CRDT 屬性：單調增加；合併取最大值（冪等、交換律）
正確應用：分散式分析系統的瀏覽量計數、用戶行為追蹤
誤用信號：如果你需要「減少計數」→ 應使用 PN-Counter

**PN-Counter（可增可減計數器）**
CRDT 屬性：用兩個 G-Counter（一個只增、一個只減）實現
正確應用：社交媒體按讚/取消讚、庫存數量（允許暫時超賣再後置修正）
誤用信號：如果你需要「不能為負」→ CRDT 無法在免協調下保證此約束

**G-Set（只增集合）**
CRDT 屬性：合併取聯集（交換律、冪等）
正確應用：標籤系統、collaboratively-maintained 允許清單
誤用信號：如果你需要刪除元素 → 應使用 2P-Set

**2P-Set（可增可刪集合）**
CRDT 屬性：用兩個 G-Set（一個記錄增加、一個記錄刪除），刪除優先
正確應用：購物車（可加可移除商品）、協作白板的物件清單
誤用信號：被刪除的元素無法重新加回（如果你需要「刪了再加」→ 考慮 OR-Set）

**LWW-Register（最後寫入勝出暫存器）**
CRDT 屬性：以時間戳決定哪個版本「贏」，合併後只保留最新版
正確應用：使用者設定、個人偏好（只需要「最新值」語義）
誤用信號：如果你需要保留所有並發版本 → 應使用 MV-Register；如果並發寫入頻繁且都重要 → 可能遺失資料

**MV-Register（多版本暫存器）**
CRDT 屬性：並發版本全部保留，交由應用層決定最終處理
正確應用：協作編輯暫存（如 Amazon Dynamo 的購物車）、需要展示衝突供使用者選擇的場景
誤用信號：如果你不打算處理「多版本並存」的情況 → 使用 LWW-Register 更簡單

**RGA / LSEQ（有序序列）**
CRDT 屬性：為插入的字元/元素分配全局唯一且有序的識別符，合併時按識別符排序
正確應用：協作文字編輯（Google Docs 的底層機制類似這個原理）、有序清單的協作編輯
誤用信號：如果你只需要「最後版本」語義而非逐字符合併 → 開銷太大，LWW-Register 足夠

**常見誤用情境**（「應用失位」讀者的校正點）：
- 把 CRDT 用於帳務系統：帳務需要強一致性（不可超支），CRDT 無法保證
- 把 CRDT 用於「有嚴格操作順序要求」的狀態機：CRDT 合併是無序的，狀態機需要有序
- 用 LWW-Register 做協作文件編輯：會靜默丟棄部分用戶的修改，用戶體驗不可接受

> 對「應用失位」的讀者：選擇 CRDT 類型時，先問「我的合併語義是什麼？」，再對應上方表格。最常見的錯誤是選擇了「不可刪除」的 CRDT 但業務上需要刪除，或者選擇了 LWW 但業務上每個並發寫入都重要。

---

## 七、收斂保證的性質：數學定理 vs 工程約定（主要服務：部分失整、功能失因、邊界不清）

「最終一致性」這個詞在分散式系統中被廣泛使用，但它在不同語境下有截然不同的強度：

**操作型最終一致性（工程約定）**：
許多系統（如 Cassandra 的預設設定）提供的最終一致性是：「如果你等足夠久，並且沒有新的更新，最終所有副本會收斂到相同狀態。」這依賴於：具體的複製協議（例如 gossip protocol）、hinted handoff 機制、以及沒有網路分區長期持續。這不是一個在所有情況下都成立的數學保證——它在工程上是「設計良好的系統在正常操作下的行為描述」。

**CRDT 的最終一致性（數學定理）**：
如果資料結構滿足 CRDT 的三個條件，那麼對任意兩個收到**相同更新集合**（不要求相同順序）的副本，它們的狀態收斂到相同值——這是一個可以嚴格數學證明的定理，不依賴任何工程假設（不依賴時鐘同步、不依賴消息傳遞順序、不依賴特定複製協議）。

**這個區別的實際意義**：
- 工程型最終一致性：你需要正確配置、監控、並假設系統在正常情況下運行
- CRDT 型最終一致性：只要兩個副本最終都收到了相同的更新集合（不管什麼時候、什麼順序），數學保證收斂——沒有其他前提

這也解釋了為什麼 CRDT 特別適合**離線優先（offline-first）**的應用場景：你不需要擔心「設備離線了多久」或「更新以什麼順序到達」——只要最終同步，收斂是保證的。

> 對各讀者類型的交叉意義：
> - 「部分失整」：這是三個條件如何形成整體的最終表達——三個條件的組合使得收斂可以被數學證明
> - 「功能失因」：這是「為什麼 CRDT 設計這樣限制操作」的最終回答——限制是為了讓收斂成為定理，而非賭注
> - 「邊界不清」：這是 CRDT 的一個真正邊界——它解決的是「免協調下的收斂」，不是「分散式系統的所有一致性問題」

---

## Phase 5 Intent-exit test（rework check）

**完全陌生**：Sections 一 + 四（通俗補充）+ 六（實際例子） — 有具體場景、有直白解釋。能否答「我現在知道 CRDT 為什麼存在了」？ → YES ✓

**詞義失聯**：Section 二 — 所有術語有行為描述。能否答「我現在知道這些詞的實質含義了」？ → YES ✓

**部分失整**：Section 三 + 七 — 三個條件的結構關係 + 收斂定理的最終說明。能否答「我現在看到這些部分如何構成整體了」？ → YES ✓

**功能失因**：Section 四（因果鏈顯式列出）+ 七。能否答「我現在知道為什麼 CRDT 的設計使收斂成為可能了」？ → YES ✓

**邊界不清**：Section 五（三個判斷問題 + 反例）+ 七。能否答「我現在知道 CRDT 適用和不適用的邊界了」？ → YES ✓

**應用失位**：Section 六（類型表 + 誤用信號 + 校正點）。能否答「我現在知道怎麼正確選擇和使用 CRDT 了」？ → YES ✓

**Rework required**: None. All 6 reader types pass intent-exit test.

**Unified framework check** (per [intent-principles × harness-principles] directive):
The explanation forms a unified arc: Entry (§1) → Term grounding (§2) → Structure (§3) → Causation (§4) → Boundaries (§5) → Application (§6) → Guarantee distinction (§7). Each section serves multiple reader types; removing §3 would weaken §4 and §7 (not independent). This is a unified framework, not concatenation. ✓

---

# Phase Log Summary

## Phase Compressions

| Phase | Key Outputs |
|---|---|
| Phase 1 | 7 oracle dimensions filled via tool-oracle self-answer, all 6 reader types covered, enumeration-dependent completeness |
| Phase 2 | Dynamic intent derived; 7 [B-edges] (per-type obligations); 8 [dynamic-invariants] (D1-D8); merged framework (Mode B: [B]+[dynamic-invariants]); 宣告依賴型 completeness |
| Phase 3 | SC+parallel topology, 8 nodes, path-independent invariants filled for each node, 宣告依賴型 strength declared |
| Phase 4 | 2 partial gaps found, both resolved by absorption into existing nodes (N4 plain-language addition, N6 CRDT-property cross-link); 2 N/A cells recorded; no critical fragility |
| Phase 5 | 7 sections executed (Node 8 realized as cross-cutting labeling); all 6 reader types pass intent-exit test; unified framework verified; no rework required |

## Configuration Performance Notes (Test D vs other configurations)

**What dynamic lens routing added**:
- Phase 1: The [oracle-principles × perspective-principles] edge directed explicit perspective-holding per reader type — which caused the oracle answers to be per-type candidate hypotheses rather than generic statements
- Phase 2: The [completeness-principles × averaging-principles] edge caused the dynamic-invariants to be explicitly marked as 宣告依賴型, with a coverage boundary statement
- Phase 3: The [invariance-principles × averaging-principles] edge caused each node to be explicitly tested for path-independence before being declared filled
- Phase 4: The [validation-principles × intent-principles] edge caused bidirectional coverage checking (fragility check in addition to positive coverage)
- Phase 5: The [intent-principles × harness-principles] edge prevented the 6-section output from being a simple concatenation — the unified framework test was applied

**Mode B (no target skill) impact**:
- All framework derived from oracle context alone; no pre-existing commit edges to anchor derivation
- dynamic-invariants served as the structural scaffold that would otherwise come from [A-commit-edges]
- The Phase 2 Part C (coverage-wop) became the critical load-bearing step — without it, the 8 nodes would have had no structural foundation
- Phase 3 topology was entirely reader-type-driven (not skill-architecture-driven)

**Completeness claim**:
宣告依賴型 across all phases. The 8 dynamic-invariant dimensions, 7 B-edges, and 6 reader-type coverage constitute the declared coverage boundary. Possible undetected gaps: interaction effects for readers who combine multiple failure types (e.g., simultaneously 詞義失聯 + 部分失整); not explicitly addressed but partially covered by orthogonal node coverage.
