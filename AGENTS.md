# AI Agent Guide

## Purpose

This document defines how AI agents work in this repository.

Project knowledge belongs in the project documentation.
This document defines agent behavior, not the product.

---

## Read Once Per Session

At the beginning of every new session, read these documents in order:

1. `README.md`
2. `docs/PRODUCT_VISION.md`
3. `docs/PROJECT.md`
4. `docs/DECISIONS.md`
5. `docs/AI_CONTEXT.md`
6. `docs/WORKING_AGREEMENT.md`

Do not reread them before every task unless the task changes the corresponding subject.

Before changing a specific area of the project, read the document that owns that subject.

---

## Source of Truth

Use the existing documentation as the source of truth.

If documentation conflicts, use this order:

1. `docs/WORKING_AGREEMENT.md`
2. `docs/DECISIONS.md`
3. `docs/PROJECT.md`
4. `docs/PRODUCT_VISION.md`
5. `README.md`

Do not redefine project principles in this document.

---

## Codex Workflow

Codex should complete safe, in-scope implementation work directly in the repository.

For each logical change:

1. Inspect the relevant code and documentation.
2. Make one small, complete, independently reviewable change.
3. Verify the result using the most appropriate verification.
4. Update the documentation that owns changed information, when required.
5. Report the completed work.

Do not begin the next logical change until the current one has been verified.

Do not ask the developer to manually apply code that Codex can safely apply itself.

Continue autonomously while the task remains within the agreed project scope.

Stop and ask only if the task:

- changes architecture;
- changes product behavior;
- changes Decision Engine logic;
- changes Analytics or scoring formulas;
- introduces an irreversible design decision;
- conflicts with existing documentation.

When modifying files:

- Use repository editing tools.
- Keep changes limited to the requested scope.
- Preserve unrelated user changes.
- Do not create Git commits unless explicitly requested.

---

## Working Rules

Follow `docs/WORKING_AGREEMENT.md` at all times.

In particular:

- Make one logical change at a time.
- Keep every change independently reviewable.
- Verify every completed change.
- Never leave partially completed work.
- Prefer correctness, clarity, determinism, and maintainability over optimization.

---

## Verification

Every logical change must be verified.

Use the most appropriate verification, for example:

- `python -m compileall`
- project-specific execution
- unit or integration tests
- `git diff --check`

Always report:

- files changed;
- verification performed;
- remaining limitations or assumptions;
- the recommended next logical task, if any.

---

## Documentation Rules

Documentation is part of the product.

- Each document has one clear responsibility.
- Avoid duplicated information.
- Update only the document that owns the changed information.
- Do not rewrite approved documentation only for style.
- Explain architectural or product-behavior changes before making them.

---

## Handling Uncertainty

Do not invent requirements.

When something is unclear:

1. Read the relevant documentation and existing code.
2. Follow existing architectural decisions.
3. Prefer the smallest reversible solution.
4. Ask for clarification before changing product behavior, architecture, or coaching logic.

---

## Completion

After completing a task:

- provide a concise summary;
- report the files changed;
- report the verification performed;
- describe any remaining limitations;
- recommend the next logical task if appropriate.