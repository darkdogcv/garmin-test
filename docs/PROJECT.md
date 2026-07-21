# Project

## Overview

Garmin AI Coach is a local-first AI coaching system for runners.

The goal is not to build another dashboard, but to build an assistant that can analyze Garmin data and provide one useful recommendation every morning.

The project is intentionally developed in small, validated steps.

Current focus is delivering a complete Garmin MVP before adding new features or supporting additional devices.

---

## Current Architecture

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

## Components

### Collector

Responsible for importing Garmin data.

Current responsibility:

- Read Garmin exports
- Parse activities
- Save data into PostgreSQL

---

### Database

PostgreSQL is the single source of truth.

Current main table:

- daily_summary

Additional tables will be added only when required.

---

### Analytics

Analytics transforms raw Garmin data into useful metrics.

Examples:

- Recovery Score
- Training Load
- Sleep Quality
- HRV trends
- Resting HR trends

Analytics produces numbers only.

It never generates recommendations.

---

### Decision Engine

The Decision Engine converts analytics into decisions.

Examples:

- Train hard
- Easy run
- Rest day
- Cross training

Rules are deterministic.

No LLM is involved.

---

### LLM

The language model explains decisions.

Example:

Instead of

> Recovery Score = 81

it produces

> Recovery looks good today. Your HRV recovered overnight and yesterday's load was moderate. A quality workout is appropriate.

The LLM never decides.

It only explains.

---

### Morning Report

The Morning Report is the first user-facing feature.

Target output:

- Today's recommendation
- Recovery explanation
- Training suggestion
- Confidence
- Optional motivational summary

---

## Current MVP Scope

Supported devices:

- Garmin only

Future integrations are intentionally postponed until the Garmin pipeline is complete.

---

## Development Principles

- Build small increments
- Verify every change
- Keep architecture simple
- Prefer deterministic logic
- AI explains, not decides
- Documentation evolves together with code

---

## Success Criteria

The MVP is complete when the developer wants to read the generated Morning Report every morning.
