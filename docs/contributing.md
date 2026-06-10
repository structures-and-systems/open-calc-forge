# Contributing

Thank you for contributing to OpenCalcForge. The goal is to grow a collection of verified, reusable engineering calculations.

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

## Pull Request Checklist

- [ ] `metadata.json` is valid against `specs/metadata-schema.json`
- [ ] Tests pass
- [ ] At least one reference case in `verification/`
- [ ] No hardcoded paths or platform-specific code
