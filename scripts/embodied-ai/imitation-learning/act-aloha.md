# ACT and ALOHA: act in chunks, and fine work becomes possible

**Paper:** Zhao, Kumar, Levine, Finn, RSS 2023, [arXiv:2304.13705](https://arxiv.org/abs/2304.13705)
**The question:** can cheap, imprecise arms do precise work, if only the learning is right?
**By the end you can:** explain chunking through the effective horizon, compute a temporal ensemble, and derive the CVAE loss.
**Assumed:** transformers, VAEs. **Built here:** action chunking, temporal ensembling, style variables. The [Diffusion Policy](diffusion-policy.md) film covers the alternative.

Lines starting with `>` are narration, spoken word for word.

## 1. Five millimetres of slack

> Slot a battery into a remote control. Open a small sauce cup with two hands. Thread a strip of velcro through a loop.
>
> For that, industry uses arms that cost as much as a house, and are precise to a hundredth of a millimetre. The arms in this paper cost five thousand six hundred dollars. When they're told to go to a point, they're off by five to eight millimetres.
>
> And yet a person can do all of these things with these arms. They look, see that it's off, and correct. Fifty times a second. The person doesn't need exact arms. They need eyes and a fast loop.
>
> So the skill isn't in the hardware. It's in the feedback. And if it's in the data that this person produces, then perhaps a network can learn it. This paper builds both: the cheap robot, and the learner.

**On screen:** two price tags. The cheap arm misses a point by 7 mm; an eye appears, and the correction loop pulls it in.

**Source:** Secs. I, III, Fig. 3 (accuracy 5–8 mm, repeatability 1 mm). The whole set-up costs under 20,000 dollars.

## 2. Teaching with a twin

> How does the person control it? With a second, smaller pair of arms. You take them by the handles and move them. The large pair copies every joint, directly. No inverse kinematics, no virtual reality glasses. Joint angle to joint angle.
>
> And now something that's easy to miss. What's recorded as the action? Not where the robot arm is. It's where the small arm is, the one that the person moves.
>
> The difference between the two is important. If the person presses the battery against its spring, the leading arm goes a bit further than the following one can. That difference is the force. It's in the data, although nobody has measured a force.
>
> All of it at fifty hertz. They tested whether this matters. At five hertz, people need sixty-two percent more time for the same tasks.

**On screen:** leader and follower side by side. At the spring, a gap opens between them: "gap × stiffness = force". Then the clock comparison 5 Hz and 50 Hz.

**Source:** Sec. III; Sec. VI-C (six participants, two tasks).

## 3. Five hundred chances to go wrong

> Now learn from it. Fifty demonstrations per task. That's ten to twenty minutes of recordings.
>
> Fifty hertz is a blessing for the person. For cloning, it's a curse. One episode has about five hundred steps. Suppose the network makes one slip in a hundred steps, that throws it off track. Then it survives five hundred steps with a probability of less than one percent.
>
> And there's something else. People pause. For a moment, they hold still before they let go. If the network only sees the current image, then before and after the pause look the same. So it doesn't know whether it's already waited. It stays there forever.
>
> Both problems have the same root. Too many decisions, each one with too little context. So make fewer decisions.

**On screen:** the curve 0.99^t up to t = 500, value 0.007. Then the pause: two identical images, "wait" and "go on", and a robot that's frozen.

```math
0.99^{500}\approx0.007,\qquad 0.99^{5}\approx0.95
```

**Source:** Sec. IV-A. The one percent is our illustration.

## 4. Chunks

> The network doesn't predict one step. It predicts the next hundred. Two seconds of movement in one go. An episode with five hundred steps then has only five decisions. With one slip in a hundred decisions, it survives in ninety-five percent of cases.
>
> It's a bit of a trick, of course. A chunk with a hundred steps is harder to predict than a single one. But within a chunk, everything fits together. It's one connected movement, like a word when you're typing. You don't think in letters.
>
> And the pause is solved, too. "Wait half a second, then let go" is one single prediction. It no longer has to be read off from the image.
>
> They measure it. Chunk size one: one percent success. A hundred: forty-four. Larger than that, it drops again. Because with four hundred steps, the robot is flying almost blind. So there's an optimum, between compounding and blindness.

**On screen:** the 500 steps are packed into five blocks. Then the curve of success over chunk size: 1, rising to 44 at 100, falling after that.

```math
\pi_\theta(a_{t:t+k}\mid s_t)\ \text{instead of}\ \pi_\theta(a_t\mid s_t),\qquad T_{\text{eff}}=\lceil T/k\rceil
```

**Source:** Sec. IV-A, Fig. 8a (averages over simulated tasks, without temporal ensembling).

## 5. Asking all the time anyway

> A hundred steps without looking? That contradicts the first section. The whole skill was in the feedback.
>
> The solution: ask the network at every step anyway. Each time, it delivers a whole chunk. So for this moment, there's a prediction from just now, one from the step before, and so on. Up to a hundred opinions about the same moment.
>
> Take a weighted average. With weights that fall exponentially. Be careful, though: the oldest prediction gets the largest weight. That sounds the wrong way round. But it makes the movement calm. New observations flow in gradually.
>
> A small example. Four opinions, m equals one half. The weights are forty-six, twenty-eight, seventeen and ten percent. And isn't that averaging, which we've warned against? Yes. But these are predictions from the same network, moments apart. As long as they mean the same movement, their average is that movement. The gain is modest: three percentage points.

**On screen:** diagonal strips of chunks, one below the other. A vertical slice through the current moment, with bars of falling height, the oldest on the left.

```math
a_t=\frac{\sum_iw_i\,\hat a_t^{(i)}}{\sum_iw_i},\quad w_i=e^{-m\,i},\ i=0\ \text{oldest};\qquad m=\tfrac12:\ (0.455,\,0.276,\,0.167,\,0.102)
```

**Source:** Sec. IV-A, Algorithm 2, Fig. 8b. The example is ours; the paper's m isn't given in the text that we read.

## 6. People are inconsistent

> There's one thing left. Ask a person to do the same thing twice. Once they move left around the cup, once right. Sometimes quickly, sometimes hesitantly. The image was the same.
>
> With an average, you hit the cup. That's the old problem. Diffusion Policy solves it by sampling. ACT solves it with a hidden variable.
>
> In training, there's an additional network. It's allowed to see the entire real action sequence, and it sums it up in a small vector, z. Call it the style of this demonstration. "Left, fast." The actual policy gets the image and z. Now its task is unambiguous, and there's nothing left to average.
>
> But when the robot is running, nobody knows the future. So where does z come from? During training, z is charged for. Every bit of information in it costs something. So only what's really necessary goes in. And in operation, you simply set it to zero: the most average style.

**On screen:** two paths around the cup, and the average in the middle. Then the encoder looks at the real path and turns a dial, z. Finally, the encoder is unplugged, and the dial is at 0.

```math
\mathcal L=\underbrace{\|\hat a_{t:t+k}-a_{t:t+k}\|_1}_{\text{reconstruction}}+\beta\,D_{KL}\big(q_\phi(z|a_{t:t+k},\bar o_t)\,\|\,\mathcal N(0,I)\big),\qquad \beta=10
```

**Source:** Sec. IV-B, Algorithm 1. The text says L1; the algorithm box writes MSE. The code should use L1.

## 7. What that makes of the policy

> So in the end, it's a deterministic policy. Same image, same chunk. The variation of the people wasn't reproduced. It was sorted out, and taken away.
>
> How important is that? With perfectly regular, programmed demonstrations: not at all. With human ones: without this variable, success drops from thirty-five percent to two.
>
> And there's another choice that fits here. For the error, they take the absolute value instead of the square. The square leads to the mean. The absolute value leads to the median. If seven people go left and three go right, the mean is somewhere in the middle. The median is on the left. It chooses the majority. That's no substitute for a real distribution. But it's more precise, and in the last millimetre, you can tell.

**On screen:** ten points: seven at −1, three at +1. The mean slides to −0.4, the median stays at −1. Then the bars 35.3 and 2.

```math
\arg\min_c\sum(x_i-c)^2=\text{mean}=-0.4,\qquad \arg\min_c\sum|x_i-c|=\text{median}=-1
```

**Source:** Fig. 8c, Sec. IV-C. The ten points are ours.

## 8. The network, and the results

> Inside, there's a transformer. Four cameras, each through a ResNet. That gives twelve hundred image tokens. Then the fourteen joint angles, and the style. A decoder queries this memory with one hundred slots, one for each future step, and fills in all of them at once. Eighty million parameters. One hundredth of a second per prediction, on an ordinary graphics card.
>
> The results, after fifty demonstrations: open the zip bag, eighty-eight percent. Slot the battery, ninety-six. Open the cup, eighty-four. Put on the shoe and fasten it, ninety-two.
>
> The best other methods don't complete a single one of the real tasks. That comparison isn't entirely fair to today's eyes, because they didn't have chunks. If you give chunks to the others, they get better, too. ACT stays in front, but the main effect belongs to the chunk.
>
> And the velcro: only twenty percent. Black velcro in front of a black background. What the camera can't see, no loop can correct.

**On screen:** the token diagram: 4 × 300 + 2 = 1202 in, 100 × 14 out. Then six small films with their rates.

**Source:** Sec. IV-C, Tables I and II (25 trials each), Fig. 8.

## 9. What it set in motion

> It's hard to overestimate the effect. Chunks are in almost every robot model since: in Diffusion Policy, in Octo, in pi zero. And the design of the robot was published, so that others could rebuild it.
>
> The limits: each task has its own network. It has no language, and nothing it learned about batteries helps with shoes. Anything that takes strength is beyond the small motors.
>
> The next paper puts the robot on wheels. And there, for the first time, it turns out that the old data from the table is worth something for completely new tasks.

**On screen:** the chunk symbol as a stamp on later papers. Then ALOHA rolls out of the picture.

**Source:** Sec. VII, App. F; see [Mobile ALOHA](mobile-aloha.md).

## Maths sheet

**M1. CVAE bound.** log p(a|o) ≥ E_q[log p(a|o, z)] − KL(q(z|a, o) ‖ N(0, I)). L1 corresponds to a Laplace likelihood. β = 10 weights the KL more strongly than the bound.

**M2. KL in closed form.** ½Σ(μ² + σ² − log σ² − 1).

**M3. Reparametrisation.** z = μ + σ·ε in training; z = 0 in operation.

**M4. Ensemble weights.** Normalised w_i = e^{−mi}(1 − e^{−m})/(1 − e^{−mn}). For n = 100 and m = 0.01: from 1.57% (oldest) to 0.58% (newest).

**M5. Average age.** A larger m means more weight on old predictions and more delay. m = 0 is the plain average.

**M6. Is log π available?** The marginal over z has none. In operation, it's a deterministic function. For RL on top, you'd need added noise or another head.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Cameras | 4 × 480 × 640 | Sec. III |
| Backbone | ResNet-18 per camera → 15 × 20 × 512 → 300 tokens | Sec. IV-C |
| Transformer | encoder 4, decoder 7 layers, 512 wide, feedforward 3200, 8 heads, dropout 0.1 | Table III |
| Style encoder | 4 layers, reads [CLS], joints, action sequence | Sec. IV-C |
| z | 32 dimensions in App. C's figure | App. C |
| Output | 100 × 14 absolute joint targets of the leader | Sec. IV-C |
| Loss | L1 + 10·KL | Table III |
| Optimiser | Adam, 1e-5, batch 8 | Table III |
| Training, inference | about 5 h on an RTX 2080 Ti; about 0.01 s | Sec. IV-C |
| Data | 50 demonstrations (100 for velcro), 400–700 steps at 50 Hz | Sec. V-B |
| m, training steps | **not in our extraction** | n/a |

```python
# training
mu, logvar = style_enc(cls, q, a_chunk)
z = mu + (0.5*logvar).exp() * randn_like(mu)
a_hat = policy(images, q, z)                          # [B, 100, 14]
loss = (a_hat - a_chunk).abs()[~pad].mean() + 10 * kl(mu, logvar)

# operation at 50 Hz
B = full((T, T + k, 14), nan)
for t in range(T):
    B[t, t:t+k] = policy(images, q, z=0)
    opinions = B[max(0, t-k+1):t+1, t]                # oldest first
    w = exp(-m * arange(len(opinions)));  act((w[:, None] * opinions).sum(0) / w.sum())
```

**Tests for the future code**
1. The ensemble example gives (0.455, 0.276, 0.167, 0.102).
2. If all chunks are consistent (the same future), the ensemble doesn't change anything.
3. Chunks at the end of an episode are padded, and the padding doesn't count in the loss.
4. Two-mode toy with paths left and right: without z, L1 collapses. With z, training succeeds, and z = 0 gives one of the modes. Watch for posterior collapse.
5. Chunk size 1 and 100 on a task with a pause: with 1, it freezes.

**Start small.** The simulated cube transfer from the authors' code, with 50 scripted demonstrations. Vary only the chunk size.

## Check yourself
1. Why does the ensemble hurt a method like VINN, that looks up real recorded actions?
2. What happens to z if β is far too large? And if β = 0?
3. Your control loop runs at 10 Hz instead of 50. Which chunk size do you try first, and why?
