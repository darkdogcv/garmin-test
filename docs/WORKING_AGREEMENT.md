# Working Agreement

## Purpose

This document defines how the project is developed.

Its goal is to ensure consistency, maintainability, and high-quality collaboration between human and AI contributors.

The working agreement is intended to remain stable and should only change when the development process itself evolves.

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

Large, multi-purpose commits should be avoided.

---

## One Logical Change Per Commit

Each Git commit should represent one logical improvement.

Examples include:

- implementing a feature;
- fixing a bug;
- refactoring a component;
- improving documentation.

Commits should not mix unrelated changes.

---

## Documentation Is Part of the Product

Documentation is treated as source code.

Architectural decisions, product vision, and development practices should be documented as they evolve.

Documentation should explain intent rather than implementation details.

---

## Stability Before Optimization

Correctness and clarity take priority over optimization.

Performance improvements should never reduce readability or maintainability without clear justification.

---

## Deterministic Development

Development should preserve the deterministic nature of the platform.

Features that introduce unpredictable behavior into coaching decisions should be rejected.

---

## AI Collaboration

AI is a development assistant.

Its responsibilities include:

- generating implementation proposals;
- reviewing architecture;
- improving documentation;
- explaining design trade-offs;
- assisting with testing and refactoring.

Architectural ownership remains with the project.

---

# Development Workflow

Every completed task follows this order:

1. Implement.
2. Test or verify.
3. Update documentation if required.
4. Commit to Git.

Never skip verification.

Repeat this process for every logical change.

---

# File Editing

For non-trivial modifications:

- always provide complete file contents;
- modify one file at a time;
- verify the result before continuing;
- avoid partial implementations.

Small changes may be shown as minimal diffs when appropriate.

---

# Collaboration Workflow

The default collaboration workflow is:

## Step 1

Open or create the target file.

```bash
nano filename
```

## Step 2

Replace the file with the complete contents.

## Step 3

Save the file.

- Ctrl+O
- Enter
- Ctrl+X

## Step 4

Verify the result.

Examples:

```bash
cat filename
```

or

```bash
python -m app.coach
```

## Step 5

Share the verification output.

Do not continue until verification succeeds.

---

# Documentation Workflow

Documentation follows the same discipline as code.

Each document should:

- have one clear purpose;
- avoid overlapping responsibilities;
- remain technology-independent whenever possible;
- be reviewed before approval.

Once approved, a document should only change when its subject changes.

Style improvements alone are not sufficient reason to rewrite approved documentation.

---

# Communication

Communication should be simple and precise.

Default expectations:

- one file at a time;
- one logical task at a time;
- avoid ambiguous editing instructions;
- when in doubt, replace the entire file.

---

# Long-Term Goal

The project should evolve into a maintainable coaching platform with:

- predictable architecture;
- deterministic behavior;
- comprehensive documentation;
- well-defined development practices;
- high confidence in every release.
