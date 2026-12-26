# Policies and the one gradient behind them

**Watch or read this first.** It builds the maths the paper scripts reuse: policy, return, policy gradient, advantage, PPO, and how cloning fits in.
**The question:** the reward comes from a world we can't differentiate. How do we still get a gradient?
**By the end you can:** derive the policy gradient, compute an advantage by hand, and write PPO's loss from memory.
**Assumed:** expectation, the chain rule, Gaussians. **Built here:** everything about RL.
**Sources:** PPO, [arXiv:1707.06347](https://arxiv.org/abs/1707.06347) (cited by equation number). The rest is standard material. Toy examples are ours.

Lines starting with `>` are narration, spoken word for word.

## 1. What a policy is

> A policy is a conditional probability distribution. Give it a state, and it returns a distribution over actions. We write pi of a, given s. The parameters, theta, are the network's weights.
>
> Why a distribution, and not just an action? Two reasons. Sometimes several actions are right. And to learn from trial and error, the robot has to try something it isn't sure about.
>
> For a robot with twelve joints, the usual choice is a Gaussian. The network outputs twelve means. A separate standard deviation says how widely to explore. Sample from it, and that's your action.

**On screen:** state vector → network → 12 bell curves. One sample drops from each curve and becomes a joint target.

```math
a_t \sim \pi_\theta(\cdot\mid s_t)=\mathcal N(\mu_\theta(s_t),\sigma^2 I),\qquad \log\pi_\theta(a\mid s)=-\sum_i\frac{(a_i-\mu_i)^2}{2\sigma_i^2}-\sum_i\log\sigma_i+\text{const}
```

## 2. What we maximise

> Run the policy. State, action, reward, next state, and so on. That's a trajectory, tau. Its return is the sum of rewards, with later ones discounted by gamma.
>
> The objective, J, is the average return over trajectories. Theta changes J by changing which trajectories happen.
>
> And here's the difficulty. Between our action and the reward sits the world: contact, friction, a gearbox. We can't backpropagate through a floor.

**On screen:** loop of policy and world. A backward-flowing gradient arrow hits the "world" box and stops.

```math
J(\theta)=\mathbb E_{\tau\sim p_\theta}\Big[\sum_{t}\gamma^t r_t\Big],\qquad p_\theta(\tau)=p(s_0)\prod_t \pi_\theta(a_t\mid s_t)\,p(s_{t+1}\mid s_t,a_t)
```

## 3. The trick

> Write the average as an integral: probability of a trajectory, times its return. Only the probability depends on theta. Now use one identity. The gradient of p equals p, times the gradient of log p. It's just the chain rule for the logarithm, rearranged.
>
> That puts p back in front, so the integral is an average again, and averages can be estimated by sampling.
>
> Now look at log p of a trajectory. The product becomes a sum. There's a term for the policy, and a term for the world. The world's term doesn't contain theta. Differentiate, and it vanishes.
>
> So we never needed the derivative of the floor. We only need the gradient of the log probability of what we did, weighted by how well it turned out. Make good actions more likely, and bad ones less.

**On screen:** the four lines below appear one at a time. In line 3 the dynamics terms fade out.

```math
\begin{aligned}\nabla_\theta J&=\int \nabla_\theta p_\theta(\tau)\,R(\tau)\,d\tau=\int p_\theta(\tau)\,\nabla_\theta\log p_\theta(\tau)\,R(\tau)\,d\tau\\ \nabla_\theta\log p_\theta(\tau)&=\sum_t\nabla_\theta\log\pi_\theta(a_t\mid s_t)+\underbrace{\nabla_\theta\log p(s_0)+\sum_t\nabla_\theta\log p(s_{t+1}\mid s_t,a_t)}_{=\,0}\\ \nabla_\theta J&=\mathbb E\Big[\sum_t\nabla_\theta\log\pi_\theta(a_t\mid s_t)\;\Psi_t\Big]\end{aligned}
```

Ψₜ may be the full return, the return from t onward, or the advantage below. For the Gaussian policy, ∇_μ log π = (a − μ)/σ².

**Discount note:** the exact discounted form carries an extra γᵗ on each term. Almost all code, PPO included, drops it.

## 4. Why we subtract a baseline

> This estimate is correct on average, and terribly noisy. Here's a toy. One action, Gaussian, mean zero point five, sigma zero point four. The reward is minus the squared distance to two. The exact gradient is three.
>
> Sample it, and the average is indeed about three. But single samples scatter with a standard deviation of about eight.
>
> Now subtract the average reward before weighting. The mean stays at three, because the gradient of log pi averages to zero, so a constant contributes nothing. But the scatter drops to about four and a half.
>
> The best simple baseline depends on the state: how well do we normally do from here? That's the value function, V. What remains, how much better this action was than usual, is called the advantage.

**On screen:** two histograms of single-sample gradients, both centred on 3, one with spread 8.1 and one with 4.4.

```math
\mathbb E_{a\sim\pi}[\nabla_\theta\log\pi_\theta(a\mid s)\,b(s)]=b(s)\,\nabla_\theta\!\int\!\pi_\theta(a\mid s)\,da=b(s)\,\nabla_\theta 1=0,\qquad A(s,a)=Q(s,a)-V(s)
```

## 5. Computing an advantage by hand

> We don't know the advantage. We estimate it. A second network, the critic, predicts V. After one step we can check it: the reward we got, plus the discounted value of where we landed, minus the value we predicted. That's the surprise, delta.
>
> One delta is low in noise, but it trusts the critic. Summing all of them trusts the critic less, but collects noise from the whole future. Generalised advantage estimation blends the two, with a dial called lambda.
>
> Do one. Three steps, with a reward only at the end: zero, zero, one. The critic predicted zero point five, zero point six, zero point eight. Gamma is zero point nine nine, lambda zero point nine five.
>
> Go backwards. Last step: one minus zero point eight is zero point two. The middle delta is zero point one nine two. Add zero point nine four times what follows, and you get zero point three eight. The first comes out at zero point four five.
>
> The first action never saw a reward. It still gets credit.

**On screen:** three columns fill from right to left, with the credit flowing backwards.

```math
\delta_t=r_t+\gamma V(s_{t+1})-V(s_t),\qquad \hat A_t=\delta_t+\gamma\lambda\,\hat A_{t+1},\qquad V^{\text{targ}}_t=\hat A_t+V(s_t)
```

| t | r | V | δ | Â | V target |
|---|---|---|---|---|---|
| 0 | 0 | 0.5 | 0.0940 | 0.4515 | 0.9515 |
| 1 | 0 | 0.6 | 0.1920 | 0.3801 | 0.9801 |
| 2 | 1 | 0.8 | 0.2000 | 0.2000 | 1.0000 |

V after the last step is 0 because the episode really ended. If it was only cut off by a time limit, use V(s_T) instead.

**Source:** PPO Eqs. 11–12.

## 6. PPO: don't move too far

> The gradient is only valid for the policy that collected the data. Take a large step, and the data describes a policy that no longer exists. But robot data, even simulated, is expensive, so we'd like several updates from each batch.
>
> PPO compares the new policy with the old one, using a ratio: the new probability of the action, over the old. One means nothing has changed.
>
> Then it clips. Take a good action, with positive advantage. Once the ratio passes one point two, the objective goes flat. No more gradient, no more reward for pushing. Now a bad action, with negative advantage. If the ratio has wrongly gone up to one and a half, the minimum picks the unclipped term, and the gradient is alive, so the mistake can be undone.
>
> That's the purpose of the minimum. It removes the incentive to go too far, but never removes the way back.

**On screen:** two plots of the objective against r, for A > 0 and A < 0. A dot rides each curve. The flat part is labelled "no gradient".

```math
r_t(\theta)=\frac{\pi_\theta(a_t\mid s_t)}{\pi_{\text{old}}(a_t\mid s_t)}=e^{\log\pi_\theta-\log\pi_{\text{old}}},\qquad L^{\text{CLIP}}=\mathbb E_t\big[\min(r_t\hat A_t,\ \text{clip}(r_t,1-\epsilon,1+\epsilon)\hat A_t)\big]
```

```math
L=L^{\text{CLIP}}-c_1\,(V_\theta(s_t)-V_t^{\text{targ}})^2+c_2\,\mathcal H[\pi_\theta]\qquad\text{(maximise)}
```

**Source:** PPO Eqs. 7 and 9, with ε = 0.2.

## 7. Cloning is the same gradient

> Now imitation. We have an expert's states and actions. Maximise the log probability of what the expert did. Its gradient is: the gradient of log pi, averaged over expert data.
>
> Compare it with the policy gradient. Same expression. In cloning, every action has weight one, because we trust the expert. In reinforcement learning, the actions are our own, and the weight is the advantage.
>
> So a lot of this field is one formula with two questions. Whose actions? And what weight?
>
> Cloning has its own danger. A small mistake takes the robot to a state the expert never visited, where it makes a larger one. In the worst case, the total error grows with the square of the episode length. Reinforcement learning doesn't have this problem in the same form, because it trains on the states it actually reaches.

**On screen:** the two gradients stacked, identical except for the highlighted data source and weight.

```math
\underbrace{\mathbb E_{(s,a)\sim \text{expert}}[\nabla\log\pi_\theta(a\mid s)\cdot 1]}_{\text{behaviour cloning}}\qquad \underbrace{\mathbb E_{(s,a)\sim \pi_\theta}[\nabla\log\pi_\theta(a\mid s)\cdot \hat A]}_{\text{policy gradient}}
```

| Script | Policy form | Trained with | Weight |
|---|---|---|---|
| Diffusion Policy | implicit, sampled by denoising | cloning (denoising loss) | 1 |
| RT-2 | categorical over tokens | cloning (cross-entropy) | 1 |
| RMA | Gaussian over 12 joint targets | PPO in simulation | advantage |
| MCUNet | none, it's a classifier | supervised + architecture search | n/a |

**Source:** the quadratic bound is the standard behaviour-cloning result of Ross and Bagnell (2010).

## Build sheet

```python
def gae(r, v, v_next, terminated, done, gamma, lam):
    # arrays are [T, N]. v_next[t] = V(true next state), taken before any reset.
    # terminated: the task ended (fell over). done: terminated OR time limit.
    adv, last = zeros_like(r), 0.0
    for t in reversed(range(T)):
        delta = r[t] + gamma * v_next[t] * (1 - terminated[t]) - v[t]
        last  = delta + gamma * lam * (1 - done[t]) * last
        adv[t] = last
    return adv, adv + v                       # advantages, value targets

def ppo_loss(logp, logp_old, adv, v, v_targ, entropy, eps=0.2, c1=0.5, c2=0.0):
    adv   = (adv - adv.mean()) / (adv.std() + 1e-8)   # common practice, not in the paper's equations
    ratio = exp(logp - logp_old)
    pg    = minimum(ratio * adv, clip(ratio, 1 - eps, 1 + eps) * adv).mean()
    return -(pg - c1 * ((v - v_targ) ** 2).mean() + c2 * entropy.mean())
```

**Tests for the future code**
1. `gae` on the table above returns [0.4515, 0.3801, 0.2000].
2. With `logp == logp_old`, the ratio is 1 and the gradient equals the plain policy gradient.
3. The toy in scene 4 gives a mean gradient of 3.0 with and without a baseline. The spread falls from about 8.1 to 4.4.
4. With A > 0 and ratio 1.5 the policy gradient is exactly 0. With A < 0 and ratio 1.5 it is not.

## Check yourself
1. Why may the baseline depend on the state, but not on the action?
2. Set λ = 0 and then λ = 1 in the example. Which advantages change, and why?
3. A time limit ends an episode while the robot is walking well. What goes wrong if you mark it as terminated?
