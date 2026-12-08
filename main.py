"""Write the one-shot TypeScript prompt formula to /output/entry.txt."""

import os
from pathlib import Path

FORMULA_HEAD = "ROLE: senior TypeScript engineer. BUILD: {{APP_NAME}} — {{FEATURE}} on {{STACK}}, in a single pass. "
FORMULA = FORMULA_HEAD + (
    "RULES: (1) strict mode, every value, prop and return typed — no `any`, `as`, `!`, @ts-ignore, @ts-expect-error. "
    "(2) Validate all input at the boundary; handle every error where it occurs — no silent catch, no unhandled rejection, no thrown strings. "
    "(3) A test for every branch, including every error path. "
    "(4) No TODOs, no stubs, no dead code. "
    "(5) No `console.log`, no commented-out code; keep each function to one job. "
    "PROOF (all four clean, zero warnings): `tsc --noEmit`, `eslint .`, `npm test`, `npm run build`. "
    "SHIP only after pasting the four outputs, listing every file changed, and naming one test per feature. "
    "If a check fails, fix the cause — never weaken the check, never ship around it. "
    "If a rule conflicts with speed, the rule wins. Fill every {{PLACEHOLDER}}; leave none blank."
)

OUTPUT_PATH = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))


def entry_text() -> str:
    return FORMULA


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(entry_text(), encoding="utf-8")


if __name__ == "__main__":
    main()
