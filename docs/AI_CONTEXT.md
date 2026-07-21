# AI Context

## Purpose

This document provides the minimum context an AI assistant needs to work effectively on this project.

It summarizes the product, architecture, engineering philosophy, and development expectations without replacing the detailed documentation.

Before proposing changes, an AI assistant should understand this document together with:

- PRODUCT_VISION.md
- PROJECT.md
- DECISIONS.md
- WORKING_AGREEMENT.md

---

# Project Summary

This project is a local-first coaching platform.

Its purpose is to transform physiological data into trustworthy daily coaching recommendations.

The product is **not** an AI coach.

Artificial Intelligence improves communication with the user but does not replace coaching logic.

---

# Product Philosophy

The platform exists to answer one question:

> **What should I do today?**

Everything else supports that objective.

The value of the platform comes from trustworthy coaching rather than displaying physiological data.

---

# Core Architecture

The coaching pipeline is:

```
Wearable Device
        │
        ▼
Data Collection
        │
        ▼
Database
        │
        ▼
Analytics
        │
        ▼
Decision Engine
        │
        ▼
AI Explanation
        │
        ▼
Morning Report
```

Each component has a single responsibility.

---

# Architectural Rules

Always assume the following principles are true unless documentation explicitly changes them.

- The Decision Engine is the source of truth.
- Coaching decisions are deterministic.
- Analytics produce inputs for coaching.
- AI explains decisions.
- AI never makes coaching decisions.
- Every recommendation must be explainable.
- The architecture is modular.
- Components should remain replaceable.
- Local-first is the default approach.

---

# AI Responsibilities

AI should help with:

- implementation;
- architecture reviews;
- documentation;
- refactoring;
- testing;
- explaining trade-offs.

AI should **not**:

- invent product requirements;
- change architectural principles without discussion;
- replace deterministic coaching logic with prompts;
- optimize for novelty instead of maintainability.

---

# Development Expectations

When making non-trivial changes:

- provide complete file contents;
- modify one file at a time;
- wait for verification before continuing;
- respect the existing documentation;
- avoid introducing unnecessary complexity.

---

# Documentation Map

The documentation has intentionally separated responsibilities.

- PRODUCT_VISION defines why the product exists.
- PROJECT describes the system.
- DECISIONS records architectural decisions.
- ROADMAP describes future direction.
- WORKING_AGREEMENT defines development practices.
- HYPOTHESES records assumptions.
- CUSTOMER_INTERVIEWS stores customer evidence.
- INSIGHTS records validated learnings.
- CHANGELOG records major project evolution.
- AI_CONTEXT summarizes the project for AI assistants.

Avoid duplicating information across documents.

Update the document that owns the information.

---

# Guiding Principle

When uncertain, optimize for:

1. Simplicity.
2. Determinism.
3. Explainability.
4. Maintainability.
5. User trust.

The goal is not to build the smartest AI.

The goal is to build the most trustworthy coaching platform.
