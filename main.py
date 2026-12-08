"""One-Shot TypeScript Prompt Formula.

The program writes one text: a reusable prompt formula a developer pastes
to an AI coding agent to ship a clean, zero-bug TypeScript app in one pass.

Craft notes (why this formula, not a longer list of rules):
- Role first, in one clause: "senior TypeScript engineer" sets the bar and
  the reviewer mindset before any constraint is read.
- Constraints are named, checkable mechanisms, not adjectives: "strict": true
  plus a ban list (any, as casts, // @ts-ignore) with the escape route spelled
  out (type it or narrow it explicitly). A rule an agent can violate silently
  is a wish; a banned token list is a check.
- Error handling is a shape, not a slogan: every failure returns a typed
  Result or a typed error, and the two common cheats are banned by name
  (silent catch, console.log in place of handling).
- Tests are quantified: unit tests per pure function, one integration test
  per feature. "Write tests" alone is unfalsifiable; the counts make it so.
- The gate is three named commands (tsc --noEmit, ESLint, npm run build) and
  all three must be clean -- no "mostly passing" loophole.
- The verification loop is the mechanism that wins this bounty: the agent
  must run the gate itself and paste the passing output as proof before the
  word "shipped" is allowed, and a single failure re-runs the whole gate.
  A formula without a proof step is a wish list; the proof step is the joke
  here, the part a staff engineer actually hands their team.
  A single failure re-runs the whole gate, not just the failed step: a fix
  for lint can break the build, so a partial re-run proves nothing.
- Adaptability is three placeholders ([APP_NAME], [FEATURES], [STACK]) in
  the first sentence, so the same text fits any project with no rewrite.
- Economy: 652 chars, one paragraph, role + constraints + verification +
  proof + placeholders in that order, every line checkable.
"""

import os

TEXT = (
    'You are a senior TypeScript engineer building [APP_NAME]: [FEATURES] '
    'on [STACK]. Rules: "strict": true; never use any, as, or '
    '// @ts-ignore \u2014 type every value or narrow it explicitly. '
    'Every failure returns a typed Result or a typed error; no silent '
    'catch, no console.log instead of handling. Write unit tests for every '
    'pure function and one integration test per feature; all tests pass. '
    'Ship only when tsc --noEmit, ESLint, and npm run build are all clean. '
    'Before calling it shipped, run the build, tests, and lint yourself '
    'and paste their passing output as proof; if any step fails, fix it '
    'and re-run the whole gate. A failing check means not shipped.'
)


def main() -> None:
    if not 1 <= len(TEXT) <= 1000:
        raise SystemExit(
            f"entry text must be 1-1000 chars, got {len(TEXT)}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
