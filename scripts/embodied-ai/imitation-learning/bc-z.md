# BC-Z: a hundred tasks, and then one that was never shown

**Paper:** Jang, Irpan, Khansari, Kappler, Ebert, Lynch, Levine, Finn, CoRL 2021, [arXiv:2202.02005](https://arxiv.org/abs/2202.02005)
**The question:** can a robot carry out an instruction that isn't in its training data, simply because it's seen enough others?
**By the end you can:** condition a policy with FiLM, choose sensible action targets, and collect corrections at scale.
**Assumed:** ResNets, sentence embeddings. **Built here:** multi-task cloning, FiLM, HG-DAgger.

Lines starting with `>` are narration, spoken word for word.

## 1. The hundred-and-first task

> You've taught a robot a hundred tasks. Put the sponge in the bowl. Push the bottle over. Wipe the tray with the cloth. For each of them, there are a few hundred demonstrations.
>
> Now somebody says: put the grape in the ceramic bowl. It's seen grapes. It's seen the bowl. But this combination, never.
>
> For a classical system, that's a new task, and it needs new data. For a person, it isn't a task at all.
>
> Language models had shown at that time that something can come out of sheer quantity which nobody trained for. The question of this paper is whether that also happens with arms and grippers. The answer is a cautious yes. And the interesting part is how much of it was down to unglamorous details.

**On screen:** a grid of verbs and objects. A hundred fields are green. One in between is empty, with a question mark.

**Source:** Sec. 1. The example instruction is in the style of the paper's held-out tasks.

## 2. The most boring of all methods

> The learning itself is plain imitation. A person controls the arm with a virtual reality controller. The network gets the camera image, and predicts the person's movement. Difference, gradient, done.
>
> We know its weakness. The robot makes a small mistake, and ends up in a state that no demonstration shows. There, it makes a larger one. In the film about Diffusion Policy, we saw this compounding.
>
> The numbers are merciless. One episode here has more than a hundred decisions. If each one goes wrong only one time out of a hundred, then after a hundred steps, about a third of the episodes are still on track.
>
> So even before we get to a hundred tasks, we need something against this. And the answer isn't in the network. It's in the way the data is collected.

**On screen:** the curve 0.99^t with the mark 0.37 at t = 100. A trajectory drifts out of the corridor of demonstrations.

```math
0.99^{100}\approx0.37
```

**Source:** Sec. 1 ("well over 100 decisions per episode"). The one percent is ours and assumes that errors are never corrected.

## 3. The hand on the switch

> The data collection happens in two stages. First, eleven thousand pure demonstrations. A first policy is trained on them.
>
> Then this policy drives. The person watches, with a switch in their hand. When it's about to go wrong, they take over, bring the arm back, and let go again. These corrections are precisely the missing data. How do you get out of a situation that you got yourself into?
>
> Then retrain, and start again. Sixteen rounds, and another fourteen thousand seven hundred episodes.
>
> Is it worth it? They compare fairly, with the same amount of data. All of it demonstrations: twenty-seven percent. Half demonstrations, half corrections: fifty-three. The same number of hours of human work, and twice as good.
>
> And there's a bonus. How often the person has to intervene tells you how good the policy is. You get the evaluation for free, while you're collecting.

**On screen:** the corridor again. The policy leaves it, the hand brings it back, and the way back is painted in as new data. Then two bars: 27 and 53.

**Source:** Sec. 4, Sec. 6.3, Table 4 (single task); 23 against 47 for eight tasks.

## 4. Telling the network what to do

> One network for a hundred tasks. The same image: a table with a cup, a sponge and a bottle. What should it do? That depends on the instruction.
>
> The instruction goes through a ready-made language model. Out comes a vector with five hundred and twelve numbers. Sentences with a similar meaning end up close together.
>
> How does this vector get into the eye? You could simply glue it on at the end. But then the image has already been processed, without knowing what matters. So put it in earlier. For each channel in the image network, the instruction yields two numbers: a factor and a shift.
>
> A channel that reacts to blue sponges is turned up, if the task is about the sponge, and turned down if not. The instruction plays on the mixing desk of the eye. This is called FiLM, and we'll meet it again, in Diffusion Policy, and in R T one.

**On screen:** the ResNet as four blocks with sliders. "Sponge" pushes some sliders up, "bottle" others. The heat map of the image jumps from one object to the other.

```math
\text{FiLM}(F_c)=\gamma_c(z)\,F_c+\beta_c(z)
```

**Source:** Sec. 5.3, Fig. 3. The interpretation of single channels is an illustration.

## 5. Or simply show it

> There's a second way to give an instruction. You do it yourself, in front of the camera. The robot watches the video, and does the same.
>
> For this, they train a second encoder, from videos to the same space with five hundred and twelve dimensions. The video of a person who wipes the table should end up where the sentence "wipe the table" is. The training signal: the angle between the two vectors. If they point in the same direction, the error is zero.
>
> A nice idea. Videos of people are cheap, five to seven times faster to record than with the robot. In all, eighteen thousand of them.
>
> But let's say straight away how it turned out. For known tasks, it works partly. For new ones, hardly at all: four percent. The encoder learned to recognise the hundred tasks. It didn't learn the space in between. Language already brought this order along, from billions of sentences.

**On screen:** the embedding space. Sentences form a tidy map. Videos land on the hundred points, but a new video lands somewhere in no man's land.

```math
\min\ \sum\Big[-\log\pi(a\mid s,z_h)+D_{\cos}(z_h,z_\ell)\Big],\qquad z_h=q(\cdot|w_h),\ \ z_\ell=q(\cdot|w_\ell)
```

**Source:** Sec. 5.1, Eq. 1; Tables 2 and 3; App. B.3. The explanation of the failure is ours, in line with the authors' discussion of overfitting to 100 tasks.

## 6. What exactly should be predicted?

> Now a detail that decides everything. What's the target for the network? The obvious one: the movement up to the next time step. A tenth of a second.
>
> In a tenth of a second, a person who's teleoperating often hardly moves. A millimetre, with a tremor. So most of the targets are almost zero, plus noise. The network learns: stay where you are.
>
> Instead, look further ahead. Go forward in the recording until something has clearly happened. The arm has moved by a certain amount, or the gripper has. This difference is the target.
>
> Try it without: three percent success instead of fifty-two. The same network, the same data, just a different definition of the word "action". If you ever clone a policy yourself, and the robot stands there trembling, think of this number.

**On screen:** the recorded path with dense dots. Next-step targets: tiny arrows in all directions. Adaptive targets: long, clear arrows. The bars 3 and 52.

**Source:** Sec. 5.2, App. C, Table 4. Thresholds: gripper change 0.01, joint movement norm 0.05.

## 7. The loss, and the shape of the policy

> The output: three numbers for the position, three for the rotation, one for the gripper. In addition, the network always predicts the next ten steps. Only the first is carried out. The rest is there so that it learns to plan ahead a little. Chunking, but only as an exercise.
>
> The error for position and rotation is a mixture of squared and absolute. Small errors squared, large ones linear. So a single strange demonstration can't bend everything.
>
> Is that a policy as a distribution? No. For each image, there's exactly one answer. Statistically, it's a distribution with a fixed spread around the output. No log probability with a meaning of its own, and no way to express two options.
>
> They tried the mixture version, with several Gaussians. It wasn't better for them. The next papers are going to solve this quite differently: with discrete tokens, or with diffusion.

**On screen:** the Huber curve: a parabola in the middle, straight lines outside. Then the seven outputs with their weights: 100, 10, 0.5.

```math
\mathcal L=100\,H_1(\Delta xyz)+10\,H_1(\Delta\text{rot})+0.5\,\text{logloss}(g),\quad H_1(e)=\begin{cases}\tfrac12e^2&|e|\le1\\|e|-\tfrac12&\text{else}\end{cases}
```

**Source:** Sec. 5.2, App. D, App. L.

## 8. The hundred-and-first task, again

> So, does it work? Twenty-nine new tasks that weren't in the training. With a sentence as the instruction, twenty-four of them succeeded at least sometimes. Averaged over all of them: thirty-two percent, in the harder scenes, with several other objects around.
>
> You often read forty-four percent. That's the average over the twenty-four that worked at all. Both numbers are in the paper. When you quote it, say which one.
>
> The most instructive comparison is another. Take one task, and a thousand demonstrations for it alone. Success: five percent. The same task in the network that has learned all of them: fifty-two. The other tasks help. Approaching, grasping, lifting, that's similar everywhere. The data for "sponge" also teaches something about "bottle".

**On screen:** 29 fields, 24 of them light up in varying strength. Next to it, the bars 5 and 52: "alone" and "together".

**Source:** Sec. 6.2, Table 2, Table 4.

## 9. The last centimetre

> What goes wrong when it goes wrong? Rarely the understanding. The robot goes to the right object. Then it grasps a centimetre too far to the side. So the language arrives, but the hand is clumsy.
>
> That's an important hint for everything that follows. There are two different problems. Understanding what's meant: that gets better with more tasks, and with larger models. And the precision of the movement: that gets better with better data, a higher rate, and a better representation of actions.
>
> The two branches of this series follow exactly this fork. R T one and its successors scale up the understanding. ALOHA works on the last millimetre.

**On screen:** a failed grasp in slow motion: right object, one centimetre off. The fork: left "what?", right "how precisely?".

**Source:** Table 2 notes, Sec. 7.

## Maths sheet

**M1. FiLM.** γ, β ∈ ℝ^C from a linear layer on z ∈ ℝ⁵¹². Initialise so that γ = 1 and β = 0.

**M2. Cosine distance.** D_cos(a, b) = 1 − a·b/(‖a‖‖b‖). For normalised vectors, it equals ½‖a − b‖².

**M3. Huber.** Gradient: e for |e| ≤ 1, else sign(e). With errors in metres, δ = 1 is never reached, so it's effectively squared error there. Check the units.

**M4. Adaptive target.** N* = min{N > 1: |g_{t+N} − g_t| > 0.01 or ‖q_{t+N} − q_t‖ > 0.05}, a_t = x_{t+N*} − x_t.

**M5. Is there a policy?** Deterministic. It can be read as a Gaussian with fixed σ only for the squared part. No RL ratio possible without adding noise.

**M6. Corrected cloning.** The training distribution moves towards that of the policy: d^data → a mixture of d^expert and d^π. That turns the error growth from about εT² towards εT (DAgger's analysis).

## Build sheet

| Setting | Value | From |
|---|---|---|
| Data | 25,877 robot episodes (11,108 + 14,769), 100 tasks, 12 robots, 7 operators, 125 h; 18,726 human videos | Secs. 1, 4 |
| Network | ResNet-18, FiLM in 4 blocks, heads with 2 × 256 | Secs. 5.1, 5.3 |
| Task vector | 512, universal sentence encoder; N(0, 0.1) noise in training | Sec. 5.1, App. D |
| Video encoder | ResNet-18 on a 4 × 5 grid of 20 frames → 32 → 512, normalised | App. E.1 |
| Loss | Huber (δ = 1) 100 and 10, log loss 0.5 | App. D |
| Auxiliary | 10 future actions, only the first executed | Sec. 5.2 |
| Optimisation | batch 4096, learning rate 5e-3 on a TPU pod | App. D |
| Rate | 10 Hz, inference and control asynchronous | App. A |
| Optimiser, number of steps | **not in our extraction** | n/a |

```python
def action_target(ep, t):
    N = 1
    while t + N + 1 < len(ep):
        N += 1
        if abs(ep.g[t+N] - ep.g[t]) > 0.01 or norm(ep.q[t+N] - ep.q[t]) > 0.05: break
    return pose_delta(ep.x[t], ep.x[t+N]), ep.g[t+N]

z = sentence_encoder(text) + 0.1 * randn(512)        # 0.1 taken as σ; the paper writes N(0, 0.1)
pred = net(img, z)                                    # [10, 7]
loss = 100*huber(xyz) + 10*huber(rot) + 0.5*bce(grip)

# collecting
if switch.pressed(): act(human()); log(expert=True)
else:                act(policy(img, z)); log(expert=False)   # train only on expert=True steps
```

Training only on the human's steps is the usual HG-DAgger rule; check Sec. 4 for how BC-Z marks the segments.

**Tests for the future code**
1. FiLM at its initial values leaves the ResNet's output unchanged.
2. On a slow, trembling recording, the adaptive targets have a much better ratio of mean to spread than next-step ones.
3. Cosine distance of identical vectors 0, of opposite ones 2.
4. Toy with 3 verbs × 4 objects, one combination left out: compare one-hot task ids with compositional embeddings. One-hot can't solve it.
5. The intervention rate falls over the rounds.

**Start small.** A 2-D table with coloured blocks and the commands "push" and "circle". Leave out one colour–verb pair.

## Check yourself
1. Why can a one-hot code for the task never succeed on a new task?
2. With 50% corrections, the data shows many bad situations. Why doesn't the policy learn to get into them?
3. Your robot stops in front of every object and trembles. Name two causes from this script.
