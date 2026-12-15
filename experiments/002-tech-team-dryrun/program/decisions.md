# Decisions

- D1 (lead): Implement the 5 length units actually listed (m, ft, in, km, mi); the "6" in the objective is treated as a typo. Flagged to requester in final report.
- D2 (lead): Use `unittest` (pytest unavailable in container); tests must also be pytest-compatible.
- D3 (lead): Output = `f"{round(result, 10)!r} {to_unit}"` style, i.e. str of float rounded to 10 decimal places; `100 C F` → `212.0 F`.
- D4 (lead): Below-absolute-zero temperature input is an invalid value → exit 2.
- D5 (lead): Exit codes: 0 success, 2 any usage/validation error (argparse convention). Errors go to stderr.
- D6 (lead): No separate code-reviewer agent (budget 2 workers); lead performs the code review.
