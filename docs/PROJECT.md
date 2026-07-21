# Project

## Overview

This project is a local-first coaching platform that transforms physiological data into actionable daily training recommendations.

The platform collects data from wearable devices, analyzes recovery and training readiness, produces deterministic coaching decisions, and explains those decisions in natural language.

The system is designed around transparency, reproducibility, and user trust.

---

## Scope

The project includes the complete coaching pipeline:

1. Data collection
2. Data storage
3. Data analysis
4. Decision making
5. Natural language explanation
6. User-facing reports

Each stage has a clearly defined responsibility and communicates with the next through structured data.

---

## System Flow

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
 Data Processing
        │
        ▼
 Recovery Analytics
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

The Decision Engine is the authoritative source of coaching recommendations.

The AI layer never replaces the decision-making process. Its responsibility is to explain deterministic decisions in a way that is easy for users to understand.

---

## Main Components

### Data Collection

Imports physiological and activity data from supported wearable platforms.

### Database

Stores historical measurements, activities, recovery metrics, and computed analytics.

### Analytics

Transforms raw measurements into meaningful recovery and training indicators.

Examples include:

- Heart Rate Variability (HRV)
- Resting Heart Rate
- Sleep metrics
- Training Load
- Recovery Score

### Decision Engine

Applies deterministic coaching rules to produce daily recommendations.

The same input data must always produce the same decision.

### AI Explanation

Converts structured coaching decisions into clear, human-readable explanations.

It does not modify or influence coaching logic.

### Morning Report

Presents the final recommendation together with the reasoning behind it.

The Morning Report is the primary user-facing output of the platform.

---

## Design Principles

The project is built around several architectural principles.

- Separation of responsibilities
- Deterministic decision making
- Explainable recommendations
- Local-first data ownership
- Modular components
- Incremental development

These principles allow individual components to evolve independently while preserving the reliability of the overall system.

---

## Out of Scope

The project is not intended to:

- replace professional medical advice;
- generate opaque AI-only coaching recommendations;
- depend on cloud services for core functionality;
- optimize for social networking or fitness gamification.

---

## Current Focus

The current development priority is building a complete end-to-end coaching pipeline using Garmin data as the initial supported data source.

The architecture is intentionally designed so additional wearable platforms can be integrated without changing the overall coaching model.
