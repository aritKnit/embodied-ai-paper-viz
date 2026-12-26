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

At least two scenes carry the maths in narration, with the equation on screen: the
objective, the policy (what distribution, what is sampled, is log π available?)
and the gradient. If a paper has no policy, say so.

After the scenes come two reference sections, written so that code can be built from them:

- **Maths sheet:** numbered results (M1, M2 ...) in the form you would implement, not only the form in the paper.
- **Build sheet:** shapes, every hyperparameter with its source, pseudocode, and tests with expected numbers. Anything the paper doesn't state is marked **not stated in the paper**.

Shared RL maths lives in [`foundations/policy-math.md`](foundations/policy-math.md). Link to it instead of repeating it.

Each scene has narration (lines starting with `>`), an **On screen** direction,
and a **Source** line. End with three "Check yourself" questions.

## Rules

- Aim for 1,400–2,000 narration words, about 10–14 minutes at 140 words a minute.
- Every number from the paper gets a section, table or figure reference.
- Our own toy examples are labelled as ours, and checked by running them.
- If the paper contradicts itself, say so or leave the number out.
- Write display equations in ```` ```math ```` blocks, which GitHub renders reliably.
- Every visual must carry the argument. If the narration works without it, redesign it.

`python tools/script_stats.py` prints word counts and estimated runtimes.
