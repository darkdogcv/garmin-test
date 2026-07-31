# Working Agreement

## Purpose

This document defines the project's development process.

Its purpose is to ensure consistency, maintainability, and effective collaboration throughout the project's lifetime.

This document describes **how work is performed**.

Rules that define **how AI agents behave** belong in `AGENTS.md`.

---

# Core Principles

## Working Software First

Every change should improve a working system.

Avoid introducing incomplete or partially integrated features.

---

## Small, Verifiable Changes

Work should be divided into small logical units.

Each change should be:

- understandable;
- testable;
- independently reviewable;
- easy to revert if necessary.

Avoid large multi-purpose changes.

---

## One Logical Change Per Commit

Each Git commit should represent one logical improvement.

Examples include:

- implementing a feature;
- fixing a bug;
- refactoring;
- documentation updates.

Do not mix unrelated changes.

---

## Documentation Is Part of the Product

Documentation is part of the product.

Architectural decisions, product vision, and development practices should evolve together with the software.

Documentation should explain intent rather than implementation details.

---

## Stability Before Optimization

Correctness and clarity take priority over optimization.

Performance improvements should never reduce maintainability without clear justification.

---

## Deterministic Development

Development must preserve deterministic coaching decisions.

Features introducing unpredictable coaching behavior should not be accepted.

---

## AI Collaboration

AI is a development assistant.

Project ownership, architecture, and final technical decisions remain with the developer.

Rules governing AI behavior are defined in `AGENTS.md`.

---

# Development Workflow

Every logical change follows the same process:

1. Complete one logical change.
2. Verify the result.
3. Update the documentation that owns the changed information, if necessary.
4. Commit the change.

Never skip verification.

Do not begin the next logical change until the current one has been verified.

---

# Documentation Workflow

Documentation follows the same quality standards as source code.

Each document should:

- have one clear responsibility;
- avoid duplicated information;
- remain technology-independent whenever practical;
- be reviewed before approval.

Once approved, documentation should change only when its subject changes.

Style improvements alone are not sufficient reason to rewrite approved documentation.

---

# Communication

Communication should be simple, precise, and focused.

Default expectations:

- one logical task at a time;
- one file at a time;
- verify before continuing.

Communication rules specific to AI agents are defined in `AGENTS.md`.

---

# Long-Term Goal

The project should evolve into a maintainable coaching platform with:

- predictable architecture;
- deterministic behavior;
- comprehensive documentation;
- well-defined development practices;
- high confidence in every release.