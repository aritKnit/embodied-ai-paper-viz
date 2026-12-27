# DreamerV3: one set of hyperparameters for everything

**Paper:** Hafner, Pasukonis, Ba, Lillicrap, 2023 (Nature 2025), [arXiv:2301.04104](https://arxiv.org/abs/2301.04104)
**The question:** why does every RL algorithm have to be tuned again for every new task, and how do you get rid of that?
**By the end you can:** implement symlog, two-hot targets, KL balancing and percentile normalisation, and say what each of them protects you from.
**Assumed:** Dreamer. **Built here:** robustness tricks, categorical latents, REINFORCE in imagination. Watch [Dreamer](dreamer.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. A diamond without a teacher

> Minecraft. You land in a forest. In order to find a diamond, you have to fell trees, build a workbench, make a pickaxe out of wood. Then stone. Then find iron, build a furnace, smelt it. Then dig deep down. Twelve stages. For each one, there's one point the first time. Otherwise, nothing.
>
> People need about twenty minutes, if they know how. For an algorithm that tries things at random, it's practically impossible.
>
> Until then, there were solutions that had watched thousands of hours of video of human players. Dreamer version three does it without anything. Only from images and points.
>
> And yet that isn't the most important result. The most important one: it's the same settings with which the algorithm also balances a pendulum, and plays Atari. Nobody turned a dial. How is that possible?

**On screen:** the twelve stages as a staircase. Then a wall of games: pendulum, Atari, robot, Minecraft, all connected to the same small box, "settings".

**Source:** Abstract, Secs. 1 and "Minecraft". 20 minutes is the paper's order of magnitude for experienced players; checked in the paper: "about 20 minutes for experienced human players".

## 2. The real enemy is the scale

> Why does one need to retune at all? Look at the rewards. In one game, there's one point for a hit. In the next, ten thousand. In a third, minus one per second.
>
> The squared error doesn't cope with that. If the critic is off by ten percent, then in the first game that's an error of zero point zero one. In the second, a million. The gradient explodes. So you make the learning rate smaller. And then, in the first game, nothing happens any more.
>
> The usual solution: cut off all rewards at one. But then a gold bar is worth as much as a crumb.
>
> We need a function that leaves small numbers alone, and squeezes large ones. It has to work for negative numbers. And you have to be able to reverse it. The logarithm can almost do that. So we give it a symmetric twin.

**On screen:** three games with their rewards on one axis: 1, 10,000, −1. The squared error as a bar that shoots out of the picture.

**Source:** Section "Robust predictions". The numbers are ours.

## 3. Symlog

> It's called symlog. The sign, times the logarithm of the absolute value plus one. Zero point one becomes zero point zero nine five. Hardly changed. One: zero point six nine. Ten: two point four. A thousand: six point nine. A hundred thousand: eleven and a half.
>
> So the whole range of all the games fits between about minus twenty and plus twenty.
>
> The network learns in this squeezed space. When you need the real number, you apply the inverse. The inputs, sensor values for example, go through the same function. Whether a joint speed is in radians or degrees then hardly matters any more.
>
> It's a small function. But it replaces a decision that people otherwise make for each task: by what do I divide?

**On screen:** the curve: straight around zero, logarithmic outside. The five numbers wander along it.

```math
\text{symlog}(x)=\text{sign}(x)\ln(|x|+1),\qquad \text{symexp}(x)=\text{sign}(x)(e^{|x|}-1)
```

```math
0.1\to0.095,\quad 1\to0.693,\quad 10\to2.398,\quad 1000\to6.909,\quad 10^5\to11.513
```

**Source:** Eqs. 8–9.

## 4. Two-hot: when the return is a gamble

> There's a second problem in the critic. In Minecraft, the same state leads to a return of zero in most cases, and sometimes to one of ten. A network with squared error learns the average. In the symlog space, it's even the wrong average, because the mean of the logarithms isn't the logarithm of the mean.
>
> So let it learn a distribution, once again. Boxes. They're placed so that they're dense near zero, and further and further apart outside.
>
> And what if the target lies between two boxes? Then share it. An example with the boxes zero, one point seven, six point four and nineteen. The target is three. It's closer to one point seven. So it gets seventy-three percent, and six point four gets twenty-seven. If you multiply that out again, you get exactly three.
>
> The trick: the gradient of a cross-entropy never gets larger than about one, no matter how large the reward was. The size is in the boxes, not in the error. That decouples learning from the scale.

**On screen:** the boxes on an axis with growing distances. The target 3 is split onto two neighbours, 0.726 and 0.274. Then two humps: "nothing" and "diamond".

```math
\hat y=\text{softmax}(f(x))^{\!\top}B,\quad B=\text{symexp}(-20..20);\qquad 0.726\cdot1.718+0.274\cdot6.389=3
```

**Source:** Eqs. 10–12. The four boxes are ours: symexp(0, 1, 2, 3).

## 5. Two directions of the KL

> In the model, there was the bridge between eyes open and eyes closed. One KL that did two things at once. The prediction should become better. And the seeing should become more predictable.
>
> In a simple world, you want the first one strongly, and the second one only a little. Otherwise, the model stops looking. In the last version, you had to set the balance per task.
>
> Now they're separated. Twice the same KL, but each time with one side held fixed. For the prediction: weight one. For the seeing: weight zero point one. And below one nat, both are switched off.
>
> And a tiny detail with a large effect. The states are categorical here, dice instead of bells. If a die says "impossible" with total conviction, and it happens after all, the KL is infinite. So mix in one percent of pure chance everywhere. Then no probability is ever smaller than three in ten thousand, for thirty-two faces, and the penalty never larger than about eight.

**On screen:** the spring from the last video is replaced by two with different strengths, each fastened on one side. Then a die with 32 faces and a thin layer of "chance" everywhere.

```math
\mathcal L_{dyn}=\max\!\big(1,KL[\text{sg}(q)\|p]\big),\quad \mathcal L_{rep}=\max\!\big(1,KL[q\|\text{sg}(p)]\big),\quad \mathcal L=\mathcal L_{pred}+1\cdot\mathcal L_{dyn}+0.1\cdot\mathcal L_{rep}
```

**Source:** Eqs. 2–3; 1% uniform mix in Table 4. The bound: ln(32/0.01) = 8.07 per die.

## 6. The policy: back to REINFORCE

> And the actor? In the first version, the gradient ran through the dream. That needs continuous actions. In Minecraft, you choose: jump, hit, open the menu. You can't differentiate through a choice.
>
> So version three goes back to the oldest formula in this series. Advantage times the gradient of the log probability. For everything, including robot arms. In the dream, that isn't expensive, because attempts cost nothing there. The variance that hurts so much in the real world is drowned in a flood of imagined samples.
>
> To this, a bonus for randomness is added. And here comes the problem of the scale again. If the rewards are large, the bonus is meaningless. If they're small, the actor only does random things. That's why the weight of the bonus had to be tuned for every task.

**On screen:** the formula from the foundations video lights up again. Then a balance: advantage on the left, entropy on the right. With large rewards, it tips to one side, with small ones to the other.

```math
\mathcal L(\theta)=-\sum_t\text{sg}\!\Big(\frac{R^\lambda_t-v_\psi(s_t)}{\max(1,S)}\Big)\log\pi_\theta(a_t|s_t)+\eta\,\mathcal H[\pi_\theta(a_t|s_t)],\qquad \eta=3\cdot10^{-4}
```

**Source:** Eq. 6. In our copy the sign before the entropy was garbled: as a loss it must be −η·H, so that entropy is rewarded. Check it in the code.

## 7. Normalising, but not at any price

> So divide the advantages by their typical size. But by which one? The standard deviation is the obvious choice. But think of Minecraft at the beginning. All the returns are practically zero, plus a bit of noise from the critic. If you divide by this tiny spread, you turn noise into huge signals. The actor learns with full conviction from nothing.
>
> So two safeguards. Instead of the standard deviation, they take the distance between the fifth and the ninety-fifth percentile. Rare outliers then don't matter. And: never divide by less than one. Large returns are made smaller. Small ones are left small.
>
> The effect is subtle. As long as there's nothing to be had, the bonus for randomness dominates, and the agent explores. As soon as there's something to be had, the signal takes over. The switch from curiosity to greed happens by itself.

**On screen:** two situations. "Nothing found": returns ±0.02, dividing by 0.02 gives giants, dividing by max(1, S) leaves them small. "Something found": 0 to 800, scaled to 0 to 1.

```math
S=\text{EMA}_{0.99}\big(\text{Per}(R^\lambda,95)-\text{Per}(R^\lambda,5)\big),\qquad \tfrac{A}{\max(1,S)}:\ \ \tfrac{0.02}{1}=0.02,\quad \tfrac{400}{800}=0.5
```

**Source:** Eq. 7. The example values are ours.

## 8. A hundred and fifty tasks

> And then the test on the breadth. Eight very different collections of tasks, more than a hundred and fifty in total. In almost all of them, it's level with or ahead of the specialists that were built for just this collection. On Atari, for example: a median of eight hundred and thirty percent of human performance. PPO, with fixed settings as well, a hundred and eighty.
>
> And the diamond? Every one of the ten runs found at least one during training. The comparison methods: none. But be honest about the size. At the end of the training, there's a diamond in one out of two hundred and fifty episodes. It's a proof that it's possible. It isn't a miner.
>
> And one more thing that you don't take for granted in reinforcement learning. A larger network is simply better. From twelve to four hundred million parameters, without a kink. That was new. Usually, everything becomes unstable. All on one graphics card, in about nine days.

**On screen:** the bars for the collections. Then the staircase to the diamond with 0.4%. Then the curve over the model size, rising.

**Source:** Tables 2, 3, 5, Figs. 5, 6, 9. 0.4% = 1 in 250.

## 9. What does the work?

> They leave each trick out once. None of them is decisive for everything. But for each one, there are tasks where without it, nothing works. The most important is the KL part. Then the normalisation. Then the boxes. That's how robustness looks: not one great idea, but ten small ones, each of which removes a way to die.
>
> And one result for the big question of this cluster. What does the agent mainly learn from? They cut off the gradients: once those of the images, once those of the rewards. Without the images, it falls apart. So most of it comes from learning to predict the world. Not from the reward.
>
> And that leads to the next step. If predicting the world contributes the most, and needs no reward, then why not learn it from all the videos in the world? That's what the next papers try.

**On screen:** a wall of ten small props under a bridge. One after the other is removed; each time, another section falls. Then a bridge to an ocean of videos.

**Source:** Fig. 6, Figs. 17–18; see [Genie](genie.md), [V-JEPA 2](v-jepa-2.md).

## Maths sheet

**M1. Two-hot.** For B_k ≤ y ≤ B_{k+1}: w_k = (B_{k+1} − y)/(B_{k+1} − B_k). Then Σw_iB_i = y exactly.

**M2. Why averages stay right.** The cross-entropy with random two-hot targets learns the mean of the weights, and B is linear in them: ŷ = E[y] (up to the box limits). With symlog and squared error, on the other hand: symexp(E[symlog y]) ≠ E[y].

**M3. Gradient of the cross-entropy.** softmax(f) − w: each component lies between −1 and 1.

**M4. Straight-through.** Sampling z from a categorical distribution, with the gradient z + p − sg(p).

**M5. REINFORCE in the dream.** Unbiased with respect to the model; the critic v is the baseline.

**M6. Policy.** Categorical or Gaussian; log π is needed and available.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Replay, batch | 5e6, 16 × 64 | Table 4 |
| Optimiser | LaProp 4e-5, ε = 1e-20, adaptive gradient clipping 0.3 | Table 4 |
| γ, λ, H | 0.997, 0.95, 15 | Table 4 |
| Loss weights | prediction 1, dynamics 1, representation 0.1, free nats 1 | Eqs. 2–3 |
| Uniform mix | 1% | Table 4 |
| Entropy | 3e-4 | Table 4 |
| Return scale | 5–95%, average 0.99, lower limit 1 | Eq. 7, Table 4 |
| Critic | average copy with 0.98; additional loss on real data 0.3 | Table 4 |
| Networks | RMSNorm, SiLU; 12M to 400M parameters, 200M by default | Tables 3, 4 |
| Number of boxes, dice × faces | **not in our extraction** (255 and 32 × classes in the published code; check) | n/a |

```python
def twohot(y, B):
    k = (searchsorted(B, y, right=True) - 1).clip(0, len(B) - 2)
    w = (B[k+1] - y) / (B[k+1] - B[k])
    return onehot(k) * w + onehot(k+1) * (1 - w)

p = 0.99 * softmax(logits) + 0.01 / n_classes
kl_dyn = clamp(kl(sg(q), p), min=1.0);  kl_rep = clamp(kl(q, sg(p)), min=1.0)

S = 0.99*S + 0.01*(quantile(R, .95) - quantile(R, .05))
adv = sg((R - v) / max(1.0, S))
actor_loss = -(adv * logp(a) + 3e-4 * entropy).mean()
```

**Tests for the future code**
1. symexp(symlog(x)) = x for x between −1e5 and 1e5.
2. two-hot of 3 with the boxes symexp(0..3): (0, 0.7256, 0.2744, 0), expectation 3.
3. Targets 0 (90%) and 10 (10%): the two-hot critic learns about 1, squared error in symlog learns symexp(0.24) ≈ 0.27.
4. The gradient of the critic is the same size for rewards × 1 and × 10,000.
5. The entropy stays high as long as all returns are 0.

**Start small.** Tests 1 to 4 are single functions. Then replace the critic in your PPO with two-hot, and scale the rewards by 1, 100 and 10,000.

## Check yourself
1. Compute test 3 by hand. Why is the difference so large?
2. What would happen with S without the lower limit of one, in a game with no rewards at all?
3. Why is REINFORCE acceptable here, when we complained about its variance everywhere else?
