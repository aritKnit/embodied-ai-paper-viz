# TRPO: how big a step can you trust?

**Paper:** Schulman, Levine, Moritz, Jordan, Abbeel, ICML 2015, [arXiv:1502.05477](https://arxiv.org/abs/1502.05477)
**The question:** the policy gradient gives a direction. How far can you walk along it before your data stops being true?
**By the end you can:** explain why step size should be measured in behaviour and not in weights, and code the constrained step without ever building a Hessian.
**Assumed:** policy gradients, constrained optimisation, eigenvalues. **Built here:** surrogate objective, trust region, natural gradient by conjugate gradient. Watch [Policies and the one gradient](../../foundations/policy-math.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The step that ruins the robot

> In supervised learning, a step that's too large is annoying. The loss jumps, and the next batch pulls you back. The data didn't move.
>
> In reinforcement learning, the policy collects its own data. Take one bad step, and the robot falls over at once. The next batch is a thousand recordings of a robot lying on the floor. There's nothing in there about walking, so there's nothing to pull you back.
>
> So the step size isn't a detail. It decides whether you still have a robot to learn from. And the gradient tells us nothing about it. A gradient is a statement about an infinitely small step.
>
> The question for this video is simple. How far can we go?

**On screen:** two loops side by side. Supervised: fixed dataset, loss bumps and recovers. RL: the policy box feeds the data box. One large step, and the data box fills with fallen walkers.

**Source:** motivation in Secs. 1–3. The framing is ours.

## 2. First attempt: a small learning rate

> The obvious answer is to keep the learning rate small. Small steps, no accidents. Let's test that on the smallest policy there is.
>
> One action, drawn from a Gaussian. We change the mean by a tenth. Is that a small step?
>
> If the standard deviation is one, the two bell curves almost coincide. Nobody could tell the policies apart from a few samples. If the standard deviation is one twentieth, the same change moves the curve by two full widths. That's a different policy.
>
> Same step in the weights, and a completely different step in behaviour. The number that captures this is the KL divergence. In the first case it's zero point zero zero five. In the second, it's two. Four hundred times larger.
>
> And policies do become narrow as they learn. So a learning rate that was too timid at the start becomes reckless at the end. The weights are the wrong ruler. We should measure how much the behaviour changed.

**On screen:** two pairs of Gaussians, σ = 1 and σ = 0.05, both shifted by 0.1. The weight-space arrow under each is identical. A KL meter reads 0.005 and 2.0.

```math
D_{KL}\big(\mathcal N(\mu,\sigma^2)\,\|\,\mathcal N(\mu+\Delta,\sigma^2)\big)=\frac{\Delta^2}{2\sigma^2}
```

**Source:** the example is ours. The paper makes the general point in Sec. 7, comparing parameter-space and KL constraints.

## 3. What the old data can still tell us

> Now, what exactly goes stale when the policy changes?
>
> There's an exact identity. The return of a new policy equals the return of the old one, plus the old policy's advantages, summed along the states that the new policy visits. It's almost useless as it stands. To know which states the new policy visits, we'd have to run it.
>
> So cheat. Replace the new policy's states with the old policy's states, which we already have. Keep everything else. That's called the surrogate, L.
>
> Notice what the cheat ignores. It accounts for choosing different actions. It ignores that different actions lead to different places. If I turn the wheel slightly, this road is still the right data. If I turn it a lot, I'm on another road.
>
> At the old policy, the surrogate and the true return agree in value and in slope. Further out, they separate. The whole paper is about that gap.

**On screen:** true return η and surrogate L as two curves, touching at θ_old with a common tangent, then drifting apart. Below, the state cloud of the old policy stays fixed while the new one slides away.

```math
\eta(\tilde\pi)=\eta(\pi)+\sum_s\rho_{\tilde\pi}(s)\sum_a\tilde\pi(a|s)A_\pi(s,a),\qquad L_\pi(\tilde\pi)=\eta(\pi)+\sum_s\rho_{\pi}(s)\sum_a\tilde\pi(a|s)A_\pi(s,a)
```

**Source:** Eqs. 1–4.

## 4. A guarantee, and why it can't be used

> How wide can the gap be? The authors prove a bound. The true return is at least the surrogate, minus a constant, times the largest KL divergence over all states.
>
> That gives us a beautiful algorithm. The right-hand side is a floor under the true return, and it touches the true return where we stand. So push the floor up. The truth has to rise with it. Repeat, and performance never goes down. Guaranteed.
>
> Then you look at the constant. Four, times the largest advantage, times gamma, over one minus gamma squared. With gamma at zero point nine nine, and a largest advantage of one, that's about forty thousand.
>
> Put it into our one-number policy, with sigma one and a slope of one. The best guaranteed step moves the mean by twenty-five millionths. You would never reach walking.
>
> So the theory gives us the right shape: improve the surrogate, and pay for KL. But its price is absurdly high.

**On screen:** the floor curve under η, touching at the current policy. Climb it, redraw, climb again. Then plug in γ = 0.99: the floor becomes a needle and the step shrinks to a dot labelled 0.000025.

```math
\eta(\tilde\pi)\ \ge\ L_\pi(\tilde\pi)-C\,D_{KL}^{\max}(\pi,\tilde\pi),\qquad C=\frac{4\epsilon\gamma}{(1-\gamma)^2},\quad \epsilon=\max_{s,a}|A_\pi(s,a)|
```

**Source:** Theorem 1, Eqs. 8–10. The paper says the penalty makes steps very small (Sec. 4). The numeric example is ours.

## 5. A budget, not a price

> Here's the practical move. Don't charge for KL. Give a budget. Maximise the surrogate, as long as the KL stays below a limit, delta. In every experiment in the paper, delta is zero point zero one.
>
> One more relaxation. The theory needs the largest KL over every state. We can't check every state. So take the average over the states we visited.
>
> Be clear about what we've just given up. The proof no longer covers us. This is now a method inspired by a guarantee, and it has to earn its place in experiments.
>
> Back to our Gaussian, with a budget of zero point zero one. With sigma one, the mean may move by zero point one four. With sigma one twentieth, by zero point zero zero seven. The step adapts to the policy by itself. Wide policies stride, and narrow ones tiptoe.

**On screen:** the constraint drawn as a ball in behaviour space. Mapped back to weight space, it becomes a long thin ellipse. The two Gaussians get steps of 0.141 and 0.0071.

```math
\max_\theta\ \mathbb E\Big[\frac{\pi_\theta(a|s)}{\pi_{\text{old}}(a|s)}\hat A(s,a)\Big]\quad\text{s.t.}\quad \mathbb E_s\big[D_{KL}(\pi_{\text{old}}(\cdot|s)\,\|\,\pi_\theta(\cdot|s))\big]\le\delta
```

**Source:** Eqs. 11–14, Table 2 for δ = 0.01.

## 6. The policy and its gradient

> Let's be concrete about the policy, because we're about to differentiate it.
>
> For the robots, a small network takes joint angles and velocities and outputs the mean of a Gaussian. The standard deviations are separate parameters that don't depend on the state. We can sample from it, we can compute the log probability of any action exactly, and the KL between two of these has a closed form. This method needs all three.
>
> Now expand both parts of the problem for a small step. The surrogate is a straight line, with slope g. That's the ordinary policy gradient. The KL has no slope at all. It's zero where we stand, and it's positive on every side, so we're at the bottom of a bowl. Its curvature is a matrix, called the Fisher information matrix, F.
>
> A line to climb, inside a bowl. The answer is F inverse, times g. Directions that change the behaviour a lot get shortened, and directions that hardly matter get stretched. This is the natural gradient, and it was known before this paper. Then scale it, so that it lands exactly on the budget.

**On screen:** a tilted plane over an elliptical bowl. The plain gradient points straight up the plane; F⁻¹g swings toward the long axis of the ellipse and stops on its rim.

```math
\max_s\ g^{\top}s\ \ \text{s.t.}\ \ \tfrac12 s^{\top}Fs\le\delta\quad\Rightarrow\quad s=\sqrt{\frac{2\delta}{g^{\top}F^{-1}g}}\;F^{-1}g
```

**Source:** Eq. 17, Sec. 6, App. C. The natural gradient is due to Kakade (2002), as the paper notes.

## 7. Never build the matrix

> There's an engineering problem. The walker's policy has about eight thousand parameters. Its Fisher matrix has sixty-seven million entries. And that's a tiny network.
>
> But look at what we need. Not F. Only the solution x of F x equals g. The conjugate gradient method finds it by asking one question, again and again: what is F times this vector?
>
> And that question is cheap. Take the gradient of the KL, multiply it with the vector to get one number, and differentiate that number again. Two backward passes, and the matrix never exists.
>
> Watch it on a two-by-two system. Start at zero. The first step lands at one quarter, one half. The second lands on the exact answer, one eleventh, seven elevenths. For n unknowns it would take n steps to be exact, but a good approximation comes much earlier. The authors stop after ten, for thousands of parameters. They also compute those products on only a tenth of the data.

**On screen:** elliptical contours of the 2×2 system. A path goes (0, 0) → (0.25, 0.5) → (0.091, 0.636). Beside it, a 8,206 × 8,206 grid is crossed out and replaced by ten thin columns.

```math
Fv=\nabla_\theta\big[(\nabla_\theta \overline D_{KL})^{\top}v\big],\qquad \begin{pmatrix}4&1\\1&3\end{pmatrix}x=\begin{pmatrix}1\\2\end{pmatrix}
```

**Source:** App. C (10 iterations, 10% subsampling), Table 2 (8,206 parameters). The 2×2 example is ours.

## 8. Then check

> We solved an approximate problem. A straight line and a perfect bowl. The real curves bend. So before accepting the step, test it.
>
> Take the full step. Recompute the actual surrogate and the actual KL, on the data we have. If the surrogate didn't improve, or the budget is broken, shrink the step and try again. The authors say that without this line search, the algorithm occasionally takes a step that badly damages performance.
>
> Put it together. Collect a batch. Estimate advantages. Compute g. Ten rounds of conjugate gradient. Scale to the budget. Backtrack until it's safe. One policy update. Then throw the data away.
>
> One update, for up to a million simulated steps. The step is trustworthy, but it's expensive. Keep that in mind, because it's exactly what the next paper attacks.

**On screen:** the seven-stage loop. In the line search, a dot at the full step sits outside the true KL contour; it halves twice and turns green inside.

**Source:** App. C; batch sizes from Table 2.

## 9. Does it work?

> They test on simulated robots: a swimmer, a hopper and a walker. The networks are tiny, and the rewards are simple. Go forward, use little effort, and don't fall.
>
> TRPO learns all three, with the same delta. The natural gradient with a fixed step size solves the easier two, but doesn't produce hopping or walking gaits that move forward. The direction is the same. The only difference is who sets the length. That's the cleanest evidence in the paper.
>
> They also play Atari from pixels, with the same method, and about thirty-three thousand parameters. Here the picture is mixed. It's ahead of deep Q-learning on Enduro, and far behind on Breakout: ten point eight against a hundred and sixty-eight. And those are single runs. So read it as a sign of generality, not as a win.

**On screen:** learning-curve sketch for the walker: fixed-step natural gradient flat, TRPO rising. Then the Atari rows for Enduro and Breakout, tagged "one run each".

**Source:** Sec. 8, Fig. 4 (five runs each), Table 1. Curves are to be redrawn as labelled sketches: the paper gives no table for locomotion.

## 10. What it leaves open

> Three costs remain. It needs fresh data for every update, which rules out most real robots. It needs second-order machinery, which is awkward with dropout, or when policy and value share a network. And the guarantee was lost on the way to the practical version.
>
> But the central idea survived all of that. Don't ask how far the weights moved. Ask how much the behaviour changed.
>
> Can we keep that idea, and get rid of the matrix? Two years later, the same first author replaced all of this with one line of code. That's PPO, and that's next.

**On screen:** the list: fresh data, second-order, no guarantee. The matrix folds up into the `clip` function.

**Source:** the PPO paper, Sec. 1, names the dropout and sharing issues.

## Maths sheet

**M1. Performance difference.** η(π̃) = η(π) + E_{τ∼π̃}[Σ γᵗ A_π(s_t, a_t)] (Eq. 1). Proof idea: substitute A = r + γV(s′) − V(s); the V terms telescope to −V(s₀).

**M2. Surrogate gradient equals policy gradient.** ∇_θ E[π_θ/π_old · Â] at θ_old is E[∇ log π_θ · Â]. It differs only away from θ_old.

**M3. Fisher matrix.** F = E_s[∇²_θ KL(π_old‖π_θ)] at θ_old = E[∇log π ∇log πᵀ]. The paper uses the analytic KL Hessian rather than the sampled outer product (Sec. 6).

**M4. Diagonal Gaussian KL, old to new.**

```math
D_{KL}=\sum_i\Big[\log\frac{\sigma_i'}{\sigma_i}+\frac{\sigma_i^2+(\mu_i-\mu_i')^2}{2\sigma_i'^2}-\frac12\Big]
```

**M5. Fisher for a scalar mean with fixed σ:** F = 1/σ², so the budget step is |Δμ| = σ√(2δ). For δ = 0.01 this is 0.1414σ.

**M6. Step length.** β = √(2δ / xᵀFx) with x ≈ F⁻¹g (App. C). xᵀFx ≈ xᵀg, but using Fx is safer when CG stops early.

## Build sheet

| Setting | Value | From |
|---|---|---|
| δ | 0.01 | Tables 2, 3 |
| γ | 0.99 | Tables 2, 3 |
| Hidden layer | one: 30 (swimmer), 50 (hopper, walker) | Table 2 |
| Policy parameters | 364 / 4,806 / 8,206 | Table 2 |
| Steps per iteration | 50k / 1M / 1M | Table 2 |
| Policy iterations | 200 | Table 2 |
| CG iterations | 10 | App. C |
| Data for Fisher products | 10% subsample | App. C |
| Atari | 2 conv layers (16 channels, stride 2), 20-unit dense, 33,500 parameters, 500 iterations | Sec. 8, Table 3 |
| Swimmer reward | v_x − 10⁻⁵‖u‖² (hopper adds +1 per live step) | Sec. 8 |
| CG damping | **not stated in the paper**. Common code uses 0.1 | our note |
| Backtrack factor and count | **not stated in the paper** ("exponentially"). Common: 0.5–0.8, 10 tries | our note |
| Critic | the paper uses Monte Carlo Q estimates. A learned baseline with GAE came in later work | Sec. 5 |

Two sampling schemes: **single path** (ordinary rollouts, works on real systems) and **vine** (reset the simulator to visited states and try several actions; lower variance, but only possible in simulation). Sec. 5.

```python
def fvp(v):                                   # Fisher-vector product
    kl = mean_kl(pi_old.detach(), pi(theta), obs_sub)
    g  = grad(kl, theta, create_graph=True)
    return grad((g * v).sum(), theta) + damping * v

def cg(fvp, b, iters=10):
    x, r, p = 0 * b, b.clone(), b.clone()
    rr = r @ r
    for _ in range(iters):
        Ap = fvp(p); a = rr / (p @ Ap)
        x += a * p;  r -= a * Ap
        rr_new = r @ r
        if rr_new < 1e-10: break
        p = r + rr_new / rr * p; rr = rr_new
    return x

g    = grad(surrogate(theta), theta)
x    = cg(fvp, g)
full = sqrt(2 * delta / (x @ fvp(x))) * x
for j in range(10):                           # line search
    cand = theta + 0.5**j * full
    if surrogate(cand) > surrogate(theta) and mean_kl(pi_old, pi(cand), obs) <= delta:
        theta = cand; break                   # if none passes, keep the old theta
```

**Tests for the future code**
1. `cg` on [[4,1],[1,3]] x = [1,2] gives [0.25, 0.5] after one step and [0.0909, 0.6364] after two.
2. Scalar Gaussian, δ = 0.01: the full step is 0.1414 for σ = 1 and 0.00707 for σ = 0.05, whatever the size of g.
3. The gradient of the mean KL at θ_old is zero to machine precision.
4. The surrogate at θ_old equals the mean advantage (zero if normalised).
5. Without the line search, log the true KL: it should sometimes exceed δ.

**Start small.** One-dimensional target reaching: a_t ~ N(θs, σ²) and reward −(s + a)². The matrix is 1×1, so every quantity above can be checked by hand.

## Check yourself
1. Double the network's output layer weights and halve the layer before it. The policy is unchanged. What happens to a plain gradient step, and to the natural one?
2. The constraint uses the average KL over visited states. Describe a policy change that passes it and still makes the robot fall.
3. Why is the KL's first-order term zero at θ_old? What would go wrong in section 6 if it weren't?
