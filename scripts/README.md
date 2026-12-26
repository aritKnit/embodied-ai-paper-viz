# Scripts

The script comes before the animation. Each paper gets one file at
`scripts/<domain>/<cluster>/<paper-id>.md`, linked from the `script:` field in
its charter YAML. A scene is only built once its script is approved.

## Who it's for

An engineer or grad student who is comfortable with deep learning, linear
algebra, probability, state estimation and feedback control, and who cares about
what runs on real hardware. Don't explain what a CNN is. Do build every idea the
paper itself introduces.

## Shape

1. **A concrete problem**, with something at stake. No definitions yet.
2. **The obvious attempts**, taken seriously, and the exact point where each breaks.
3. **The idea**, arriving as the repair for that break. Name it only after it's needed.
4. **One worked example with real numbers**, small enough to check by hand.
5. **The system view**: rates, latency, memory, what runs where.
6. **Evidence with its conditions**, including what the numbers don't show.
7. **The limit**, which sets up the next paper.

Each scene has narration (lines starting with `>`), an **On screen** direction,
and a **Source** line. End with three "Check yourself" questions.

## Rules

- Aim for 1,100–1,700 narration words, about 8–12 minutes at 140 words a minute.
- Every number from the paper gets a section, table or figure reference.
- Our own toy examples are labelled as ours.
- If the paper contradicts itself, say so or leave the number out.
- Every visual must carry the argument. If the narration works without it, redesign it.

`python tools/script_stats.py` prints word counts and estimated runtimes.
