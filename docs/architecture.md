# Architecture

## Overview

OpenCalcForge is a language-agnostic library of engineering calculation functions. The core asset is verified engineering knowledge — the implementation language is secondary.

---

## Layers

```
┌─────────────────────────────────────────┐
│         Consumers (future)              │
│  Web apps · AI agents · Spreadsheets   │
└────────────────┬────────────────────────┘
                 │  JSON in / JSON out
┌────────────────▼────────────────────────┐
│              CLI Contract               │
│  language-independent execution model  │
└────────────────┬────────────────────────┘
                 │
┌────────────────▼────────────────────────┐
│            Calculators                  │
│  Python · C# · Rust · ...              │
└────────────────┬────────────────────────┘
                 │
┌────────────────▼────────────────────────┐
│            Functions                    │
│  Pure · Stateless · Deterministic      │
└─────────────────────────────────────────┘
```

---

## Function

The smallest unit. A pure, stateless, deterministic calculation.

- Explicit inputs and outputs defined in `metadata.json`
- No side effects
- No external dependencies

---

## Calculator

A packaged, executable implementation of a Function in a specific language.

- Must comply with the [CLI contract](../specs/cli-contract.md)
- Must include unit tests
- Multiple implementations may exist for the same Function

---

## Verification Status

| Status        | Requirements                                         |
| ------------- | ---------------------------------------------------- |
| experimental  | Passes interface contract + basic tests              |
| reviewed      | Source references documented, extra validation added |
| verified      | Independent review, published references validated   |
| authoritative | Production maintained, stable versioning             |

---

## Repository Layout

```
OpenCalcForge/
├── specs/                        CLI contract + metadata schema
├── functions/
│   └── <member>/                 e.g. beam, column, frame
│       └── <configuration>/      e.g. simply-supported, cantilever
│           └── <calculation>/    e.g. support-reactions, bending-moment
│               ├── python/
│               ├── csharp/
│               └── metadata.json
├── verification/
│   └── <member>/
│       └── <configuration>/
│           └── <calculation>/
│               └── reference-cases.json
└── docs/
```
