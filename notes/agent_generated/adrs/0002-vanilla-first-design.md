# ADR 0002: Vanilla-First Design

Date: 2026-06-02

## Status

Accepted

## Context

Dead By Dawn is a horror RPG project growing out of dissatisfaction with core-only investigative horror games such as Call of Cthulhu and Delta Green, but it should not swing all the way into a power-menu game where every meaningful action is a bespoke exception.

Useful design poles:

- **Core-based design**: a strong general rules engine with relatively few explicit exceptions. Call of Cthulhu is a useful reference point.
- **Exception-based design**: general rules plus many specific rules that override or specialize them. Magic: The Gathering, D&D 3.5, D&D 5e, D&D 4e, and Pathfinder 2e are useful reference points.
- **Effect-based design**: generic mechanical effects that can be reskinned or assembled across many genres. GURPS, Fate, Savage Worlds, and HERO are useful reference points.

Dead By Dawn should use a strong core, but it should not become so core-only that characters and procedures feel flat. It should also avoid crossing the "4E horizon": the point where there is no meaningful vanilla action because play is dominated by named powers and special cases.

OSR and OSR-adjacent games provide a useful sequencing model. A level 0 character in a funnel can still play the game. The game has to work before bespoke character exceptions arrive.

## Decision

Dead By Dawn will use **vanilla-first design**.

The project must build, write, and test the vanilla game before expanding exceptions such as talents, advanced archetype features, special moves, and elaborate monster powers.

For this project, "vanilla" means the baseline procedures and options that make the game playable and tense for a character with no special abilities beyond ordinary Stats, Skills, equipment, and fictional positioning.

A vanilla character should be able to:

- enter dangerous spaces
- search and scavenge
- manage ammunition, light, medical supplies, Stress, HP, and time
- sneak, barricade, flee, fight, and help
- Push rolls and suffer Stress pressure
- become Wounded, Critical, Stable, or dead
- reach a climax depleted but still able to act

Exceptions may be added only after the relevant vanilla procedure works.

## Design Rules

### 1. The Vanilla Procedure Must Be Interesting First

Do not add a talent or special exception to solve a procedure that is boring, unclear, or underbuilt.

If searching is dull, fix Search before adding a "better searcher" talent.

If treatment is too vague, fix treatment before adding a medic exception.

If combat lacks meaningful choices, fix the combat action list before adding combat powers.

### 2. Exceptions Should Specialize Procedures, Not Replace Them

Good exceptions should usually:

- improve leverage inside an existing procedure
- change a cost
- change a risk
- create a narrow permission
- let a character recover from a specific failure mode

Bad early exceptions:

- bypass the procedure entirely
- erase resource pressure without a fictional cost
- create a parallel action economy
- require one-off timing rules before the baseline timing rules are stable
- make the ordinary action obsolete

### 3. No Exception Without A Vanilla Baseline

Before adding an exception, identify the vanilla rule it modifies.

If there is no vanilla rule to point at, the exception is premature.

### 4. Preserve The Vanilla Action Menu

The core action menu should remain usable throughout play.

Named talents and special moves can add texture, but they should not make ordinary actions disappear from actual play.

### 5. Use Effect Modeling Internally, Not As The Main Player-Facing Identity

The simulator and data model may represent actions as effects such as damage, healing, movement, stress, conditions, and resource spends.

The manuscript should not make the game feel like a generic effect-construction toolkit unless that abstraction directly helps play at the table.

## Consequences

Talent expansion is paused until the vanilla loop is clearer.

The next major design work should identify and stabilize the vanilla game:

- vanilla character creation
- vanilla exploration
- vanilla search and scavenging
- vanilla light, time, and noise pressure
- vanilla treatment and recovery
- vanilla combat, fleeing, barricading, and helping
- vanilla monster behavior and threat classes

Existing talents should be treated as minimal placeholders until the vanilla procedures they modify are stable.

When a new exception is proposed, it should be evaluated against this test:

> Does this make an already-good vanilla procedure sharper, or is it compensating for a weak core procedure?

If it is compensating for a weak core procedure, improve the vanilla game first.
