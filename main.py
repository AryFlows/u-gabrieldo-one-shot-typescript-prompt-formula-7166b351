#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula — writes the entry text."""
import os

ENTRY = """ROLE: Senior TS engineer. Ship {{APP}} ({{STACK}}) for {{USERS}}: {{FEATURES}}. One pass, no questions; safest default wins, log ASSUMPTIONS.

HARD RULES:
1. tsconfig strict+noUncheckedIndexedAccess+exactOptionalPropertyTypes. Banned: any, as (const ok), @ts-ignore, !. Edges: unknown in, narrow via guards/schemas.
2. Errors as values: Result<T,E>={ok:true,value:T}|{ok:false,error:E}. No cross-module throw, empty catch, floating Promise.
3. Pure core, thin I/O adapters. One module, one job; named exports only.

GREEN-OR-BLOCKED LOOP (≤5):
A. Tests first per feature: 1 happy, 2 edge, 1 failure.
B. Minimal code.
C. Gates: tsc --noEmit → eslint --max-warnings=0 → vitest run → npm run build. Fix causes; never relax rules.
D. Audit diff: casts, missing error branches, untested edges; patch, rerun C.

SHIPPED only if all gates pass in one run. PROOF: commands + exit codes, pass/fail counts, files changed, ASSUMPTIONS, start command. Red after loop = BLOCKED + exact error. Never fake green."""


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000:
        raise SystemExit(f"entry length {len(ENTRY)} outside 1..1000 gate")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
