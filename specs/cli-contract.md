# CLI Execution Contract

Every calculator in this library must conform to the following contract.

---

## Invocation

```bash
<calculator> <input.json>
# or
echo '<json>' | <calculator>
```

---

## Input

Input is a JSON object passed either as a file argument or via stdin.

```json
{
  "span": 6.0,
  "uniform_load": 10.0
}
```

---

## Output

### Success

```json
{
  "status": "success",
  "results": {
    "left_reaction": 30.0,
    "right_reaction": 30.0
  }
}
```

### Error

```json
{
  "status": "error",
  "message": "invalid span: must be greater than 0"
}
```

---

## Exit Codes

| Code | Meaning              |
| ---- | -------------------- |
| 0    | Success              |
| 1    | Calculation error    |
| 2    | Invalid input / JSON |

---

## Rules

- Output must always be valid JSON.
- No interactive prompts.
- No side effects (no file writes, no network calls).
- Stderr may be used for diagnostic messages; stdout is reserved for JSON output.
