# PPO: the trust region in one line

**Paper:** Schulman, Wolski, Dhariwal, Radford, Klimov, 2017, [arXiv:1707.06347](https://arxiv.org/abs/1707.06347)
**The question:** can we reuse a batch many times without wrecking the policy, using nothing but ordinary gradient descent?
**By the end you can:** explain what the clip stops and what it doesn't, and write the full training loop with the paper's settings.
**Assumed:** the policy gradient, advantages, Adam. **Built here:** importance ratios, clipping, the bookkeeping of a PPO run. Watch [Policies and the one gradient](../../foundations/policy-math.md) and [TRPO](trpo.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. One update for all that data

> A robot in simulation runs for two thousand steps. We compute a gradient, take one step, and throw all of it away. Then we do it again.
>
> It feels wasteful, and it is. In supervised learning we'd go over the same data for many epochs. Why not here?
>
> Because the gradient we computed belongs to the policy that collected the data. After one update, that policy no longer exists. After ten updates, the data describes a stranger.
>
> TRPO took one careful step per batch, with conjugate gradients and a line search. The step was good. But it's still one step per batch, and the machinery is heavy. We'd like to take hundreds of cheap ones. What stops us?

**On screen:** a batch bar of 2,048 steps feeds a single tiny update arrow, then falls into a bin. Repeat. A counter shows "used once".

**Source:** Sec. 1.

## 2. Attempt one: just keep going

> First, correct for the mismatch. The data came from the old policy, and we want to evaluate the new one. So weight every sample by a ratio: how likely is this action now, over how likely it was then. If the new policy would do it twice as often, count it twice.
>
> This is importance sampling, and it's a sound way to reuse data. So take that objective, and run many epochs of gradient ascent on it.
>
> The authors tried this. They scored it so that zero means a random policy. It got minus zero point three nine. Worse than random. All the learning made the robot worse than no learning.
>
> Let's see why, with one sample.

**On screen:** the ratio as a weight on each dot of a scatter of actions. Epochs tick up while the ratio histogram spreads from a spike at 1 to a wide smear. The score bar drops below zero.

```math
r_t(\theta)=\frac{\pi_\theta(a_t\mid s_t)}{\pi_{\text{old}}(a_t\mid s_t)},\qquad L^{CPI}(\theta)=\hat{\mathbb E}_t\big[r_t(\theta)\,\hat A_t\big]
```

**Source:** Eq. 6, Table 1 ("no clipping or penalty").

## 3. One good sample, too much faith

> Our policy is a Gaussian with mean zero and standard deviation one. We sampled an action, one, and it turned out better than expected. Advantage: plus one.
>
> The objective is now the ratio itself. How do we make it larger? Slide the mean towards one. The ratio climbs. At a mean of one, it's one point six five, the most this can reach by moving the mean. But if the standard deviation can shrink as well, there's no limit. A narrower and narrower spike on that one action makes the ratio as large as you like.
>
> So the optimiser bets everything on a single lucky sample. It isn't a bug. It's exactly what we asked for. The advantage was a noisy estimate from one visit, and we treated it as a fact to be exploited.
>
> The objective needs to say: thank you, that's enough.

**On screen:** the bell curve slides toward a = 1 while the ratio meter climbs to 1.65. Then σ shrinks, the curve spikes, and the meter runs off the scale.

```math
r(\mu)=e^{\mu-\mu^2/2}\quad(\sigma=1,\ a=1),\qquad \max_\mu r=e^{1/2}\approx1.65
```

**Source:** our example.

## 4. Attempt two: charge for it

> TRPO's theory suggests charging for the change. Subtract the KL divergence, times a coefficient, beta. That's an ordinary loss, so ordinary gradient descent works.
>
> But which beta? The authors tried a range from zero point three to ten. All of them learn something, and none of them is best. The right price depends on the problem, and it changes during training.
>
> So let it adapt. After each round, measure the KL. If it's well below target, halve beta. If it's well above, double it. It's a crude thermostat, and it works reasonably. Its best score is zero point seven four, against zero point seven two for the best fixed price.
>
> But there's something simpler.

**On screen:** a thermostat loop on β. The KL trace overshoots the target band, β doubles, and it comes back.

```math
L^{KLPEN}=\hat{\mathbb E}_t\big[r_t\hat A_t-\beta\,KL\big],\qquad \beta\leftarrow\begin{cases}\beta/2 & d<d_{\text{targ}}/1.5\\ 2\beta & d>1.5\,d_{\text{targ}}\end{cases}
```

**Source:** Sec. 4, Eq. 8, Table 1.

## 5. The clip

> Instead of charging for going too far, stop paying for it.
>
> Take the ratio, and clip it between zero point eight and one point two. Now go back to our lucky sample. As the mean slides towards one, the objective rises, until the ratio reaches one point two. That happens at a mean of about zero point two. After that the objective is flat. No slope, no gradient, no reason to go on.
>
> And look at what we got for free. If the standard deviation had been a tenth, the ratio would have hit one point two after moving only a tenth as far. The limit is set in probabilities, not in weights. It's TRPO's lesson, without the matrix.
>
> At that point the KL is about zero point zero two, by the way. The same order as TRPO's budget. So a clip of zero point two is a trust region in disguise, one sample at a time.

**On screen:** the objective against μ: a curve rising to 1.2 at μ = 0.203, then flat. The bell curve stops there. Repeat with σ = 0.1: same picture, x-axis ten times finer.

```math
L^{CLIP}(\theta)=\hat{\mathbb E}_t\Big[\min\big(r_t\hat A_t,\ \text{clip}(r_t,1-\epsilon,1+\epsilon)\,\hat A_t\big)\Big],\quad \epsilon=0.2
```

**Source:** Eq. 7, Fig. 1. The worked example is ours.

## 6. Four cases, and one surprise

> Why the minimum? Go through the cases. Two signs of the advantage, and two directions of the ratio.
>
> Good action, ratio too high: flat. We've been rewarded enough. Bad action, ratio too low: flat. We've avoided it enough. Those are the two places where the policy went the right way, too far.
>
> Good action, ratio too low. Bad action, ratio too high. Here the policy has gone the wrong way, and the gradient stays fully alive. The minimum always picks the more pessimistic number, so mistakes stay visible.
>
> Now the surprise. The clip doesn't hold the policy inside the box. It removes the reward for leaving. One large minibatch step, or pressure from other samples that share the same weights, can still carry the ratio to one point five, and nothing in this term pulls it back. That's why people who run PPO watch the KL during training, and often stop the epochs early when it grows.

**On screen:** a 2×2 grid of small plots, A > 0 and A < 0 against r above and below 1. Flat regions in grey, live gradients in green. Then a dot jumps past 1.2 on momentum and stays there.

| | r < 0.8 | 0.8–1.2 | r > 1.2 |
|---|---|---|---|
| Â > 0 | gradient | gradient | **flat** |
| Â < 0 | **flat** | gradient | gradient |

**Source:** Sec. 3, Figs. 1–2. Early stopping on KL is common practice and isn't in this paper.

## 7. The whole policy, and the whole loss

> Now the pieces you'd code. For the simulated robots, the policy is a network with two hidden layers of sixty-four units, and it outputs the mean of a Gaussian. The standard deviations are free parameters that don't depend on the state. The log probability is exact, so the ratio is exact: subtract two log probabilities, and exponentiate.
>
> A second network of the same shape predicts the value of a state. It's trained by squared error against what actually happened. Its only job is to make the advantages less noisy.
>
> If the policy and the value function share a network, which they do on Atari, the two losses are added. There's also a small bonus for entropy, so that the policy doesn't become certain too early. On the robot tasks they use neither: separate networks, and no bonus.
>
> And everything is first order. Compute the loss, call backward, step Adam. TRPO needed pages. This is a few lines on top of a plain policy gradient.

**On screen:** two MLPs, π and V. The loss assembles from three coloured blocks; the entropy and sharing blocks grey out for MuJoCo and light up for Atari.

```math
L=\hat{\mathbb E}_t\Big[L^{CLIP}_t-c_1\big(V_\theta(s_t)-V_t^{\text{targ}}\big)^2+c_2\,\mathcal H[\pi_\theta](s_t)\Big]
```

**Source:** Eq. 9, Sec. 6.1, Table 5.

## 8. Count a run

> Let's count one training run, because the numbers show what we gained.
>
> Collect two thousand and forty-eight steps. Compute advantages with G A E. Split into minibatches of sixty-four. That's thirty-two minibatches. Go through them ten times. Three hundred and twenty gradient steps, from one batch. TRPO took one.
>
> A million steps of experience gives four hundred and eighty-eight batches. So about a hundred and fifty-six thousand small updates. Each sample is used ten times, and then it's gone.
>
> That's better than once. But it's still on-policy: yesterday's data is worthless. On a real robot running at twenty hertz, a million steps is about fourteen hours of motion. For one task, in the best case. That's why PPO became the workhorse of simulation, where you can run thousands of robots at once, and rarely the choice on hardware.

**On screen:** a timeline of one iteration: 2,048 collected, then a 32 × 10 grid of minibatches filling. A run counter reaches 488. Then a clock: 1M steps at 20 Hz = 13.9 h.

**Source:** Table 3 for T, epochs and minibatch size. The totals and the 20 Hz conversion are ours.

## 9. The evidence

> The first test compares the objectives themselves, on seven simulated robot tasks with three seeds each. A score of one is the best result among the settings. Clipping at zero point two gets zero point eight two. The best adaptive penalty gets zero point seven four. No constraint at all: minus zero point three nine.
>
> Look also at the sensitivity. Clip at zero point one, two or three, and you stay between zero point seven and zero point eight two. You don't need to get it exactly right.
>
> On forty-nine Atari games it's more nuanced. Judged by average reward over all of training, PPO wins thirty games, and its closest rival, ACER, eighteen. Judged only by the final hundred episodes, ACER wins twenty-eight and PPO nineteen. So PPO learns fast. It doesn't always finish highest. The simple method is competitive, and that was enough.

**On screen:** a bar chart of Table 1, with the negative bar hanging below zero. Then two stacked bars for the Atari wins that swap order when the metric changes.

**Source:** Table 1 (7 tasks × 3 seeds, 1M steps), Table 2.

## 10. What to remember

> What's missing? There's no guarantee of any kind. The clip is a heuristic that happens to be good. The method is still hungry for fresh data. And it learns only from its own attempts, never from a demonstration, or from last week's logs.
>
> But count how often you'll meet it. The adaptation policy in RMA, the walking robots in Legged Gym, the hand that turned a cube: all of them are PPO, with a lot of simulation behind it.
>
> The idea in one sentence: don't punish the policy for changing. Just stop rewarding it once it has changed enough.
>
> The other road is to keep every sample ever collected and learn from all of it. For that we need a critic we can trust far more than this one. That's the family that starts with DDPG.

**On screen:** the flat top of the clip curve as the closing image. Two roads branch: "fresh data, simple" and "old data, needs a critic".

**Source:** our synthesis. See the RMA, Legged Gym and Dactyl scripts.

## Maths sheet

**M1. Ratio.** r = exp(log π_θ(a|s) − log π_old(a|s)). Store log π_old at collection time. Never recompute it.

**M2. Gradient of the clipped term.** ∇L = r·Â·∇log π_θ when unclipped or on the pessimistic side, and 0 otherwise. At the first minibatch, r = 1, so it equals the plain policy gradient.

**M3. Where the clip bites** for a 1-D Gaussian mean shift with a − μ_old = σ: r = exp(δ − δ²/2) with δ = Δμ/σ. r = 1.2 at δ = 1 − √(1 − 2 ln 1.2) = 0.2029, where KL = δ²/2 = 0.0206.

**M4. Pessimism.** L^CLIP ≤ L^CPI for every sample, with equality near r = 1.

**M5. Advantages.** GAE as in the foundation script, Eqs. 11–12. The value target is Â + V_old.

**M6. KL estimate for monitoring.** mean((r − 1) − log r) is non-negative and less noisy than mean(−log r). This is common practice, not in the paper.

## Build sheet

| Setting | MuJoCo | Atari | From |
|---|---|---|---|
| Horizon T | 2048 | 128 | Tables 3, 5 |
| Actors N | 1 (implied) | 8 | Tables 3, 5 |
| Epochs K | 10 | 3 | Tables 3, 5 |
| Minibatch | 64 | 32 × 8 | Tables 3, 5 |
| Adam step size | 3e-4 | 2.5e-4 × α | Tables 3, 5 |
| γ, λ | 0.99, 0.95 | 0.99, 0.95 | Tables 3, 5 |
| Clip ε | 0.2 | 0.1 × α | Tables 1, 5 |
| c₁, c₂ | n/a (separate networks, no bonus) | 1, 0.01 | Sec. 6.1, Table 5 |
| Networks | MLP 64–64, tanh, Gaussian with state-independent std | as Mnih et al. 2016 | Sec. 6.1 |

α falls linearly from 1 to 0 over training. For large-scale simulation, Table 4 (Roboschool): T = 512, 15 epochs, minibatch 4096, 32 or 128 actors, log-std annealed from −0.7 to −1.6.

**Not stated in the paper, but in almost every implementation:** advantage normalisation, observation and reward normalisation, orthogonal initialisation, gradient-norm clipping, value-loss clipping. Add them one at a time, and log which ones you use.

```python
for it in range(total_steps // (N * T)):
    roll out T steps in N envs: store obs, act, logp_old, r, v, terminated, done
    adv, v_targ = gae(...)                              # foundations/policy-math.md
    for epoch in range(K):
        for mb in shuffled_minibatches(M):
            logp  = pi(mb.obs).log_prob(mb.act).sum(-1)
            ratio = (logp - mb.logp_old).exp()
            a     = (mb.adv - mb.adv.mean()) / (mb.adv.std() + 1e-8)
            pg    = torch.min(ratio * a, ratio.clamp(1 - eps, 1 + eps) * a).mean()
            vf    = (V(mb.obs) - mb.v_targ).pow(2).mean()
            (-(pg - c1 * vf + c2 * entropy)).backward(); adam.step()
        log approx_kl; optionally break if approx_kl > 0.02      # our addition
```

**Tests for the future code**
1. In the first minibatch of every iteration, the ratio is exactly 1 for all samples. If not, logp_old or the observation normaliser is wrong.
2. One-sample toy (σ = 1, a = 1, Â = 1): plain gradient ascent on μ with small steps stops at 0.203.
3. For Â < 0 and r = 1.5 the gradient is non-zero. For Â > 0 and r = 1.5 it's zero.
4. 1M steps with T = 2048, M = 64, K = 10 gives 488 iterations and 156,160 Adam steps.
5. Remove the clip and use 10 epochs: the KL should grow from epoch to epoch.

**Start small.** Pendulum or CartPole with one environment. Then turn off the clip, and plot the ratio histogram per epoch: it's the film's section 2, on your own data.

## Check yourself
1. All advantages in a minibatch are positive before normalisation. What does normalisation do to the worst of them, and is that what you want?
2. You raise the epochs from 10 to 50. Which of the four cases in section 6 becomes common, and what happens to the effective learning rate?
3. Could you run PPO on a Diffusion Policy? Which quantity in M1 is missing, and what could replace it?
