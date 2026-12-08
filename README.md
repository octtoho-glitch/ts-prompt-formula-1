# One-Shot TypeScript Prompt Formula

A reusable prompt formula a developer pastes to an AI coding agent to ship a
clean, zero-bug TypeScript app in a single pass.

The formula sets the agent's role (senior TypeScript engineer), names
concrete, checkable engineering constraints — `"strict": true`, no `any`, no
`as` casts, no `// @ts-ignore`, typed error handling, quantified tests, and a
three-command build/lint gate (`tsc --noEmit`, ESLint, `npm run build`) —
then requires a self-verification loop: the agent runs the gate itself and
pastes the passing output as proof before calling the app shipped, re-running
the whole gate on any failure. Three placeholders (`[APP_NAME]`,
`[FEATURES]`, `[STACK]`) make the same formula fit any project.

`main.py` (Python 3.13, standard library only, deterministic, no network)
writes the formula to `entry.txt`.
