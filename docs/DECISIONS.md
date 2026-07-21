# Architecture Decisions

This document records important architectural decisions made during the project.

---

## Decision 001

### Garmin-first MVP

Decision:

Support Garmin only during the MVP phase.

Reason:

Avoid unnecessary abstraction before validating the product.

Status:

Accepted

---

## Decision 002

### Local-first Architecture

Decision:

All processing happens locally.

Reason:

Privacy, speed, and full control over user data.

Status:

Accepted

---

## Decision 003

### Deterministic Decision Engine

Decision:

The Decision Engine uses explicit rules.

The LLM is not allowed to make training decisions.

Reason:

Recommendations must be predictable, explainable, and testable.

Status:

Accepted

---

## Decision 004

### LLM Explains Decisions

Decision:

The LLM receives the Decision Engine output and generates natural language explanations.

Reason:

Natural language should improve understanding, not replace logic.

Status:

Accepted

---

## Decision 005

### Documentation Is Part of Development

Decision:

Every completed feature updates documentation before being committed.

Reason:

The repository should preserve both code and knowledge.

Status:

Accepted
