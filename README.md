# Garmin AI Coach

A local-first AI running coach that analyzes Garmin data and provides personalized daily recommendations.

---

## Vision

Build an AI coach that answers one simple question every morning:

> **What should I do today, and why?**

The system combines Garmin metrics, deterministic analytics, and AI-generated explanations to produce a short, actionable morning report.

---

## Current Status

Current stage: **Garmin MVP**

The first goal is to build a complete end-to-end Garmin pipeline before adding support for other devices.

---

## Core Principles

- Local-first
- Garmin-first
- Deterministic decision engine
- AI explains decisions, it does not make them
- Small iterative development
- Documentation is part of the project

---

## Architecture

```
Garmin
    ↓
Collector
    ↓
PostgreSQL
    ↓
Analytics
    ↓
Decision Engine
    ↓
LLM
    ↓
Morning Report
```

---

## Repository Structure

```
analytics/      Metrics and scoring
docs/           Project documentation
```

---

## Documentation

The main entry point for project documentation is:

```
docs/AI_CONTEXT.md
```

---

## Development Workflow

Every completed task includes:

- Working code
- Verification
- Documentation update
- Git commit
