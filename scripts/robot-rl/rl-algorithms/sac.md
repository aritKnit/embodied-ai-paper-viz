# SAC: be as random as you can afford

**Paper:** Haarnoja, Zhou, Abbeel, Levine, ICML 2018, [arXiv:1801.01290](https://arxiv.org/abs/1801.01290)
**The question:** can we reuse old data like DDPG, without its brittleness?
**By the end you can:** derive the soft value function, train a squashed Gaussian through its samples, and explain what the reward scale really controls.
**Assumed:** Q-functions, KL divergence, the reparameterisation trick from VAEs. **Built here:** maximum-entropy RL, soft policy iteration. Watch [DDPG](ddpg.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Same code, five seeds

> Take DDPG. Same task, same settings. Run it five times, and change only the random seed. One run walks beautifully. One hops on the spot. One falls over for three million steps.
>
> That's a serious problem. If the seed decides the outcome, then you can't tell whether your new idea helped. And you certainly can't tune anything on real hardware.
>
> And yet DDPG had the one property we wanted. It learns from old data. PPO is stable, and throws its data away. So on one side we have stable and wasteful. On the other, efficient and fragile.
>
> Let's look at where the fragility comes from, and remove it.

**On screen:** a 2×2 chart with axes "reuses data" and "stable across seeds". PPO and DDPG sit in opposite corners. The top right is empty.

**Source:** Sec. 1 for the trade-off; Sec. 5.1 for DDPG's failures on Ant and Humanoid. The five-run story is an illustration.

## 2. The sharp point

> DDPG's actor is a point. For each state, one action: the one the critic likes best at the moment.
>
> Two actions are nearly equal. The critic gives one a value of one, the other zero point nine. The critic is still learning, so a difference of a tenth is noise. But the actor commits completely to the first. All new data comes from there. The second is never tried again, so its estimate is never corrected.
>
> We've seen the other effect as well. The point seeks out the critic's errors, because the largest error looks like the best action.
>
> Exploration noise was glued on from outside, to patch this. What if the randomness came from inside? What if the objective itself told the policy: don't commit further than the evidence supports?

**On screen:** two bars, 1.0 and 0.9. DDPG's dot jumps onto the first; the second bar greys out as "never revisited". Then its value quietly turns out to be 1.2.

**Source:** our example. The paper discusses DDPG's brittleness in Secs. 1–2.

## 3. Pay for keeping options open

> Here's the change. Reward the policy for what it achieves, and also for being random. At each step, add the entropy of the policy, times a weight, alpha.
>
> Now what's the best policy in a single state? Maximise the average value, plus entropy. The answer is neat: choose each action with a probability proportional to e to the Q over alpha. A softmax, or for continuous actions, the same shape as a density.
>
> Put in our two actions, with values one and zero point nine. With alpha one, you choose them fifty-two and forty-eight percent of the time. Nearly equal value, nearly equal probability. Reasonable. If one action were clearly terrible, it would almost vanish.
>
> So the policy follows the critic's confidence. It gives up on actions that are clearly bad, and keeps the ones that are close. The paper mentions that this also captures several ways of doing nearly the same thing.

**On screen:** the two bars turn into a probability split of 0.525 / 0.475. Drag the second Q down, and its share melts away smoothly.

```math
J(\pi)=\sum_t\mathbb E\big[r(s_t,a_t)+\alpha\,\mathcal H(\pi(\cdot|s_t))\big],\qquad \pi^*(a|s)\propto e^{Q(s,a)/\alpha}
```

**Source:** Eq. 1, Sec. 3.2, Eq. 4. The two-action numbers are ours.

## 4. The dial hidden in the reward

> Let's turn the dial. In this paper, alpha is fixed at one, and they scale the reward instead. It's the same thing.
>
> Multiply the values by five. The split becomes sixty-two to thirty-eight. By twenty: eighty-eight to twelve. The larger the reward, the less the entropy matters, and the sharper the policy.
>
> That gives you a warning. In ordinary reinforcement learning, multiplying the reward by ten changes nothing about the best behaviour. Here it changes the behaviour. Too small, and the robot is nearly uniform, and ignores the task. Too large, and it's almost deterministic, and gets stuck early.
>
> The authors say that this is the one hyperparameter you have to tune. Five for most of their robots, and twenty for the humanoid. A later paper by the same group removes it, by adjusting alpha automatically so that the entropy stays at a target. Today, everybody uses that version.

**On screen:** a slider "reward scale" at 1, 5, 20 with splits 52/48, 62/38, 88/12. Below, a robot sketch: aimless, walking, stuck.

**Source:** Sec. 5.2, Fig. 3b, Table 2. Automatic tuning is from the follow-up, [arXiv:1812.05905](https://arxiv.org/abs/1812.05905).

## 5. Values that include the future's freedom

> We need a critic for this new objective. Start with the value of a state. It's the average Q under the policy, plus the entropy. Written another way: the average of Q minus log pi.
>
> For the best policy, this has a closed form: the logarithm of the sum of e to the Q. Check it with our numbers. The average value is zero point nine five two. The entropy is zero point six nine two. Together: one point six four four. And the log of the sum is one point six four four.
>
> It's called a soft maximum. It's a little higher than the true maximum, and the extra is what it's worth to have options. A state with two good exits is worth more than a state with one.
>
> The Bellman equation then looks as before. Reward, plus discounted value of the next state. Only now it's the soft value.

**On screen:** two exits from a corridor against one. The bar for E[Q] = 0.952 stacks with the entropy 0.692 and reaches the log-sum-exp line at 1.644.

```math
V(s)=\mathbb E_{a\sim\pi}\big[Q(s,a)-\log\pi(a|s)\big],\qquad Q(s,a)=r+\gamma\,\mathbb E_{s'}[V(s')],\qquad V^*(s)=\log\!\int e^{Q(s,a)}da
```

**Source:** Eqs. 2–3 with α = 1. The numbers are ours. Lemma 1 proves convergence of this evaluation in the tabular case.

## 6. The policy we can sample

> The ideal policy is e to the Q. But for a neural network Q, we can't sample from that. We've met this wall before, in Diffusion Policy: an energy without its normalising constant.
>
> Here the choice is pragmatic. Pick a family we can sample from, a Gaussian, and make it as close to the ideal as possible, in KL divergence. Write it out, and the unknown constant doesn't depend on our policy. So it drops out of the gradient.
>
> What remains is simple. Make log pi minus Q small, on average. High value, and high entropy.
>
> We need the gradient of an average, where the average is taken over samples from the thing we're changing. Reparameterise. Draw standard noise, and compute the action as mean plus sigma times noise. Now the action is a differentiable function of the weights, and the gradient flows from Q, through the action, into the network. It's DDPG's gradient, with a cloud of points instead of one.

**On screen:** the target density e^Q with two humps. A Gaussian settles onto one of them. Then noise dots pass through μ + σε, and gradient arrows push each dot uphill while the entropy term pushes them apart.

```math
J_\pi(\phi)=\mathbb E_{s,\,\varepsilon}\big[\log\pi_\phi(f_\phi(\varepsilon;s)|s)-Q(s,f_\phi(\varepsilon;s))\big],\qquad a=f_\phi(\varepsilon;s)
```

**Source:** Eqs. 4, 10–13. This direction of the KL prefers to cover one mode well, so a single Gaussian doesn't keep two distant modes.

## 7. A detail that breaks implementations

> Motors have limits, and a Gaussian doesn't. So squash the sample with a hyperbolic tangent, and the action stays between minus one and one.
>
> But squashing changes probabilities. Near the edges, a wide range of the raw value is packed into a thin slice of action. So the density there is higher, and we need the density, because the objective contains log pi.
>
> Do one number. The raw sample is zero point five, from a standard Gaussian. Its log density is minus one point zero four. The action is the tanh, zero point four six. Subtract the log of one minus the action squared. That adds zero point two four. So the log probability of the action is minus zero point eight zero.
>
> Forget that correction, and the code still runs. But the entropy is wrong, and it's most wrong when actions saturate. The policy learns to live at the limits. If your SAC agent slams its joints against their stops, look here first.

**On screen:** the u-axis with a Gaussian, mapped through tanh onto the a-axis. Equal bins in u become squeezed near ±1 and rise. The running sum: −1.044 + 0.240 = −0.804.

```math
a=\tanh(u),\qquad \log\pi(a|s)=\log\mathcal N(u;\mu,\sigma^2)-\sum_i\log\big(1-\tanh^2(u_i)\big)
```

**Source:** App. C, Eqs. 20–21. The numbers and the failure description are ours.

## 8. Two critics, and one step

> What about the critic's errors? The policy is less greedy, so it's less attracted to them. But it still climbs.
>
> So train two critics, independently, on the same data. Whenever a value is needed, take the lower one. An accidental spike in one is unlikely to be in the other, at the same place. The estimate is now slightly pessimistic, which is much safer than optimistic. The authors took this from work published the same year. It speeds up learning, especially on the hard tasks.
>
> Then the loop is short. Take one step in the world, and store it. Draw two hundred and fifty-six old transitions. One gradient step for the critics, one for the policy, and move the slow target by half a percent. One step of world, one step of learning.
>
> Compare the budgets. For a million environment steps, this makes a million updates with large batches. PPO makes about a hundred and fifty thousand, with small ones. The data is precious here, and compute isn't.

**On screen:** two critic curves with spikes in different places; their minimum is smooth. Then the loop, with the counters "world: 1" and "learning: 1" ticking together.

**Source:** Sec. 4.2, Algorithm 1, Table 1. Two critics follow Fujimoto et al. (2018). The PPO count comes from the PPO script.

## 9. The evidence

> Six simulated robots, five seeds each. On the easy ones, SAC is about as good as the others. The hard ones separate them. On the ant and on both humanoids, DDPG makes no progress at all. SAC learns them.
>
> The cleanest experiment removes one thing: the randomness. They train a deterministic variant on a humanoid with twenty-one actuators. Some seeds work, and others don't. With the stochastic policy, the seeds agree. That's the claim of the paper, in one plot.
>
> And one practical result. Train with randomness, but test without it. Taking the mean action usually gives a higher score. The randomness was for learning, not for performing.

**On screen:** two fans of learning curves on Humanoid (rllab): deterministic, spread wide; stochastic, tight. Then the mean action drawn at the centre of the cloud.

**Source:** Secs. 5.1–5.2, Figs. 1–3. The paper reports curves only, so draw labelled sketches without invented values.

## 10. Where it leaves us

> What isn't solved? The policy is still one Gaussian, so when there are two very different good solutions, it has to pick one. The critic is still a bootstrapped guess, and all of this assumes that new data keeps arriving to correct it. Take away the fresh data, and give it only a fixed log file, and this method falls apart. That's the subject of the offline reinforcement learning scripts.
>
> But the efficiency changed what was possible. A follow-up trained a real four-legged robot to walk in about two hours. And much of today's learning directly on hardware uses this algorithm as its core.
>
> The lesson: uncertainty isn't something to add as noise at the end. Put it in the objective, and exploration and stability come from the same term.

**On screen:** the empty corner of the opening chart fills with "SAC". Then the replay buffer's input is cut, and the critic starts to drift: a teaser.

**Source:** the two-hour quadruped result is from the follow-up, arXiv:1812.05905. See the SERL script for learning on hardware.

## Maths sheet

**M1. Soft-optimal policy.** Maximise E_π[Q] + αH(π) subject to ∫π = 1: π* = exp(Q/α)/Z, and the maximum is α log Z.

**M2. Scale equivalence.** Rewards multiplied by c with α = 1 give the same policy as α = 1/c with the original rewards.

**M3. Improvement.** If π_new minimises KL(π ‖ exp Q^{π_old}/Z), then Q^{π_new} ≥ Q^{π_old} everywhere (Lemma 2, finite action set).

**M4. Losses in the paper (with a separate V network).**
- J_V = ½(V(s) − [min_i Q_i(s, ã) − log π(ã|s)])², with ã sampled now from π, not taken from the buffer.
- J_Q = ½(Q_i(s, a) − r − γV̄(s′))²
- J_π = log π(ã|s) − min_i Q_i(s, ã)

**M5. The modern form drops V.** y = r + γ(1 − terminal)[min_i Q̄_i(s′, a′) − α log π(a′|s′)], with a′ ~ π(·|s′). This is the follow-up's version, and it's what most code uses.

**M6. Automatic temperature (follow-up).** Minimise over α: E[−α(log π(ã|s) + H̄)], with target entropy H̄ = −dim(A).

**M7. Stable tanh correction.** log(1 − tanh²u) = 2(log 2 − u − softplus(−2u)). Use this instead of log(1 − a² + 1e-6).

**M8. Is log π available?** Yes, exactly, for actions the policy just sampled. For a stored action, you'd first need atanh(a), which is unstable near ±1. SAC never needs that.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Networks | 2 hidden layers × 256, ReLU, for all | Table 1 |
| Adam learning rate | 3e-4 | Table 1 |
| γ | 0.99 | Table 1 |
| Replay | 1e6 | Table 1 |
| Batch | 256 | Table 1 |
| τ | 0.005, every step | Table 1 |
| Gradient steps per env step | 1 | Table 1 |
| Reward scale | 5 (hopper, walker, cheetah, ant), 20 (Humanoid-v1), 10 (Humanoid rllab) | Table 2 |
| Hard-update variant | copy every 1000 steps, 4 gradient steps (1 for humanoids) | Table 1 |
| Log-std limits | **not stated in the paper**. Common: clamp to [−20, 2] | our note |
| Random steps before learning | **not stated in the paper**. Common: 10,000 | our note |

```python
def sample(s):
    mu, log_std = net(s); log_std = log_std.clamp(-20, 2)
    u = mu + log_std.exp() * randn_like(mu)
    a = tanh(u)
    logp = normal_logpdf(u, mu, log_std).sum(-1) - (2*(log(2) - u - softplus(-2*u))).sum(-1)
    return a, logp

S, A, R, S2, D = buf.sample(256)
with no_grad():
    a2, lp2 = sample(S2)
    y = R + gamma*(1 - D)*(minimum(Q1t(S2, a2), Q2t(S2, a2)) - alpha*lp2)
q_opt.step(mse(Q1(S, A), y) + mse(Q2(S, A), y))
a, lp = sample(S)
pi_opt.step((alpha.detach()*lp - minimum(Q1(S, a), Q2(S, a))).mean())
alpha_opt.step(-(log_alpha * (lp + target_entropy).detach()).mean())     # follow-up version
soft_update(Q1t, Q1, 0.005); soft_update(Q2t, Q2, 0.005)
```

**Tests for the future code**
1. u = 0.5, N(0, 1): log π(a) = −0.8037.
2. Integrate exp(log π(a)) over (−1, 1) numerically: it must be 1.
3. One-state problem with Q = (1, 0.9): policy 0.525 / 0.475 at α = 1, and 0.881 / 0.119 at α = 1/20.
4. One-state soft value: E[Q] + H = log(e¹ + e^0.9) = 1.6444.
5. During the policy step, critic weights don't change; during the critic step, nothing flows through y.

**Start small.** Pendulum, then HalfCheetah. Log the entropy, α and mean Q beside the return. If the entropy collapses in the first thousand steps, check test 1.

## Check yourself
1. Two states give the same best reward, but one has ten good actions and the other has one. Which does SAC prefer, and when is that harmful?
2. You change your reward from metres to centimetres. What happens to SAC with fixed α, to DDPG, and to SAC with automatic α?
3. Why does SAC need no importance ratio to use old data, when PPO does?
