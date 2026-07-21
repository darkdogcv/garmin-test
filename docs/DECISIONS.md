# Architectural Decisions

## Purpose

This document records the architectural decisions that define how the coaching platform is designed.

Unlike implementation details, these decisions are expected to remain stable over time. Technologies, programming languages, databases, AI providers, and integrations may change, but the principles described here should continue to guide the evolution of the platform.

---

## AD-001 — The Product Is a Coaching Platform

The project is a coaching platform, not an AI application.

Its primary responsibility is to transform physiological data into trustworthy daily coaching recommendations.

Artificial Intelligence is one component of the platform, not its foundation.

Every architectural decision should strengthen the coaching platform rather than increase dependence on AI.

---

## AD-002 — The Decision Engine Is the Core of the System

The Decision Engine is the heart of the platform.

Every coaching recommendation originates from the Decision Engine.

No other component is allowed to generate, modify, or override coaching decisions.

This guarantees consistency, reproducibility, and user trust.

---

## AD-003 — Decisions Must Be Deterministic

Coaching decisions are deterministic.

Given identical input data and identical rules, the platform must always produce identical recommendations.

Deterministic behavior enables:

- testing;
- debugging;
- reproducibility;
- explainability;
- confidence in the coaching process.

Randomness must never influence coaching decisions.

---

## AD-004 — Analytics Precede Decisions

Raw physiological data is not suitable for coaching decisions.

The platform first transforms raw measurements into meaningful analytics.

Examples include:

- Recovery Score
- Heart Rate Variability trends
- Resting Heart Rate trends
- Sleep quality
- Training Load
- Acute and chronic fatigue indicators

The Decision Engine operates on analytics rather than raw sensor data.

This separation allows analytics to evolve independently from coaching logic.

---

## AD-005 — AI Is an Explanation Layer

Artificial Intelligence exists to explain decisions, not to make them.

The LLM receives structured outputs produced by the Decision Engine and converts them into clear, human-readable explanations.

The LLM never:

- evaluates physiological data;
- creates coaching logic;
- changes recommendations;
- replaces deterministic rules.

Removing the LLM should never change the coaching recommendation itself.

Only the explanation should disappear.

---

## AD-006 — Explainability Is Mandatory

Every recommendation must be explainable.

The platform should always be able to answer:

- What happened?
- Why was this recommendation produced?
- Which metrics influenced the decision?
- Which rules were applied?

If a recommendation cannot be explained, the architecture should be reconsidered.

Explainability is considered a functional requirement rather than an optional feature.

---

## AD-007 — Local-First by Default

User data belongs to the user.

Collection, storage, analytics, and decision making should work locally whenever practical.

Cloud services may extend the platform but should never become mandatory for its core functionality.

Local-first architecture improves privacy, ownership, portability, and long-term reliability.

---

## AD-008 — Separation of Responsibilities

Each component has one responsibility.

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

Responsibilities must not overlap.

Each component communicates through structured interfaces.

This architecture allows components to evolve independently.

---

## AD-009 — Components Must Be Replaceable

No component should depend on a specific technology.

Examples:

- Garmin is an implementation of data collection.
- PostgreSQL is an implementation of storage.
- OpenAI (or any LLM provider) is an implementation of the explanation layer.

Replacing one implementation should require minimal changes to the rest of the system.

Architecture should depend on interfaces, not vendors.

---

## AD-010 — Rules Are First-Class Assets

Coaching rules are part of the product.

They should be:

- explicit;
- versioned;
- testable;
- reviewable;
- independent from AI prompts.

Improving coaching quality should primarily happen by improving analytics and decision rules.

---

## AD-011 — Incremental Evolution

The platform should evolve through small, validated improvements.

Each milestone should produce a working system.

Architecture should grow through extension rather than repeated rewrites.

Long-term maintainability is preferred over short-term optimization.

---

## AD-012 — Trust Is More Important Than Intelligence

The primary objective of the platform is not to appear intelligent.

Its objective is to become trustworthy.

Users should trust recommendations because they are:

- consistent;
- explainable;
- evidence-based;
- reproducible.

More sophisticated AI should never reduce transparency.

Whenever there is a conflict between intelligence and trust, trust takes priority.
