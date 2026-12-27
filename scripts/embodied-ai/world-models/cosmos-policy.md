# Cosmos Policy: hide the action inside the video

**Paper:** Kim et al. (NVIDIA, Stanford), 2026, [arXiv:2601.16163](https://arxiv.org/abs/2601.16163)
**The question:** can a video model become a policy, a world model and a value function, without changing a single layer?
**By the end you can:** encode numbers as latent frames, switch between three roles by masking, and calculate what best-of-N planning can bring.
**Assumed:** latent video diffusion, value functions. **Built here:** one network for p(a, s′, V | s), masking as a role, planning by sampling. Watch [Video generators as policies](video-generators-robot-policies.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. No adapter

> In the last video, there were two networks. The director who sees the film, and the stuntman who copies it. In between, five cables and an adapter.
>
> Each of these parts is a decision. Which layers do you tap? How large is the small network? May the gradient go through? For every new video model, you start again from the beginning.
>
> The question here is almost cheeky. What if you change nothing at all? You take a finished video model with two billion parameters. Input: images. Output: images. And you want movements from it.
>
> Then disguise the movements as images.

**On screen:** the two-part diagram from the last video. The adapter and the small network are crossed out. One block is left, with a film strip in front of it and one behind it.

**Source:** Abstract, Sec. 1 (Cosmos-Predict2-2B).

## 2. A film with strange frames

> A video model works with latent frames. Each one is a small, thick tile, a block of numbers. The model gets a sequence of such blocks, and doesn't ask where they come from.
>
> So take the action, a few dozen numbers. Bring them into the range from minus one to one. And then copy them, again and again, until they fill an entire block. That's a frame. For the human eye, a strange, striped pattern. For the model, one more tile in the strip.
>
> Do the same with the state of the robot. And with the value: how good is the situation? A single number, copied thousands of times.
>
> And how do you read it out again? You take the average of all copies. That has a pleasant side effect. If the model is a bit off for each copy, then the errors average out. With a hundred independent copies, the noise is ten times smaller.

**On screen:** a vector of 7 × 16 numbers is unrolled into a striped tile. The film strip: camera, state, action, future camera, value. Reading out: a thousand copies fall together into one number.

```math
\hat a=\frac1n\sum_{j=1}^n(a+e_j),\qquad \text{sd}(\hat a)=\frac{\text{sd}(e)}{\sqrt n}\ \text{(for independent errors)}
```

**Source:** Sec. 4.1, App. A.1, Fig. 2 (11 latent frames with three cameras, in the order s, a, s′, V(s′)). The √n holds only for independent errors; those of a network are correlated.

## 3. One loss

> The training is the usual one for a diffusion model. Add noise to the entire strip, images and strange frames alike. Let the network remove the noise. Squared error.
>
> That's all. No second loss, no weighting, no barrier. The model learns, in one go, what the future looks like, what you have to do for it, and how good that is.
>
> And because everything's in the same strip, everything pays attention to everything else. The action knows the future image, and the image knows the action. They have to fit together, otherwise the strip isn't consistent.
>
> Is the exchange worth it? They leave the future images and the value out, and only train the action. Success in the kitchen drops from sixty-seven to forty-four percent. So the network plans better, if it also has to show where this leads. That's the same finding as in the last paper, with a completely different construction.

**On screen:** the noisy strip becomes clear, all frames at the same time. Then the version with only the action: bars 67.1 and 44.4.

```math
\mathcal L=\mathbb E_{x_0,\sigma,n}\big\|D_\theta(x_0+n;\sigma,c)-x_0\big\|_2^2,\quad n\sim\mathcal N(0,\sigma^2I),\qquad x_0=[s,\ a,\ s',\ V(s')]
```

**Source:** Sec. 3, Table 5.

## 4. Three roles, one mask

> Now comes the elegant part. In training, some frames can be left clear. The model sees them, and doesn't have to guess them. Whatever is noisy, it has to fill in.
>
> Leave the present clear, and make everything else noisy. Then the model has to guess action, future and value. That's a policy.
>
> Leave the present and the action clear. Then it has to guess the future. That's a world model.
>
> Leave everything clear except for the value. Then it has to judge. That's a critic.
>
> The same network, the same weights. Which role it has is decided only by the question of which frames are covered. They mix them in training: half of the batch as a policy, a quarter as a world model, a quarter as a critic. In classical reinforcement learning, these would be three networks, with three trainings.

**On screen:** the strip s | a | s′ | V three times. In each row, different fields are covered. The names appear next to them: actor, model, critic.

```math
p(a,s',V(s')\mid s)\qquad p(s',V(s')\mid s,a)\qquad p(V(s')\mid s,a,s')
```

**Source:** Sec. 4.2, Fig. 12, App. A.4.1.

## 5. Where does the value come from?

> A critic needs a target. For that, they use the simplest of all definitions. An attempt that succeeded at the end gets one point, one that failed gets zero. Going back from the end, it's discounted step by step. So a state shortly before success is worth almost one. One far away from it, less.
>
> That's a Monte Carlo value, as in pi star zero point six. It tells you how it went for the previous policy. No Bellman equation, no stitching together.
>
> But where do the failures come from? The demonstrations are all successful. If you only train on them, the critic learns: everything will be fine. It can't judge.
>
> So let the first policy run, a few hundred times, including all its failures. With this data, a second version of the network is trained, mainly as a world model and critic. The authors use both: one that proposes, one that checks.

**On screen:** two timelines, success and failure. The value climbs towards 1 on one, and stays at 0 on the other. Then two copies of the network: "proposes" and "checks".

```math
V(s_t)=\gamma^{\,T-t}\,R_T,\qquad R_T\in\{0,1\}
```

**Source:** Secs. 4.2–4.3, App. A.4.2. The discounting is the sparse-reward case of the definition in Sec. 3; γ itself isn't given.

## 6. The best of eight

> Now you can plan. Let the policy make eight suggestions. Eight times different noise, eight different paths. For each one, ask the world model: how does this end? And the critic: how good is that? Then carry out the best.
>
> What does it bring? Let's do the maths. Suppose the quality of the suggestions is distributed like a bell curve. The best of eight is on average one point four standard deviations above the mean. That's a lot.
>
> But only if you can recognise the best one. If the critic is wrong, you pick one that looks good. If its judgement correlates with the truth at zero point nine, one point three is left. At zero point five, only zero point seven. The gain is simply one point four, times the correlation.
>
> So more suggestions bring little, if the critic is bad. That's the most important number when you plan with a learned model. Not how many you try. How well you judge.

**On screen:** eight paths fan out. Eight small predictions of the future with a grade. The best lights up. Then the bell curve with the mark at 1.43, and the line gain = 1.43·ρ.

```math
\mathbb E\Big[\max_{i\le8}q_i\Big]\approx1.42\,\sigma,\qquad \text{gain}\approx1.42\,\rho\,\sigma:\quad \rho=0.9\to1.28,\ \ \rho=0.5\to0.71
```

**Source:** Sec. 4.3; the calculation is ours (normal distribution, simulated with 40,000 trials). Paper: 3 predictions of the future, with 5 values each, per suggestion.

## 7. Is it a policy with a probability?

> A quick look at our table. From different noise come different actions. A real distribution, with several modes. But its probability isn't accessible, as with every diffusion.
>
> You could ask: then how do you improve the policy with rewards? The answer here: not at all. The weights of the policy don't change through the value. It only becomes better in operation, by selecting.
>
> That's a legitimate way of doing reinforcement learning. Policy improvement by search, instead of by gradient. AlphaGo did it like that. A policy that suggests moves, a value that judges, and a search in between.
>
> The two ways complement each other. A gradient costs you once, in training. Search costs you every time.

**On screen:** two arrows from "value" to "better action": "into the weights" (policy gradient) and "into the choice" (search).

**Source:** Sec. 4.3; the comparison is ours.

## 8. The numbers

> On LIBERO, a popular collection of tasks, ninety-eight and a half percent. The next best have ninety-seven. That's no longer a difference. This test is saturated.
>
> In the RoboCasa kitchen, with only fifty demonstrations per task: sixty-seven, at the top as well. On the real ALOHA: ninety-four points. Pi zero point five gets eighty-nine. But in unfamiliar situations, pi zero point five is ahead, ninety-two against eighty-nine. It's seen far more homes.
>
> The planning brings about twelve points on difficult tasks. And what does it cost? Without planning: six tenths of a second per plan. With it: almost five seconds, on eight large graphics cards.
>
> And a surprise at the end. In the kitchen, one single denoising step is enough. Sixty-six instead of sixty-seven percent. At a sixth of a second.

**On screen:** the bars. Then the time axis: 0.16 s, 0.61 s, 4.9 s, with the points above them.

**Source:** Tables 1, 2, 3, 5, Sec. 5.3, App. A.4.2.

## 9. The thought that stays

> The planning only looks one step into the future: one plan, one result. And the critic needs hundreds of attempts, before it's worth something.
>
> But the construction is so simple that you can remember it. A video model fills in what's missing. Give it a strip with present, action, future and value. Cover what you want to know. And it becomes whatever you need.
>
> That's a new way of looking at robot learning. Policy, model and critic aren't three machines. They're three gaps in the same text.
>
> What's left is the clock. Half a second to five seconds per thought. The last paper in this cluster takes a model that's seven times as large, and makes it react seven times a second.

**On screen:** a sentence with blanks: "In situation __, do __, then __ happens, and that's worth __." Three different blanks light up.

**Source:** Sec. 6; see [DreamZero](dreamzero.md).

## Maths sheet

**M1. Encoding.** a ∈ ℝ^{H×D} → normalised → repeated to H′ × W′ × C′ values. Decoding: average per component. The order of the repetition must be the same in both directions.

**M2. EDM.** D_θ predicts the clean x₀. The noise level from a mixture: 70% log-normal, 30% uniform between 1 and 85. For precise actions, high noise levels are more important than with images.

**M3. Q and V by covering.** Covering s′ gives Q(s, a) = E_{s′}[V(s′)]; showing s′ gives V(s′). The paper finds the version via s′ better.

**M4. Best-of-N.** For jointly normal (q, q̂) with correlation ρ: E[q of the best q̂] = ρ·E[max]. E[max] for N = 8: 1.42.

**M5. Selecting as improvement.** π_N(a|s) ∝ N·π(a|s)·F(Q(s, a))^{N−1}: the density is shifted towards higher values. It never leaves the support of π.

**M6. log π.** Not available.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Base | Cosmos-Predict2, 2B, diffusion transformer; Wan2.1 VAE; T5-XXL | Sec. 3, App. A.2 |
| Strip | 11 latent frames (3 cameras), 7 (1 camera) | App. A.1 |
| Roles | 50% policy, 25% world model, 25% value | Sec. 4.2 |
| Checking model | 90% world model and value, on the policy's own runs | App. A.3.1 |
| Noise | log-normal(1.39, 1.2) with 0.7; uniform [1, 85] with 0.3 | App. A.2.1 |
| Sampling | σ from 80 to 4; 5 steps (10 on ALOHA) | App. A.2.1, A.3.1 |
| Planning | N = 8; 3 futures × 5 values; "majority mean" | App. A.3.1 |
| Times | 0.16 s (1 step), 0.61 s (5), 0.95 s (10), 4.9 s (planning on 8 H100) | App. A.4.2 |
| γ, learning rate, chunk length | **not in our extraction** | n/a |

```python
def to_frame(v, shape):   return tile_to(normalise(v).flatten(), shape)     # [H', W', C']
def from_frame(f, n):     return denormalise(f.flatten()[:n * (f.numel() // n)].view(-1, n).mean(0))

role = choice(["policy", "world", "value"], p=[.5, .25, .25])
strip = [s_cam, s_prop, to_frame(a), s2_prop, s2_cam, to_frame(V)]
clean = {"policy": S, "world": S | A, "value": S | A | S2}[role]             # visible frames
x = where(clean, strip, strip + sigma * noise)
loss = (weight(sigma) * (D(x, sigma, text, clean) - strip)**2)[~clean].mean()

# planning
A = [policy.sample(s) for _ in range(8)]
score = [majority_mean([critic(s, a, world(s, a)) for _ in range(3) for _ in range(5)]) for a in A]
execute(A[argmax(score)])
```

The order of the frames in detail is from App. A.1 and should be checked there.

**Tests for the future code**
1. from_frame(to_frame(a)) = a.
2. With independent noise on the tile, the error of the average falls as 1/√n.
3. Best of 8 with ρ = 0.5 and 0.9: 0.71 and 1.28.
4. In the "world" role, the action must have an influence on s′: swap it and check.
5. A critic that's only seen successes is constant. Test it before you plan with it.

**Start small.** An MLP diffusion model over the vector (s, a, s′, V) for a pendulum. All three roles through covering. That's a file with 150 lines.

## Check yourself
1. Why is "V of the predicted future" better than a direct Q, although both come from the same network?
2. Would N = 100 be better than N = 8? What does your answer depend on?
3. What's lost, compared with IQL, if the value is only a Monte Carlo average?
