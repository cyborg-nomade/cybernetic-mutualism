# cybernetic mutualism: research program and publication roadmap

## purpose

This document turns the provisional manifesto into a research program. Its aim
is not to defend thirteen theses in sequence, but to make them more precise,
expose them to contrary evidence, and discover where they must be revised.

The work should proceed in three interleaved forms:

1. **theoretical development** — definitions, mechanisms, formal models, and
   encounters with neighbouring traditions;
2. **historical and empirical inquiry** — comparative cases, datasets, source
   criticism, and deliberately selected counterexamples;
3. **constructive experimentation** — simulations, diagrams, small software
   models, and institutional thought experiments.

Posts are public research outputs, not merely announcements of conclusions.
When useful, they should show failed models, unresolved questions, and changes
of mind.

## standards for the program

Every major claim should eventually have:

- an explicit unit and scale of analysis;
- operational definitions for its central terms;
- a proposed causal mechanism rather than an analogy;
- at least one supportive case and one difficult or negative case;
- an account of plausible rival explanations;
- a formal representation where formalisation adds information;
- evidence that could weaken or falsify it;
- a record of how the claim changed during investigation.

Every experiment must also be completable by one independent researcher using
publicly available sources and locally runnable tools. A grant, institutional
affiliation, paid service, private archive, collaborator, or external reviewer
may improve a later replication, but none may be a required gate for completing
the registered primary analysis. If a design cannot meet its integrity standard
under that constraint, it must be narrowed or redesigned before evidence is
collected rather than left contingent on aid that may never arrive.

Research economy is part of design quality. Expensive source collection should
use staged stop rules, deterministic sampling where a census is unnecessary,
and prespecified nested outputs that reuse the same observations without
turning post hoc patterns into new confirmations.

Every case, experiment, and model note should end with **Conclusions and Next
Steps**. That section should state the result the artifact warrants now, its
consequence for the wider theory or claim registry, and the next action most
likely to discriminate between remaining explanations. Caveats must bound a
conclusion, not substitute for one.

The program should resist four recurrent failures:

- **topological reductionism:** treating communication as the sole cause rather
  than a prior constraint within a coupled system;
- **ornamental mathematics:** translating prose into symbols without gaining a
  new prediction, distinction, or test;
- **retrospective inevitability:** reading every outcome as confirmation of a
  theory flexible enough to explain anything;
- **normative leakage:** silently turning descriptions of recurrence, fitness,
  or stability into moral endorsements.

## common analytical language

The initial social circuit remains:

> communication topology → productive organisation → material and cultural
> artefacts → worldview and philosophy → political organisation → communication
> topology

Let its domains be `T`, `P`, `A`, `W`, and `S`. A useful formal starting point is
not a one-way chain but a coupled state:

```text
x(t) = [T(t), P(t), A(t), W(t), S(t)]
dx/dt = F(x, G, R, E, D, ξ)
```

Here `G` is the multilayer communication graph, `R` resource and energy
constraints, `E` ecological conditions, `D` demographic conditions, and `ξ`
unmodelled shocks and noise. A communication substrate `σ` defines a feasible
topology space `Ω(σ)`; institutions trace paths within that space.

This notation is provisional. Its value will depend on whether it helps
distinguish competing histories and generate conditional predictions.

## thirteen thesis modules

### 1. mutualism as a theory of progress

**Central question:** Can mutualism be reconstructed as a theory of historical
development rather than only a family of economic proposals?

Develop the meanings of seriality, collective force, progress, regression, and
phase transition in Proudhon. Separate what the sources establish from the
project's reconstruction. Compare linear, cyclical, dialectical, evolutionary,
and path-dependent accounts of change.

Test the thesis against episodes that combine progress at one scale with loss at
another: industrialisation, colonial infrastructure, welfare-state formation,
post-socialist transition, and digitalisation.

**Outputs:** a close-reading essay; a genealogy of the term *progress*; and a
diagram showing scale-dependent gains and losses.

### 2. antinomies as dynamical relations

**Central question:** When is an opposition an indissoluble relation rather than
a contradiction awaiting logical or historical resolution?

Translate antinomy into the language of coupled dynamics: mutual dependence,
positive and negative feedback, delay, saturation, and metastability. Compare
Proudhon with Hegel without reducing either to a slogan. Distinguish logical
contradictions, political conflicts, trade-offs, and co-constitutive processes.

Candidate cases include liberty/authority in federations, competition/
cooperation in open-source projects, autonomy/coordination in disaster
response, and central command/local initiative in revolutionary organisations.

**Experiment:** construct minimal two-variable models and identify which
behaviours—equilibrium, oscillation, lock-in, bifurcation, collapse—correspond to
different meanings of "balance."

### 3. communication as material constraint

**Central question:** In what defensible sense is communication topology
material and causally prior?

Define substrate, channel, signal, latency, fidelity, bandwidth, durability,
addressability, cost, and return capacity. Distinguish physical infrastructure,
protocol, ownership, routing authority, and actual use. Identify conditions
under which productive organisation changes before communication topology and
therefore challenges priority.

Comparative cases: scribal administration, print and confessional conflict,
telegraphy and integrated markets, rail and military mobilisation, broadcasting
and mass politics, containerisation, mobile money, and internet platforms.

**Outputs:** an operational vocabulary; a causal diagram; and an essay titled
"the base has a topology."

### 4. society as a recursive circuit

**Central question:** Does the five-domain circuit explain more than a generic
claim that everything affects everything?

Specify coupling strengths, delays, thresholds, and asymmetries between `T`,
`P`, `A`, `W`, and `S`. Establish criteria for assigning an observed phenomenon
to a domain and allow multilayer membership where necessary. Compare the circuit
with Marxian base/superstructure, cultural materialism, Luhmannian systems, and
actor-network approaches.

**Case reconstruction:** select one transition—such as print and the
Reformation—and narrate it five times, beginning from each domain. Compare which
account explains timing, geographic variation, and failed diffusion best.

**Simulation:** build a coupled five-variable model, then test whether observed
regimes require all five domains or whether a simpler model performs as well.

### 5. substrates define spaces; phases trace paths

**Central question:** Can a communication substrate define a measurable feasible
topology space without becoming a rigid stage theory?

Clarify overlap between oral, scribal, print, broadcast, digital, platform, and
persistent-live substrates. Develop indicators for the boundary of `Ω(σ)`:
maximum practical degree, distance cost, broadcast asymmetry, persistence,
searchability, verification, and coordination latency.

Use paired comparisons where the same nominal substrate yields different
institutions, and where similar institutions persist across different
substrates. Candidate comparisons include early modern print regions, radio in
democratic and authoritarian systems, and internet adoption under different
state capacities.

**Experiment:** impose changing graph constraints on identical agent rules and
measure which organisational forms become feasible, dominant, or extinct.

### 6. centralisation and decentralisation as coupled production

**Central question:** Under what conditions does decentralisation generate new
hubs, and when does centralisation enable autonomous edges?

Replace institutional labels with network measures: in-degree concentration,
betweenness, eigenvector centrality, modularity, assortativity, ownership,
protocol control, routing discretion, and exit cost. Distinguish centralisation
of infrastructure, decision, wealth, attention, and epistemic authority.

Cases should include the early web and platform capture, open protocols versus
proprietary platforms, electrical grids and microgeneration, cryptocurrency
mining and exchanges, federated social media, supply-chain standards, and party
federalism.

**Simulation:** allow preferential attachment, economies of scale, congestion,
exit, interoperability, and antitrust interventions. Map the parameter regions
in which decentralisation persists or recentralises.

### 7. productive conflict without moralised suffering

**Central question:** Which institutional conditions convert rivalry into
adaptation rather than monopoly, arms race, or collapse?

Connect excitation and inhibition to contestability, reciprocal guarantee,
transparency, resource ceilings, exit, federation, and punishment of capture.
Separate the explanatory claim that conflict can produce information from any
claim that pain or domination is desirable.

Compare scientific priority competition, open-source forks, regulated markets,
electoral opposition, adversarial legal systems, military arms races, and
ecological competitive exclusion.

**Experiment:** model populations with innovation benefits from rivalry and
nonlinear damage from escalation. Test which combinations of negative feedback
preserve diversity and output.

### 8. Marx as necessary and insufficient

**Central question:** What changes when communication topology joins or
displaces production relations at the deepest explanatory layer?

Identify propositions inherited from Marx rather than invoking "Marxism" as a
single object. Compare causal precedence in production-first and
communication-first explanations. Study how class power controls channels and
how new channels reorganise class formation.

Core cases: Soviet planning and information bottlenecks; Project Cybersyn;
Chinese reform, local experimentation, and political centralisation; logistics
and containerisation; financial data networks; platform labour; and the
attention economy.

**Comparative design:** for each case, construct rival timelines of changes in
communication, ownership, production, and state organisation. Look for temporal
precedence, necessary conditions, and cases where the proposed ordering fails.

**close reading:** pair Proudhon's 1846 *System of Economic Contradictions; or,
The Philosophy of Misery* with Marx's 1847 *The Poverty of Philosophy*.
reconstruct Marx's economic and dialectical objections, test them against
Proudhon's text and later work, and distinguish a real materialist correction
from polemical narrowing or retrospective Marxist canon formation.

### 9. direction without destination

**Central question:** Is increasing extent, persistence, speed,
differentiation, and complexity a real historical tendency or a selection-biased
description of survivors?

Disaggregate complexity into measurable properties. Distinguish greater
connectivity from greater variety, hierarchy, computation, and adaptive
capacity. Incorporate energetic cost, maintenance burden, ecological limits,
war, and catabolic simplification.

Cases: imperial collapse, loss and recovery of literacy, infrastructural decay,
long-distance trade contractions, state simplification, and rapid digital
expansion. Negative cases are essential.

**Evidence project:** assemble long-run proxies with uncertainty ranges and
pre-register what pattern would count as direction, stagnation, reversal, or no
general tendency.

### 10. determinism without predictive omniscience

**Central question:** What explanatory work does determinism do once uncertainty,
noise, reflexivity, and bounded models are admitted?

Separate metaphysical determinism from methodological causal explanation.
Develop the implications of path dependence, chaos, endogenous model use, and
second-order observation. Compare cybernetic accounts with compatibilism,
structural causation, critical realism, and Luhmann's observer-dependent
descriptions.

**Thought experiments:** self-defeating forecasts, public models that change the
system modelled, and interventions whose effects depend on belief in the model.

**Output:** an essay explaining why political action remains causal without
requiring an uncaused chooser.

### 11. control without a controller

**Central question:** How can societies steer when every steering apparatus is
inside the system, observes partially, and can itself be captured?

Operationalise sensing, model variety, memory, latency, actuation, audit,
Goodhart effects, and channel manipulation. Compare planning, markets,
democracy, bureaucracy, science, and media as incomplete control systems rather
than mutually exclusive answers.

Cases: Cybersyn; Soviet material balances; central-bank signalling; pandemic
response; disaster management; Wikipedia governance; content moderation; and
participatory budgeting.

**Simulation:** compare a central controller, price-mediated coordination,
polycentric governance, and hybrid recursive control under changing complexity,
delay, strategic reporting, and shocks.

### 12. making the theory risk failure

**Central question:** Which observations would genuinely make cybernetic
mutualism less credible?

Build a claim registry with confidence levels, predictions, rival hypotheses,
evidence for and against, and revision history. Separate failures of a dataset,
an operational measure, a local model, and the general program.

Initial adversarial tests:

- production or state changes consistently predict topology better than the
  reverse ordering;
- substrate changes fail to constrain observed network forms;
- centralisation cycles vanish when measured at explicit scales;
- coupled models do not outperform simpler independent-shock models;
- apparent increases in complexity are sampling artefacts;
- predicted capture does not occur where scale incentives are strongest.

**Output:** a public falsification ledger updated alongside later posts.

### 13. development through correction

**Central question:** What institutions allow an intellectual project to use
criticism as feedback without dissolving into incoherence or becoming a closed
doctrine?

Define versioned theses, issue-based criticism, source correction, model
replication, and explicit decision records. Distinguish pluralism from the
absence of a research object. Invite adversarial readings from mutualist,
Marxist, liberal, conservative, systems-theoretical, and empirical perspectives.

**Experiment:** publish selected claims with structured questions and track
which kinds of criticism produce clarification, revision, abandonment, or new
research branches.

**Output:** a living "changes to the theory" document rather than a retrospective
claim that every revision was already implicit.

## comparative case portfolio

Cases should be chosen for variation, not fame. The portfolio should contain:

- **substrate transitions:** writing, print, telegraph, broadcast, digital
  networks, and platform capture;
- **control systems:** Soviet planning, Cybersyn, Chinese experimentation,
  central banking, disaster response, and platform moderation;
- **polycentric systems:** federations, commons governance, open source,
  Wikipedia, scientific communities, and mutual-aid networks;
- **capture and recentralisation:** railways, telecommunications, cloud
  computing, app stores, cryptocurrency exchanges, and logistics platforms;
- **breakdown and simplification:** imperial fragmentation, infrastructural
  collapse, communications blackouts, sanctions, and ecological constraint;
- **negative cases:** transitions in which the expected topology change did not
  produce the predicted institution, or the institution changed without a
  preceding communication shift.

For every celebrated case, seek a matched comparison with a different outcome.
The China case, for example, should be compared across periods and provinces and
against another developmental state rather than treated as a self-explanatory
exception.

## evidence program

### source layers

1. **primary historical material:** correspondence, administrative records,
   laws, technical standards, budgets, maps, newspapers, and contemporary
   accounts;
2. **curated quantitative data:** trade, transport, postal, telegraph, media,
   demographic, firm, state-capacity, and internet datasets;
3. **network reconstructions:** nodes, edges, direction, weights, ownership,
   latency, and missing-data assumptions;
4. **secondary interpretations:** used comparatively, with disagreements made
   visible;
5. **project-generated data:** simulation outputs, coded timelines, claim
   registries, and replication packages.

### evidence ledger

Each important item should record provenance, date range, geographic coverage,
unit of analysis, transformation steps, uncertainty, access conditions, and the
claim for which it is evidence. Quotes and historical assertions should link to
page-level sources whenever possible.

### methodological toolkit

- comparative historical analysis and process tracing;
- temporal precedence and event-sequence analysis;
- social and multilayer network analysis;
- interrupted time series and event studies where identification permits;
- qualitative comparative analysis for medium-sized case sets;
- agent-based and dynamical-systems modelling;
- sensitivity, robustness, and ablation analysis;
- prediction and revision ledgers to constrain hindsight.

## simulation program

### model 1: hub formation and capture

Agents create edges for utility, trust, and reach. Scale economies and
preferential attachment favour hubs; congestion, exit, interoperability, and
countervailing rules oppose capture. The main outputs are concentration,
modularity, resilience, innovation rate, and user welfare under shocks.

### model 2: the five-domain circuit

Represent `T`, `P`, `A`, `W`, and `S` as delayed coupled variables. Explore
whether different coupling matrices produce stable regimes, oscillations,
lock-in, phase change, or collapse. Compare against reduced models to determine
whether the five-domain architecture earns its complexity.

### model 3: requisite variety and planning

An environment generates disturbances of changing variety. Central,
distributed, market-like, and polycentric controllers receive incomplete and
strategically distorted signals. Compare response quality, cost, latency,
adaptation, and capture.

### model 4: productive conflict

Rival agents gain information and innovation from contest but incur nonlinear
escalation costs. Test exit, transparency, resource ceilings, reciprocal
guarantees, federation, and sanctions as inhibitory mechanisms.

### model 5: substrate transition

Keep agent preferences fixed while changing feasible degree, distance cost,
latency, persistence, and broadcast asymmetry. Observe which institutions can
form and whether substrate change alone reproduces historical patterns.

Every simulation should ship with assumptions, source code, reproducible seeds,
parameter sweeps, negative results, and a plain-language account of what the
model cannot establish.

## tangents worth cultivating

Tangents earn a place when they alter a variable, mechanism, or test. Promising
directions include:

- cybernetics beyond metaphor: Wiener, Ashby, Beer, second-order cybernetics,
  and the politics of cybernetic institutions;
- media ecology and communication history: Innis, McLuhan, Ong, postal systems,
  standards, and logistics;
- Luhmann, autopoiesis, and the reproduction of communication;
- symbiosis, mutual excitation, ecological succession, and evolutionary major
  transitions—used carefully rather than as direct social analogies;
- neuroscience and excitation/inhibition as a source of formal motifs, not
  political legitimation;
- commons, polycentricity, federation, and institutional diversity;
- cliodynamics, secular cycles, state capacity, and elite competition;
- information theory, algorithmic complexity, and the energetic cost of
  communication;
- artificial intelligence as a communication substrate, model-producing actor,
  and potential new concentration mechanism;
- archives, forgetting, deletion, and the political economy of social memory;
- rumours, propaganda, secrecy, encryption, and adversarial communication;
- disability, language, translation, and unequal access to channels;
- urban form and transportation as communication topology;
- catastrophe, war, climate stress, and deliberate simplification.

## publication architecture

The thirteen thesis essays should be interleaved with cases and models. A
provisional sequence is:

1. **after dark mutualism:** why the name changed and what remains;
2. **antinomies are dynamical systems:** manifesto points 1–2;
3. **Marx against the *Philosophy of Misery*:** a paired close reading;
4. **the base has a topology:** point 3;
5. **case study — print, Reformation, and state formation**;
6. **the five-domain circuit:** point 4;
7. **substrates and feasible topology spaces:** point 5;
8. **model note — a minimal substrate-transition simulation**;
9. **how decentralisation manufactures hubs:** point 6;
10. **case study — the open web and platform capture**;
11. **productive conflict and its inhibitors:** point 7;
12. **Marx after the communication turn:** point 8;
13. **case study — Cybersyn and Soviet information bottlenecks**;
14. **case study — China as a coupled centralisation problem**;
15. **direction without destiny:** point 9;
16. **case study — collapse, simplification, and lost complexity**;
17. **determinism, reflexivity, and political action:** point 10;
18. **control without a controller:** point 11;
19. **model note — central, distributed, and polycentric control**;
20. **how cybernetic mutualism could be wrong:** point 12;
21. **a protocol for correction:** point 13;
22. **research report — what survived the first cycle**.

This order is a scaffold, not an obligation. A live case, newly available
archive, failed model, or productive digression may interrupt it.

## standard anatomy of a research post

Where appropriate, posts should include:

1. the claim in one paragraph;
2. definitions and scale;
3. the proposed mechanism;
4. the strongest available evidence;
5. a difficult case or rival explanation;
6. a model, diagram, dataset, or close reading;
7. what would change the conclusion;
8. consequences for the wider theory;
9. open questions and the next research action.

Shorter notes, source annotations, failed experiments, and polemical
interventions need not imitate this format.

## repository development

As material accumulates, add:

```text
research/
  glossary.md
  claims.md
  bibliography.md
  cases/
  evidence/
  models/
  decisions/
posts/
```

- `glossary.md` should distinguish technical, inherited, and project-specific
  meanings.
- `claims.md` should be the falsification and revision ledger.
- `bibliography.md` should separate read, partially read, and candidate works.
- `cases/` should hold comparable case templates rather than free-form notes.
- `evidence/` should contain provenance records and links, not copyrighted
  source dumps.
- `models/` should contain reproducible code and results.
- `decisions/` should record major conceptual changes and their reasons.

## First Research Cycle — Complete

**Status:** Complete as of 2026-09-01. The completion decision is recorded in
the [first-cycle synthesis and decision
record](research/decisions/first-cycle-synthesis.md).

The immediate cycle should produce five concrete artifacts:

1. [x] a project glossary for antinomy, topology, substrate, centralisation,
   decentralisation, control, complexity, and progress;
2. [x] a claim registry extracting the manifesto's empirical and conceptual
   claims;
3. [x] the essay "after dark mutualism," clarifying continuity and rupture;
4. [x] a paired case design for print/Reformation and a difficult comparison;
5. [x] a [minimal two-variable antinomy simulation](models/antinomy/README.md)
   with a visual parameter map, reproducible sweep, tests, and stated failure
   conditions.

The cycle's completion condition was not the checked artifact list alone. It
required the artifacts to reveal at least one necessary manifesto revision.
That condition was met: the synthesis found that section 2's assertion that
every order generates new asymmetries and counterforces exceeded CM-05's
available warrant. The [dated manifesto
revision](MANIFESTO.md#2-antinomies-do-not-end) now states a bounded,
falsifiable tendency. No claim confidence was raised by closing the cycle.

## Second Research Cycle — Complete

**Status:** Proposed on 2026-09-01 and activated on 2026-09-03 after review and
acceptance of the first-cycle decision record and bounded manifesto revision.
Activation is a workflow decision, not an empirical result. The public essay is
complete. The robustness package is merged, with CM-04 narrowed at C1. The
empirical preregistration was accepted and merged in PR #13 on 2026-09-05.
The print/Reformation first evidence pass was accepted and merged in PR #14 on
2026-09-08 as a bounded process-tracing packet. The
[second-cycle synthesis](research/decisions/second-cycle-synthesis.md) was
accepted by the project owner on 2026-09-14 after PR #15 review. It applies
every completion criterion and closes the second cycle without activating the
next one.
No ASF case evidence has been collected under the new protocol.

### Purpose

Test whether the first cycle's formal antinomy distinctions survive less
restrictive assumptions and can be connected to observable institutional
relations, while beginning the evidence needed to adjudicate communication-
first explanations. The cycle must preserve uncoupled, common-shock,
state-first, and production-first rivals instead of treating coupling or
topological priority as given.

### Ordered Deliverables and Dependencies

1. [x] **Decision gate — first-cycle synthesis and bounded manifesto revision.**
   Review the [first-cycle decision
   record](research/decisions/first-cycle-synthesis.md) and its dated revision
   to [manifesto section 2](MANIFESTO.md#2-antinomies-do-not-end). Acceptance
   closes the first cycle and fixes the bounded CM-05 language used by every
   later item. Tests [CM-04](research/claims.md#cm-04--cybernetic-dynamics-can-formalise-antinomies)
   and [CM-05](research/claims.md#cm-05--social-orders-can-regenerate-antagonism) only
   at the level of warranted scope; it supplies no empirical support.
2. [x] **Public essay — [“Antinomies Are Dynamical
   Systems”](posts/antinomies-are-dynamical-systems.md).** Explain the
   conceptual distinction among persistent relation, equilibrium, oscillation,
   lock-in, and collapse; report the toy model's negative and limiting findings;
   and distinguish the project's reconstruction from claims about Proudhon.
   This follows item 1 but can proceed independently of items 3 and 5. It
   addresses [CM-01](research/claims.md#cm-01--antinomies-as-mutually-dependent-relations),
   [CM-04](research/claims.md#cm-04--cybernetic-dynamics-can-formalise-antinomies),
   and [CM-05](research/claims.md#cm-05--social-orders-can-regenerate-antagonism).
3. [x] **[Two-variable model robustness
   package](models/antinomy_robustness/README.md).** Replace symmetric coupling with
   separate directional effects, compare synchronous and asynchronous updates,
   and reproduce the sweep with at least one alternative bounded response
   function. Predefine which regime distinctions must survive, report boundary
   movement and failures, and retain an uncoupled ablation. This follows item 1
   and can run independently of the essay and print case. It directly tests
   [CM-04](research/claims.md#cm-04--cybernetic-dynamics-can-formalise-antinomies).
   The [item 3 decision](research/decisions/antinomy-structural-robustness.md)
   narrows CM-04 at C1: equilibrium, lock-in, and operational collapse survive
   all 18 tested variants; period-two oscillation survives only four.
4. [x] **[One preregistered empirical
   antinomy](research/cases/asf-autonomy-coordination-preregistration.md).** Name an institution and observation
   window; define observable autonomy and coordination proxies; specify directed
   cross-effects; and compare the coupled account with uncoupled and
   common-shock rivals. Design work may begin after item 1 in parallel with the
   essay, but preregistration must be frozen before evidence collection and its
   final model-comparison rules must incorporate item 3's robustness decision.
   It tests [CM-01](research/claims.md#cm-01--antinomies-as-mutually-dependent-relations)
   and the observational adequacy of
   [CM-04](research/claims.md#cm-04--cybernetic-dynamics-can-formalise-antinomies),
   with nested decision-authority tests of
   [CM-12](research/claims.md#cm-12--decentralisation-has-generative-and-disorganising-effects)
   and [CM-13](research/claims.md#cm-13--centralisation-has-enabling-and-suppressive-effects).
   The 2026-09-04 packet fixes four ASF project–foundation relationships over
   2023–2025, event-level proxies and rival accounts, source/coding gates, and
   an exposure audit. This is a retrospective public-record study registered
   before systematic evidence extraction, not an empirical result or a
   numerical calibration of the toy model. A 2026-09-05 pre-evidence amendment
   makes the audit completable by one researcher, reduces routine-release coding
   through deterministic sampling, and fixes claim-level decisions before
   collection. The packet was accepted and merged in PR #13 on 2026-09-05;
   evidence collection is a separate subsequent work item.
5. [x] **[First print/Reformation evidence
   pass](research/cases/print-reformation-evidence-pass.md).** Freeze the jurisdiction list,
   outcome codebook, phase boundaries, and missing-data rules; build the dated
   ordinance and censorship ledger; and complete Saxony and Venice process
   traces. Decide whether the catalogs warrant a reproducible network dataset
   or only bounded descriptive comparisons. This follows item 1 and can proceed
   independently of items 2 through 4. It tests
   [CM-07](research/claims.md#cm-07--communication-topology-constrains-social-organisation),
   [CM-08](research/claims.md#cm-08--communication-topology-can-be-causally-prior),
   and [CM-09](research/claims.md#cm-09--durable-phenomena-enter-a-five-domain-circuit).

   The 2026-09-08 packet provides a frozen codebook, 19 dated observations,
   Saxony/Venice traces, a ducal-Saxony contrast, and a catalog audit. It chooses
   bounded process tracing: the bibliographic sample and complete durability
   outcomes remain incomplete, and no validated transmission graph is available.
   It strengthens institutional-selection questions and flags a chronological
   problem in a direct 1547 battle-trigger account. CM-07–CM-09 remain at C1.
   The packet was accepted and merged in PR #14 on 2026-09-08. The
   [cycle-close synthesis](research/decisions/second-cycle-synthesis.md) now
   records its consequences alongside the other accepted deliverables.

### Completion and Decision Criteria

The second cycle is complete only when all five deliverables have reviewable
artifacts and a second-cycle decision record makes the following decisions:

- retain, narrow, or reject CM-04 according to whether its regime distinctions
  survive asymmetric coupling, asynchronous updates, and an alternative
  response function under prespecified criteria;
- retain CM-05 at C1 or revise it again, without treating the recurrence of one
  modeled regime as evidence for a universal historical tendency;
- accept the empirical antinomy preregistration only if autonomy,
  coordination, reciprocal effects, uncoupled dynamics, and common shocks have
  observable and discriminating specifications fixed before evidence;
- classify the print/Reformation evidence path as a reproducible network study
  or a bounded process-tracing comparison, and record what the first evidence
  pass warrants for CM-07 through CM-09; and
- state which findings change the wider programme, which claims remain at C1,
  and the next action most likely to discriminate among surviving rivals.

Publication of the essay or execution of a model sweep alone does not complete
the cycle. Confidence may rise only when linked evidence meets the registry's
declared standard; registration of this proposal raises none.

### Accepted Close and Proposed Handoff

The [second-cycle decision record](research/decisions/second-cycle-synthesis.md)
records closure with CM-04 narrowed, CM-05 retained in its bounded form, and
CM-07–CM-09 retained at C1 under a bounded process-tracing path. No confidence
level rises. Acceptance closes this cycle, not the historical comparison, and
does not activate the next cycle.

The proposed next priority is the ASF study: first implement and freeze its
blank schemas and executable audit, then apply the registered source/cohort
gate before proceeding to evidence comparison and delayed solo recoding.
Targeted historical follow-up remains queued; neither evidence work nor a new
publication begins with this synthesis. The next cycle should receive its own
scope and decision criteria before activation.

## Third Research Cycle — Complete

**Activated:** 2026-09-16 on the owner's instruction, in the dedicated “3rd
Cycle” task. The [activation and decision plan](research/decisions/third-cycle-plan.md)
adopts the accepted ASF-first handoff. The owner approved item 1 on 2026-09-19;
[PR #16](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/16) is merged
and executable commit `18b13ff18500c33d8812459eda72ad6c11640f1a` is frozen.
The owner separately authorized item 2 on 2026-09-21. Its
[access audit](research/cases/asf-autonomy-coordination-access-audit.md) is now
accepted through [PR #17](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/17)
on 2026-09-22: G1 passes, with all 36 primary months verified for each
development list and the board, plus the additional special board meeting.
Source bytes and exposure are retained. The owner subsequently authorized
item 3 on 2026-09-22; the
[first-pass working record](research/cases/asf-autonomy-coordination-first-pass.md)
contains its initial, explicitly incomplete screening checkpoint. The owner
approved that checkpoint through
[PR #18](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/18), merged
on 2026-09-23. This acceptance does not complete item 3 or begin the washout.

The ordered deliverables are the executable audit and its pre-evidence freeze;
the source/cohort access gate; the complete registered first pass and lock;
delayed blinded recoding and all-horizon decisions; and a cycle synthesis.
Each item retains its own branch and PR. Evidence work starts only after the
tooling is reviewed and frozen and the evidence item is separately authorized.

The [tooling implementation record](research/cases/asf-autonomy-coordination-tooling.md)
records the accepted audit supplement, execution conventions, and review fixes.
Items 1–4 are accepted and merged, including the complete first-pass lock
through [PR #19](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/19)
and the [registered G2 stop](research/cases/asf-autonomy-coordination-audit.md)
through [PR #20](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/20),
merged on 2026-11-10. Access and executable integrity pass; identifiability
fails at all horizons; G3 and causal comparisons are not reached. All claims
remain C1, with CM-04's observational mapping narrowed for this design.

The [item 5 synthesis](research/decisions/third-cycle-synthesis.md) was accepted
through [PR #21](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/21),
merged on 2026-11-10, closing the third cycle through the registered G2 stop.
All five deliverables are accepted. Coding stability and causal comparisons
remain unreached; cycle closure supplies no new evidence or confidence increase.

## Fourth Research Cycle — Complete

The owner authorized formal closure on 2026-12-07. The
[synthesis and decision record](research/decisions/fourth-cycle-synthesis.md)
records the outcome and prioritized handoff.

The owner approved the [fourth-cycle plan](research/decisions/fourth-cycle-plan.md)
through [PR #22](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/22)
and authorized item 1 on 2026-11-29. The revised cycle calls for ten
source-checked blog drafts. The first two come from the existing publication
sequence. The remaining essays develop topics from the Mutualism conversations,
including the new companion on the Symmetrical Macroeconomic Constitution.

1. **[“Marx against the Philosophy of Misery”](posts/marx-against-the-philosophy-of-misery.md)**
   — accepted as a repository draft on 2026-11-29 through
   [PR #23](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/23).
   Both Validate runs passed on reviewed head
   `f5ff5e04ec715642006083836d1543cce5e25ec2` before merge
   `27fb0066c49f4fe0d9246849f0d7934ed41e123a`. The
   [source record and R1 groundwork](research/decisions/marx-proudhon-source-record.md)
   accompany the draft. [Published on 2026-11-29](https://antinomiaimediata.wordpress.com/2026/11/29/marx-against-the-philosophy-of-misery/).
2. **[“the base has a topology”](posts/the-base-has-a-topology.md)** —
   accepted on 2026-11-29 through
   [PR #24](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/24), with a
   [source record](research/decisions/topology-source-record.md) and
   [R2 research brief](research/decisions/communication-topology-observability-brief.md).
   [Published on 2026-11-30](https://antinomiaimediata.wordpress.com/2026/11/30/the-base-has-a-topology/).
3. **[“Uber, financialization, and premature deindustrialization”](posts/uber-financialization-and-premature-deindustrialization.md)** —
   accepted on 2026-11-30 through [PR #26](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/26),
   with a [source record and R3 brief](research/decisions/uber-platform-labor-source-record.md).
   [WordPress confirmed the original post](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/46404679039)
   is scheduled for 2026-12-01 at 12:00 CET.
4. **[“temporal sovereignty”](posts/temporal-sovereignty.md)** —
   accepted on 2026-11-30 through [PR #28](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/28), with a
   [source record and R4 brief](research/decisions/temporal-sovereignty-source-record.md).
   [WordPress confirmed publication is scheduled](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/46414139622)
   for 2026-12-02 at 12:00 CET.
5. **[“what would a revolution look like now?”](posts/what-would-a-revolution-look-like-now.md)** —
   accepted on 2026-12-01 through [PR #29](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/29), with a
   [source record and historical R4 extension](research/decisions/revolution-institutional-change-source-record.md).
   [WordPress confirmed publication is scheduled](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/46602075341)
   for 2026-12-03 at 12:00 CET.
6. **[“the real limits of public spending”](posts/the-real-limits-of-public-spending.md)** —
   accepted on 2026-12-01 through [PR #30](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/30), with a
   [source record and initial R5 brief](research/decisions/fiscal-productive-sustainability-source-record.md).
   [WordPress confirmed publication is scheduled](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/46700620010)
   for 2026-12-04 at 12:00 CET.
7. **[“Brazil needs railroads before it needs a primary surplus”](posts/what-would-trigger-a-fiscal-adjustment-in-brazil.md)** —
   accepted on 2026-12-05 through [PR #31](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/31),
   opposing the November adjustment and the 2023 fiscal framework, with a
   [source record and R5 extension](research/decisions/brazil-fiscal-adjustment-source-record.md).
   The [merge-triggered WordPress job](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/47453955024)
   verified the approved revision and confirmed the scheduled publication
   for 2026-12-06 at 12:00 CET.
   The companion, **[“The Symmetrical Macroeconomic Constitution for Brazil”](posts/the-symmetrical-macroeconomic-constitution-for-brazil.md)**,
   was accepted on 2026-12-06 through [PR #32](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/32),
   with a
   [worked budget and R5 extension](research/decisions/symmetrical-macroeconomic-constitution-source-record.md).
   The [merge-triggered WordPress job](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/47628665380)
   verified the approved revision and confirmed the scheduled publication
   for 2026-12-07 at 12:00 CET.
   The [topic map](research/decisions/fourth-cycle-plan.md#macroeconomic-constitution-topic-map)
   assigns the remaining discussions across the essays.
8. **[“industrial policy that can learn from failure”](posts/industrial-policy-that-can-learn-from-failure.md)** —
   accepted on 2026-12-06 through [PR #33](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/33),
   with an [R6 brief on usable capacity and delivery](research/decisions/adaptive-industrial-policy-source-record.md).
   The approved [commissioning correction in PR #34](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/34)
   updated the same scheduled post. The [WordPress job](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/47675557857)
   verified the corrected revision and confirmed publication is scheduled
   for 2026-12-08 at 12:00 CET.
9. **[“can Europe replace the infrastructure it uses up?”](posts/can-europe-replace-the-infrastructure-it-uses-up.md)** —
   accepted on 2026-12-06 through [PR #35](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/35).
   Applies the Symmetrical Macroeconomic Constitution to the euro
   area's monetary and fiscal split, with an
   [R7 brief on rail renewal and long-term financing](research/decisions/eurozone-material-reproduction-source-record.md).
   The [WordPress job](https://github.com/cyborg-nomade/cybernetic-mutualism/actions/runs/47682130794)
   verified the approved revision and confirmed publication is scheduled
   for 2026-12-09 at 12:00 CET.
10. **[Economic simulator research brief](research/decisions/economic-simulator-source-record.md)** —
    the owner withdrew the standalone essay on 2026-12-06 and retained
    the research in [PR #36](https://github.com/cyborg-nomade/cybernetic-mutualism/pull/36).
    The [redevelopment and publication handoff](research/decisions/economic-simulator-source-record.md#redevelopment-and-publication)
    starts with an executable baseline and ends with a reviewable results
    release and public account of the verified findings.

Research design is the other Cycle 4 deliverable. The essays feed project
briefs that identify questions, rivals, candidate sources, and first tests.
Item 10 was the last planned item. All ten essays were accepted.
The [closing handoff](research/decisions/fourth-cycle-synthesis.md#research-handoff)
preserves the seven research briefs for the cycle after the blog relaunch.
The R2 observability brief is writing and design. Formal preregistration,
any necessary capture code, and intake through the feasibility decision are
separate later-cycle items, alongside model reproduction and new empirical
comparisons. Owner approval of an essay PR authorizes publication of its
reviewed text under the [publishing runbook](docs/PUBLISHING.md).

## Fifth Cycle — In Progress

The [Cycle 5 plan](research/decisions/fifth-cycle-plan.md) begins with a
sync of the Mutualism project chats and focuses on the Antinomia Imediata
relaunch, tentatively set for January 1, 2027. The manifesto opens the
new bilingual blog. A fresh repost closes WordPress and links readers to
the new site. Essays published after the original manifesto are republished
in the new blog's reading order and withdrawn from WordPress at launch. The
relaunch also covers the fixed pages, social distribution, the full
manifesto reading path, and newly synced essays. The original manifesto
and earlier posts stay on WordPress. After the approved inventory and
design, the next item verifies hosting and rehearses the social triggers.
Editorial batches resume after those checks.
The [Cycle 4 handoff](research/decisions/fourth-cycle-synthesis.md#research-handoff)
preserves research execution for the following cycle.
