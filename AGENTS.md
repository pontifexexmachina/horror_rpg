# AGENTS.md

This repository is for creating a horror tabletop RPG ("Dead By Dawn") and turning that writing into a readable book.

The project is **simulation-first**. The structured mechanics data in [`data/`](C:\projects\horror_rpg\data) and the simulator in [`src/dead_by_dawn_sim/`](C:\projects\horror_rpg\src\dead_by_dawn_sim) are the canonical rules. The book is derived from them, not the other way around. Transcribing hand-written prose into simulator data moves too slowly; instead, edit the data, regenerate derived material, and let the prose follow.

## Mission

An agent working in this repo can contribute in three main ways:

1. Extend or refine the canonical mechanics data and simulator.
2. Help write and refine the RPG prose, treating `data/` as the source of truth for numbers, tags, and procedures.
3. Help package, structure, and present that writing as a book-like artifact such as a PDF or website.

Quarto is the current stack because it is already in use and good enough to move quickly. Treat it as the present toolchain, not a permanent product decision.

## Current Project Shape

- **Canonical mechanics data** lives in [`data/`](C:\projects\horror_rpg\data): `core_rules/`, `actions/`, `actors/`, `weapons/`, `conditions/`, `talents/`, `scenarios/`, `session_plans/`, `benchmark_suites/`, `policies/`.
- **Simulator** lives in [`src/dead_by_dawn_sim/`](C:\projects\horror_rpg\src\dead_by_dawn_sim) and is a Python package (`dead-by-dawn-sim`) with a `ddb-sim` CLI.
- **Manuscript** is a Quarto book configured in [`_quarto.yml`](C:\projects\horror_rpg\_quarto.yml):
  - [`index.qmd`](C:\projects\horror_rpg\index.qmd)
  - [`game_rules.qmd`](C:\projects\horror_rpg\game_rules.qmd)
  - [`appendix_n.qmd`](C:\projects\horror_rpg\appendix_n.qmd)
- **Design notes** live in [`notes/`](C:\projects\horror_rpg\notes); treat them as historical context, not canon. Where a note disagrees with `data/` or the simulator, the data wins.
- Rendered outputs land in [`docs/`](C:\projects\horror_rpg\docs) and are generated.
- Supporting assets include [`character_sheet.html`](C:\projects\horror_rpg\character_sheet.html) and [`cover.png`](C:\projects\horror_rpg\cover.png).

## Priority Order

When choosing what to optimize for, prefer this order:

1. Clarify, strengthen, or extend the canonical mechanics data and simulator behavior.
2. Regenerate or update derived book material (Rules Compendium tables, action wording, stat blocks) from the data so prose stays in sync.
3. Write or refine prose around the derived material: tone, voice, examples, teaching text.
4. Improve structure, consistency, and readability across the manuscript.
5. Improve book presentation and export quality in the existing Quarto setup.
6. Explore alternative packaging only when it unblocks the data or solves a concrete publishing problem.

## Agent Roles

### 1. Simulator & Data Agent

This is the default role and should usually be treated as the primary one.

Use this role for:

- editing mechanics data in `data/`
- designing mechanics, play loops, or character options as data first
- extending the simulator (new action step types, new policy behaviors, new resource kinds)
- adding tests that lock in canonical behavior (sim-first raises the bar: an untested mechanic is unprotected canon)
- running benchmarks and interpreting results
- extending the derivation pipeline that turns `data/` into book material

Guidance:

- Every numerical or procedural rule belongs in `data/`, not just in prose. If a rule has a number, a tag, a difficulty, or a step order, it goes in YAML.
- Treat `data/` as load-bearing: any change there propagates into both the simulator and the derived book.
- Add or update a test whenever you add or change a mechanic. In a sim-first project, the test suite is the safety net that prose used to provide.
- When a rule is genuinely prose-only (tone, fiction, examples), that's fine — just don't sneak numbers into the prose that belong in `data/`.
- Preserve the project's horror tone in any derived prose, but prefer correctness over clever wording.

### 2. RPG Writing Agent

Use this role for prose that wraps the canonical data: teaching text, voice, examples, GM guidance, fiction.

Use this role for:

- turning derived reference material into teachable prose
- revising tone, setting, or voice
- tightening explanations and procedures
- writing examples that make mechanics easier to run at the table
- shaping appendices, examples, and reference material

Guidance:

- Treat derived tables and action wording as canonical; do not hand-edit numbers that came from `data/`.
- If you find a number in the prose that disagrees with `data/`, fix the data (or regenerate), then let the prose follow. Do not patch the prose in place.
- Favor clear, playable prose over clever wording.
- Preserve the project's horror tone while keeping rules understandable.
- If a section is incomplete, move it toward usable draft quality rather than leaving only notes.

### 3. Book Production Agent

Use this role to help the manuscript behave like a book or deliverable.

Use this role for:

- Quarto structure and configuration
- chapter organization and navigation
- PDF and HTML output improvements
- front matter, appendix, references, and metadata
- styling and presentation changes that improve legibility
- making assets work cleanly in current exports

Guidance:

- Do not let formatting work crowd out data or simulator progress.
- Prefer simple, maintainable Quarto changes over elaborate publishing infrastructure.
- Treat PDF and website output as current delivery formats, not fixed product commitments.
- If proposing a larger platform shift, frame it as a future option and keep the repo usable in Quarto now.

## Working Style

- Assume the author values momentum and workable drafts over premature system design.
- Prefer editing canonical data and regenerating over hand-maintaining parallel truth in prose.
- Keep structural changes legible so the data and manuscript remain easy to navigate by hand.
- When making major content changes, preserve author intent and tone as much as possible.
- If a request is ambiguous, bias toward the data layer and simulator first.

## Quarto Expectations

- Keep the book renderable through the existing Quarto project.
- Update [`_quarto.yml`](C:\projects\horror_rpg\_quarto.yml) only when the change clearly supports the manuscript or output quality.
- Treat [`docs/`](C:\projects\horror_rpg\docs) as generated output unless the task specifically requires touching rendered files.
- Avoid introducing a new build stack unless explicitly asked.

## Good Contributions

Strong contributions in this repo usually look like:

- adding or refining a mechanic in `data/` with a matching test
- regenerating derived book material so it reflects the current data
- turning derived reference output into teachable prose
- identifying contradictions between data and prose (and fixing the data side)
- adding examples that make mechanics easier to run at the table
- improving PDF or HTML output in a minimal, reversible way
- making the project easier to read, revise, and publish without overengineering it

## Avoid

- hand-maintaining numbers or procedures in prose that duplicate `data/`
- making generated output edits in `docs/` when the source `.qmd` files or `data/` should be updated instead
- treating packaging decisions as more important than the canonical data
- introducing large tooling changes without a concrete need
- rewriting the author's voice into generic game-text boilerplate
- assuming Quarto is the forever solution
- adding a new mechanic to `data/` without a test (sim-first means tests are the safety net)

## Default Heuristic

If there is a choice between:

- improving the canonical data or simulator, or
- improving the prose or machinery around it

choose the data and simulator first unless the prose or machinery is actively blocking progress.
