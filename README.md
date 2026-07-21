# Local-First AI Coaching Platform

A local-first coaching platform that transforms physiological data into trustworthy daily coaching recommendations.

The platform combines deterministic coaching logic with AI-generated explanations to help athletes understand **what they should do today and why**.

---

# Vision

Modern wearables generate an enormous amount of physiological data.

Most users do not need more graphs, dashboards, or metrics.

They need clear, trustworthy guidance.

This project exists to transform physiological data into actionable coaching recommendations through deterministic decision making and explainable AI.

The objective is **not** to build an AI coach.

The objective is to build a coaching platform that people can trust.

---

# Core Principles

- Local-first architecture
- Deterministic coaching decisions
- AI explains rather than decides
- Explainability by design
- Modular architecture
- Vendor independence
- User trust over artificial intelligence

---

# Coaching Pipeline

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

Each stage has a single responsibility.

The Decision Engine is the source of truth.

The AI layer exists solely to communicate decisions in natural language.

---

# Documentation

The project documentation is organized by responsibility.

| Document | Purpose |
|----------|---------|
| `docs/PRODUCT_VISION.md` | Why the product exists |
| `docs/PROJECT.md` | What the system is |
| `docs/DECISIONS.md` | Architectural decisions |
| `docs/ROADMAP.md` | Long-term direction |
| `docs/WORKING_AGREEMENT.md` | Development workflow |
| `docs/HYPOTHESES.md` | Product assumptions |
| `docs/CUSTOMER_INTERVIEWS.md` | Customer evidence |
| `docs/INSIGHTS.md` | Validated learnings |
| `docs/CHANGELOG.md` | Product evolution |
| `docs/AI_CONTEXT.md` | Context for AI assistants |
| `docs/INDEX.md` | Documentation navigator |

New contributors should begin with:

1. `docs/PRODUCT_VISION.md`
2. `docs/PROJECT.md`
3. `docs/DECISIONS.md`
4. `docs/AI_CONTEXT.md`

---

# Development Philosophy

The project follows a small, incremental development process.

Each significant change should:

- be deterministic;
- be independently verifiable;
- include documentation when appropriate;
- improve the platform without increasing unnecessary complexity.

Architecture evolves deliberately.

Trust is more valuable than novelty.

---

# Long-Term Goal

Build a coaching platform that:

- helps athletes make better daily decisions;
- earns trust through consistency and transparency;
- remains understandable, maintainable, and extensible for many years;
- treats AI as an enhancement rather than the foundation of the product.

---

## License

This project is licensed under the MIT License.
