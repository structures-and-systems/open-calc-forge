# OpenCalcForge

> An open-source registry of engineering calculation functions with a standard execution contract.

OpenCalcForge is a community-driven project that aims to build a reusable, verifiable, and language-agnostic collection of engineering calculations.

The project focuses on **small, composable engineering functions** that can be executed consistently through a standard CLI interface and integrated into a wide variety of tools and workflows.

Examples include:

- Support reactions
- Beam moments
- Beam shear
- Section properties
- Stress calculations
- Unit conversions
- Material property calculations

OpenCalcForge does **not** prescribe engineering workflows, design methodologies, or project-specific processes.

Instead, it provides a foundation that others can build upon.

This project provides implementations of engineering calculations. **Users are responsible for verifying suitability for their use case.**


---

## Why OpenCalcForge?

Engineering software often exists as:

- Closed-source applications
- Spreadsheets
- Internal company tools
- One-off scripts

As a result:

- Calculations are duplicated
- Verification effort is repeated
- Knowledge is fragmented
- Engineers have limited opportunities to contribute

OpenCalcForge aims to create a shared ecosystem of engineering calculations that are:

- Open
- Testable
- Reproducible
- Verifiable
- Easy to integrate

OpenCalcForge exists because many engineering calculations are repeatedly recreated across spreadsheets, internal tools, and software systems despite being based on the same established equations.

Read the full vision here:

[Vision and Philosophy](docs/VISION.md)

---

## Project Goals

### Standardised Calculation Interface

Every calculation follows a common execution contract.

Inputs:

```json
{
  "span": 6.0,
  "uniform_load": 10.0
}
```

Outputs:

```json
{
  "status": "success",
  "results": {
    "left_reaction": 30.0,
    "right_reaction": 30.0
  }
}
```

This allows calculations to be executed consistently regardless of implementation language.

---

### Language-Agnostic Contributions

OpenCalcForge welcomes implementations written in:

- Python
- C or C++
- C#
- Rust
- JavaScript/TypeScript
- Other languages

The execution contract remains the same.

---

### Verification and Transparency

Calculations can progress through different maturity levels:

| Status        | Description             |
| ------------- | ----------------------- |
| Experimental  | Community contribution  |
| Reviewed      | References documented   |
| Verified      | Independently validated |
| Authoritative | Production-maintained   |

The goal is to make engineering calculations more transparent and easier to validate.

---

### Encourage Engineers to Learn Programming

One objective of the project is educational.

Many engineers build calculations in spreadsheets but have limited exposure to software development practices such as:

- Version control
- Automated testing
- CI/CD
- Code review
- Open-source collaboration

OpenCalcForge aims to provide a practical environment where engineers can contribute, learn, and collaborate.

---

## Design Philosophy

OpenCalcForge focuses on:

- Engineering functions
- Verification
- Reusability

OpenCalcForge deliberately avoids:

- Prescribing workflows
- Enforcing engineering methodologies
- Replacing professional judgment

The project provides building blocks rather than complete engineering systems.

---

## Repository Structure

```text
open-calc-forge/

├── specs/
├── functions/
├── verification/
├── docs/
└── examples/
```

Example:

```text
functions/

└── beam/
    └── simply-supported/
        └── support-reactions/
            ├── python/
            ├── csharp/
            └── metadata.json

verification/

└── beam/
    └── simply-supported/
        └── support-reactions/
            └── reference-cases.json
```

---

## Long-Term Vision

OpenCalcForge aims to become a public registry of reusable engineering calculations.

Potential future applications include:

- CLI tools
- Web applications
- Desktop applications
- AI-assisted systems
- Engineering automation workflows
- Educational platforms

The project itself remains focused on the calculation layer.

---

## Disclaimer

OpenCalcForge is an open-source software project.

The calculations provided by this repository are supplied for educational, research, and software development purposes.

Users are solely responsible for verifying the correctness, applicability, assumptions, limitations, and compliance of any calculation before using it in engineering practice.

Contributors, maintainers, and affiliated parties make no warranties regarding fitness for a particular purpose, regulatory compliance, or suitability for professional engineering work.

**Professional engineering judgment remains the responsibility of the user.**

---

## Contributing

Contributions are welcome.

You do not need to be a professional software developer to participate.

Whether you are:

- An engineer learning to code
- A software developer interested in engineering
- A researcher
- A student

there is a place to contribute.

See the documentation in `/docs` for contribution guidelines and project standards.

---

## Licence / License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE.md) file for details.

Copyright © 2026 OpenCalcForge Contributors. All rights reserved.

### Trademarks

The name **OpenCalcForge**, the stylised variations **Open Calc Forge** and **Open CalcForge**, and all associated logos are trademarks of the project contributors. While the Apache 2.0 license grants you the freedom to use, modify, and distribute the source code, it does not grant you any rights to use these trademarks, names, or logos for your own branding or marketing without prior written permission from the original creator, *Enrico Miguel Dalistan*.