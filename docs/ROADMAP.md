# Roadmap

## Purpose

This roadmap describes the long-term evolution of the coaching platform.

It defines the direction of the project rather than a fixed implementation schedule.

Milestones may change as new knowledge is gained, but the overall progression should remain stable.

---

## Current Status

The Garmin AI Coach MVP is complete.

The platform currently provides:

- Garmin data collection;
- local ingestion into PostgreSQL;
- deterministic Decision Engine;
- Morning Report generation;
- Telegram delivery;
- automatic execution between 06:30 and 08:30;
- duplicate notification prevention, with one report per day.

---

## Next Milestone — Personalized Daily Coaching

The next milestone evolves the platform from physiological readiness to training-aware coaching. In addition to readiness, recommendations will account for the workout planned for the day.

The weekly training plan should be configurable and remain separate from application logic. A future implementation may use `config/training_plan.yaml` or an equivalent external configuration.

### Current Weekly Plan

| Day | Workout |
|------|----------|
| Monday | Strength — Legs |
| Tuesday | Optional Delts |
| Wednesday | Speed Run |
| Thursday | Strength — Upper Body |
| Friday | Easy Run (Zone 2) |
| Saturday | Optional Delts |
| Sunday | Long Run |

The future Decision Engine should evaluate:

- physiological readiness;
- planned workout.

Possible deterministic outcomes are:

- perform the planned workout;
- reduce intensity;
- replace with an easier workout;
- postpone today's workout.

The AI layer should explain these deterministic outcomes, but must not choose workouts independently.

---

# Phase 1 — Build the Foundation (Completed)

**Objective**

Create a complete end-to-end coaching pipeline.

At the end of this phase the platform should:

- collect physiological data;
- store historical data locally;
- calculate recovery analytics;
- generate deterministic coaching recommendations;
- explain recommendations using AI;
- produce a complete Morning Report.

This phase proves that the architecture works.

---

# Phase 2 — Improve Coaching Quality

**Objective**

Increase the quality of recommendations without changing the overall architecture.

Focus areas include:

- improved recovery analytics;
- better fatigue modelling;
- richer historical analysis;
- improved coaching rules;
- validation against real athlete data;
- increased test coverage.

The primary investment is in analytics and decision rules rather than AI.

---

# Phase 3 — Personalization

**Objective**

Allow the platform to adapt to individual athletes.

Possible capabilities include:

- personalized recovery baselines;
- adaptive coaching thresholds;
- long-term performance modelling;
- sport-specific coaching logic;
- personalized explanation styles.

Personalization should emerge from accumulated data and deterministic rules.

The Decision Engine remains authoritative.

---

# Phase 4 — Platform Expansion

**Objective**

Expand the platform without changing its core principles.

Potential areas include:

- additional wearable integrations;
- support for multiple sports;
- nutrition insights;
- wellness tracking;
- external training platforms;
- coach dashboards.

Every new capability should integrate into the existing coaching pipeline.

---

# Phase 5 — Intelligent Coaching Assistant

**Objective**

Improve the user experience through richer interaction.

Possible capabilities include:

- conversational coaching;
- question answering;
- training explanations;
- educational insights;
- interactive report exploration.

Even at this stage, AI remains an interface to the coaching platform rather than its decision maker.

---

# Continuous Improvements

The following activities continue throughout every phase:

- improve analytics;
- refine coaching rules;
- increase test coverage;
- improve documentation;
- simplify architecture;
- validate decisions using real-world data.

These improvements are continuous rather than milestone-specific.

---

# Guiding Principle

The roadmap follows one consistent direction:

1. Build a reliable coaching system.
2. Improve analytics.
3. Improve coaching decisions.
4. Improve user understanding.
5. Expand the platform.

Artificial Intelligence enhances the user experience.

It does not replace the coaching system.
