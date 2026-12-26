# Rubik's cube: a training world that grows with the student

**Paper:** OpenAI (Akkaya et al.), 2019, [arXiv:1910.07113](https://arxiv.org/abs/1910.07113)
**The question:** who decides how much to randomise, when the right amount changes while the policy learns?
**By the end you can:** implement automatic domain randomisation, measure its difficulty in nats, and test a policy for hidden system identification.
**Assumed:** the Dactyl setup, uniform distributions, entropy. **Built here:** automatic domain randomisation, emergent meta-learning. Watch [Dactyl](dactyl.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Forty-three things that must all go right

> A robot hand is supposed to solve a Rubik's cube. With one hand.
>
> First, a misunderstanding to clear up. Finding the solution isn't the problem. An old and well-known algorithm computes the moves. Turn this face, turn that one, about twenty moves for a badly scrambled cube. The robot gets the list.
>
> The problem is carrying it out. One hand has to hold the cube, and at the same time turn one of its faces by ninety degrees, without dropping it. Then flip the whole cube, so that the next face is on top. For the test scramble, that makes twenty-six turns and seventeen flips. Forty-three manoeuvres.
>
> And they multiply. If each one succeeds ninety-eight times out of a hundred, the whole sequence succeeds in forty-two percent of attempts. That's how reliable each single movement needs to be. The last hand, with the simple block, managed thirteen in a row, in a typical trial.

**On screen:** the list of moves from the solver, then the hand executing one. The product 0.98 × 0.98 × … shrinks to 0.42 at step 43.

```math
0.98^{43}\approx0.42,\qquad p^{43}=0.2\ \Rightarrow\ p\approx0.963
```

**Source:** Sec. 2 (Kociemba's solver), Table 6 (26 rotations, 17 flips). The probabilities are ours and assume independent steps. Dactyl's median of 13 is from its Table 3.

## 2. The trouble with a fixed range

> We know the recipe from the first hand. Randomise the simulator. But how much?
>
> Too little, and the policy depends on details that aren't true. Too much, and there's nothing to learn. Imagine a beginner whose cube weighs a random amount, with random friction and random delays. It drops everything, always. No attempt looks better than any other, so there's no signal.
>
> So in the first project, people set the ranges by hand, tried them on the robot, and set them again. For months. And with a cube that has faces of its own, there are many more parameters.
>
> And there's something deeper. The right range isn't a number. It depends on how good the policy is today. What is hopeless in the first week is boring in the tenth. We don't need a better range. We need one that grows.

**On screen:** three students in front of three walls: too low (bored), too high (stuck), and one that rises as the student climbs.

**Source:** Secs. 1, 5. The learning-signal argument matches the paper's Fig. 16, where fixed high randomisation trains more slowly.

## 3. Let the policy set the exam

> So start with no randomisation at all. One world, the calibrated one. Each parameter has a lower and an upper limit, and at the beginning they coincide.
>
> The policy trains in the middle. But now and then, you give an exam. Take one parameter, and set it exactly to its current limit. The heaviest cube so far, for example. Everything else stays random within its range. And count the successes.
>
> When enough exams for this limit have been collected, take the average. Is it high? Then this weight is mastered. Push the limit outwards by a small step. Is it low? Then it was too much, and the limit comes back.
>
> That's all. Each limit moves by itself, both ways, driven by performance. It's called automatic domain randomisation, or A D R. Nobody sets the ranges any more. You only say what counts as good enough.

**On screen:** one parameter as an interval on a line. An exam at the right-hand edge, a buffer filling with scores, a comparison with two thresholds, and the edge moves. Then dozens of such intervals breathing at the same time.

```math
\phi_i^H\leftarrow\begin{cases}\phi_i^H+\Delta & \bar p\ge t_H\\ \phi_i^H-\Delta & \bar p\le t_L\end{cases}\qquad \lambda_j\sim U(\phi_j^L,\phi_j^H)\ \text{for}\ j\ne i,\ \ \lambda_i=\phi_i^H
```

**Source:** Sec. 5, Algorithms 1–2. The lower limit works in the same way, with the signs swapped.

## 4. Measuring difficulty

> How large is this training world now? They measure it with entropy. For a uniform range, that's simply the logarithm of its width. Average that over all parameters. The unit is nats per dimension.
>
> Negative numbers sound strange here, but they're only widths smaller than one. Compare two of their experiments for the cube. The ranges set by hand: minus zero point five seven. The largest automatic version: plus zero point four eight. Take the exponential of the difference: a factor of two point nine. On average, each single parameter has a range almost three times as wide.
>
> And there are many parameters. The volume of worlds is the product. With only ten of them, that's already a factor of thirty-five thousand.
>
> So this number is a kind of odometer. And we can ask the decisive question: does the real hand get better, when this number rises?

**On screen:** an interval with its width w and log w beneath. Then a square and a cube of parameters, both growing. The odometer in "npd" runs from −0.57 to +0.48.

```math
H=\frac1d\sum_{i=1}^d\log(\phi_i^H-\phi_i^L),\qquad e^{0.479-(-0.569)}\approx2.85,\quad 2.85^{10}\approx3.5\times10^4
```

**Source:** Sec. 5, Table 6. The factors are ours, and only meaningful if both runs randomise the same parameters.

## 5. Does it transfer?

> First, the old task: turn the simple block. In simulation, everything looks good, almost independently of the range. Forty successes, forty-five, forty-seven.
>
> On the real hand, it's different. The ranges set by hand, on the new robot: fewer than three successes. The small automatic one: one and a half. Medium: three. Large: thirteen. Extra large: sixteen. And the largest: thirty-two.
>
> Look at both curves together. In simulation, you hardly see a difference between the last three. On the robot, it's a factor of more than two. If you'd judged by the simulator, you'd have stopped much too early.
>
> That's an uncomfortable sentence for anyone who works in simulation. Your simulator can't tell you when you've trained enough. At least not in the world it was calibrated to.

**On screen:** two lines over the entropy: simulation (21, 34, 41, 45, 47) nearly flat at the end; reality (1.4, 3.2, 13.3, 16.0, 32.0) shooting up.

**Source:** Table 3 (means; 500 simulated trials, 10 real ones each, so the real numbers carry errors of 1 to 6).

## 6. The policy

> Inside, it's like the first hand, but larger. A layer of two thousand and forty-eight units, then an LSTM with a thousand and twenty-four. The output: eleven bins for each of the twenty joints. PPO, with a critic that sees more than the actor.
>
> The reward has the same three parts. Progress towards the current goal. Plus five when it's reached. Minus twenty for dropping it. Only now, a goal is sometimes a flip of the cube, and sometimes a quarter turn of its top face.
>
> The scale is hard to grasp. Sixty-four graphics cards and about thirty thousand processor cores, for months. Thirteen thousand years of simulated experience. A human being learns this in an afternoon. But a human being brings a lifetime of hand movements along.
>
> And when they wanted to enlarge the network during those months, they didn't start again. They let the new network imitate the old one, and then went on.

**On screen:** the network with its sizes. A timeline of 13,000 years, laid out from the end of the last ice age to today.

**Source:** Secs. 6, 6.3, 6.4. 920 workers × 32 cores = 29,440 cores.

## 7. Is it learning while it acts?

> Now the scientific core. The policy's weights are frozen on the robot. Nothing is being trained. And yet it behaves as if it were learning.
>
> The test in simulation: let it flip the cube, again and again, and time it. The first flip takes five to six seconds. After some more, four. It gets faster, within one attempt. Now secretly change the physics, in the middle. It slows down, and then recovers. Wipe its memory: the same thing. Slow down, and recover.
>
> So the knowledge sits in the memory, not in the weights. The authors looked inside, as with the first hand. From the hidden state, a small network can read whether the cube is larger than average, with more than eighty percent accuracy for some of the properties. And the wider the training world was, the more accurately it can be read.
>
> Why would that emerge? Because the network can't memorise. If it has seen too many worlds to store them all, the only thing that works is a general procedure: try, observe, adapt. They call it emergent meta-learning.

**On screen:** time per flip over the number of flips: falling. A lightning strike, "physics changed", and a jump that decays again. Beside it, the probe's accuracy against entropy: 0.68, 0.75, 0.79, 0.83.

**Source:** Sec. 9, Figs. 18–20, Table 8. The interpretation is the authors' hypothesis, supported by these tests.

## 8. The cube, and a giraffe

> And the cube itself? The best policy solves half of a hard scramble in sixty percent of the attempts. The complete one in twenty percent. That's ten attempts each, so read "two out of ten".
>
> The fine print belongs here. In this version, the cube has sensors inside, that report the angles of its faces. If the cameras have to read those as well, it's twenty percent for the half, and zero for the whole. The three cameras then only have to find the position and orientation of the cube.
>
> The other tests are more famous. They put a rubber glove on the hand. They tied two fingers together. They threw a blanket over it. They poked it with a plush giraffe. None of this was ever in training. The hand gets clumsier, and carries on.
>
> That isn't measured, it's shown. But it fits the story: for this policy, a glove is just one more strange world.

**On screen:** the bar chart: half 60%, full 20% (with sensors); half 20%, full 0% (cameras only). Then four drawings: glove, tied fingers, blanket, giraffe.

**Source:** Table 6, Secs. 3.2 and 8.4.2. The paper doesn't quantify the perturbations on the robot.

## 9. What remains

> Two things stay open. One is the compute. Few laboratories can simulate thirteen thousand years. The other is how the difficulty was measured: with a success count that they knew how to define. For tidying up a kitchen, that's harder.
>
> But the principle is everywhere now. The robot dogs climb stairs whose steps grow as the robot improves. It's the same idea, with a few lines of code, and one graphics card. That's the next two videos.
>
> The sentence to keep: don't ask how hard the training should be. Ask how good the student is, and stay one step ahead.

**On screen:** the breathing interval turns into a staircase whose steps rise as a small quadruped climbs.

**Source:** see [Lee et al.](lee-terrain-2020.md) and [Legged Gym](legged-gym.md).

## Maths sheet

**M1. Distribution.** P_φ(λ) = Π_i U(φ_i^L, φ_i^H), with 2d parameters φ.

**M2. Exam.** With probability p_b, a worker picks a dimension i and a side at random, sets λ_i to that boundary and samples the rest. Performance goes into the buffer for that boundary. With probability 1 − p_b it generates ordinary training data.

**M3. Update.** When a buffer holds m values: average, clear, compare with t_L < t_H, move by Δ.

**M4. Entropy.** Per dimension: log width. It depends on the units, so normalise each parameter before comparing.

**M5. Equilibrium.** A boundary comes to rest where the exam score lies between t_L and t_H. So the final range is a statement about the policy's ability, not about reality.

**M6. Policy.** Factorised categorical, 20 × 11, log π exact; see Dactyl M1.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Policy, value | dense 2048 ReLU → LSTM 1024 | Sec. 6 |
| Input embedding | each input to 512, then added ("embed and add") | Sec. 6 |
| Actions | 20 joints × 11 bins | Sec. 6 |
| Rate | 12.5 Hz | Sec. 3 |
| Reward | distance decrease; +5 per goal; −20 for a drop | Sec. 6 |
| Episode end | 50 successes, a drop, or timeout: 400 steps (block), 800 (cube) | Sec. 6 |
| Test limit | 1600 steps = 128 s | Sec. 8 |
| L2 on weights | 1e-6 | Sec. 6 |
| Start | φ^L = φ^H = calibrated value (policy); no randomisation (vision) | Sec. 5 |
| m, t_L, t_H, Δ, p_b | symbols in Sec. 5, values in the appendix, which **our copy didn't include** | check App. B–C |

```python
class ADR:
    def __init__(s, calib, step, m, tl, th):
        s.lo, s.hi = calib.copy(), calib.copy()
        s.buf = {(i, side): [] for i in range(len(calib)) for side in ("lo", "hi")}
    def sample(s, rng, p_boundary):
        lam, tag = rng.uniform(s.lo, s.hi), None
        if rng.random() < p_boundary:
            i, side = rng.integers(len(lam)), rng.choice(["lo", "hi"])
            lam[i], tag = getattr(s, side)[i], (i, side)
        return lam, tag
    def report(s, tag, score):
        b = s.buf[tag]; b.append(score)
        if len(b) < s.m: return
        p, (i, side) = mean(b), tag; b.clear()
        d = s.step[i] if p >= s.th else -s.step[i] if p <= s.tl else 0
        if side == "hi": s.hi[i] = max(s.hi[i] + d, s.calib[i])
        else:            s.lo[i] = min(s.lo[i] - d, s.calib[i])
```

Clamping the limits at the calibrated value is our choice, so that lo ≤ hi always holds. Bound each parameter by what's physically possible as well (mass > 0).

**Tests for the future code**
1. A fake policy with score 1 for |λ − c| < 0.3 and 0 otherwise: both limits must settle near c ± 0.3.
2. Raise that 0.3 to 0.5: the range follows.
3. The entropy of a unit range is 0, of a range of 0.5 is −0.693.
4. Exams for one dimension never fill another dimension's buffer.
5. Freeze the weights and wipe the LSTM state mid-episode: performance dips and recovers.

**Start small.** The hidden-mass cart from the Dactyl script, with ADR on mass and friction. Log both limits over time.

## Check yourself
1. Why must the exam use the boundary value, and not a random one from the range?
2. The policy is excellent at heavy cubes and poor at slippery ones. What does the box of worlds look like after a while, and which worlds will it never see together?
3. How would you use the entropy to decide when to try the real robot?
