# Contributing

Thank you for contributing to OpenCalcForge. The goal is to grow a collection of verified, reusable engineering calculations.

Contributions are welcome in two forms: **adding new functions** or **verifying existing ones**. Both are equally valuable.

---

## Getting Started

All contributions should start from the `community` branch:

```bash
git checkout community
git pull origin community
git checkout -b <your-branch-name>
```

Open a pull request targeting `community` when your work is ready for review.

---

## Adding a New Function

1. **Create the function folder**

   ```
   functions/<function-name>/
   ```

2. **Write `metadata.json`**

   Follow the schema in `specs/metadata-schema.json`. Set `status` to `experimental` initially.

3. **Implement a Calculator**

   - Follow the path `functions/<member>/<configuration>/<calculation>/`
   - e.g. `functions/beam/simply-supported/support-reactions/python/`
   - Tier (`experimental`, `verified`, etc.) lives in `metadata.json`, not the folder.

   It must comply with the [CLI contract](../specs/cli-contract.md).

4. **Write tests**

   Every implementation needs unit tests. Place them in a `tests/` subfolder.

5. **Add reference cases**

   Add at least one published reference case to `verification/<function-name>/reference-cases.json`.

---

## Verification Levels

Start at `experimental`. To advance:

- **reviewed** — add engineering references and extra test cases
- **verified** — request an independent review via a pull request

---

## CLI Contract

All calculators must:

- Accept JSON input from a file argument or stdin
- Output JSON to stdout only
- Use the exit codes defined in `specs/cli-contract.md`
- Have no side effects

---

## Verifying Existing Code

You can contribute without writing any implementation code. Verification contributions help advance functions from `experimental` toward `verified`.

Ways to contribute through verification:

- **Add reference cases** — locate a published textbook or standard problem and add it to `verification/<member>/<configuration>/<calculation>/reference-cases.json`.
- **Cross-check outputs** — run an existing calculator against a reference case and report discrepancies via an issue or pull request.
- **Add engineering references** — update `metadata.json` with relevant standards, textbooks, or papers that back the implementation.
- **Expand test coverage** — add edge-case unit tests to an existing `tests/` folder.
- **Peer review** — review open pull requests targeting `community` and leave feedback.

Start the same way as any contribution: branch off `community`.

---

## Pull Request Checklist

- [ ] Branched from and targeting `community`
- [ ] `metadata.json` is valid against `specs/metadata-schema.json`
- [ ] Tests pass
- [ ] At least one reference case in `verification/`
- [ ] No hardcoded paths or platform-specific code
