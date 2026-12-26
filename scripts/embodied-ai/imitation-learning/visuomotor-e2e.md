# End-to-end visuomotor policies: from pixels to torques, with a teacher per position

**Paper:** Levine, Finn, Darrell, Abbeel, JMLR 2016 (arXiv 2015), [arXiv:1504.00702](https://arxiv.org/abs/1504.00702)
**The question:** should a robot first find the object and then compute the movement, or learn both as one thing?
**By the end you can:** derive the KL-limited LQR teacher, write the spatial softmax, and explain how supervised learning can stand in for policy gradients.
**Assumed:** CNNs, LQR, Gaussians. **Built here:** guided policy search, fitted local dynamics, feature points. The [policy maths](../../foundations/policy-math.md) script helps.

Lines starting with `>` are narration, spoken word for word.

## 1. Two teams that don't talk

> Screw a cap onto a bottle. Classically, two teams build this. The vision team writes a program that finds the bottle, in centimetres. The control team writes a program that moves the hand to a given place.
>
> Each does its work well. The vision team is proud of an average error of just over a centimetre. But a cap that's off by a centimetre doesn't go on.
>
> Which errors matter? If the bottle is estimated too far to the left, it fails. If it's estimated too high, the hand just pushes down a bit further, and it still works. The control team knows that. The vision team doesn't. It treats every direction the same.
>
> So the idea in twenty fifteen: one network. Camera image in, motor torques out. Then the vision part learns what it needs to see, for this particular movement.

**On screen:** two boxes with a wall between them; a number, "x = 41.3 cm", is pushed through a slot. Then the wall disappears, and an error at the output flows back to the pixels.

**Source:** Sec. 1; Table 3 (pose error 1.30 ± 0.73 cm for the paper's architecture). The left/up example is ours.

## 2. Why not just reinforcement learning?

> The network has ninety-two thousand parameters. Small by today's standards. How do you train it?
>
> With the policy gradient, you'd have to try around at random with the whole network. One attempt takes five seconds. You'd need hundreds of thousands. The robot would be broken before that.
>
> On the other hand: if somebody told us the right torque for every image, it'd be easy. Then it would be ordinary supervised learning. So where do we get someone who knows the right torques?
>
> Look at one single position of the bottle. Always the same place. For that, you don't need a camera at all. You need a movement that works right here. That's a small problem, with few unknowns, and there's an old method for it. So solve it separately for several positions. And let the network learn from all these specialists.

**On screen:** one large arrow "RL on 92,000 parameters", crossed out. Then nine positions of a bottle, each with its own small controller, and all of them point to one network.

**Source:** Secs. 1, 4 (guided policy search). 5 s episodes: App. B.2.

## 3. The specialist: a gain matrix for each moment

> Such a specialist is a linear controller. At each moment: torque equals a matrix times state, plus an offset, plus a bit of noise. At twenty hertz and five seconds, that's a hundred moments, and a hundred matrices.
>
> You know how to compute it, if the dynamics are known and linear, and the cost is quadratic. That's L Q R. From the back to the front: how expensive is it from here on? Then choose the torque that minimises that.
>
> But we don't know the dynamics. The cap jams, the hanger slips. So measure them. Run the specialist a few times, and at each moment, fit a line through the data: next state, as a function of state and torque.
>
> The state has dozens of dimensions, and we only have a handful of attempts. That's too few for a regression. The trick: a prior. Pool all moments and all earlier attempts, and learn roughly what this robot's dynamics look like. Then the few new points only need to correct it. That makes the difference between hundreds of attempts and five or so.

**On screen:** the hundred matrices as a strip of film. Then a cloud with five points and a wildly swinging regression line; the prior appears as a faint ellipse, and the line calms down.

```math
p(u_t|x_t)=\mathcal N(K_tx_t+k_t,\,C_t),\qquad p(x_{t+1}|x_t,u_t)=\mathcal N(f_{xt}x_t+f_{ut}u_t+f_{ct},\,F_t)
```

```math
K_t=-Q_{uu}^{-1}Q_{ux},\qquad k_t=-Q_{uu}^{-1}Q_u,\qquad C_t=Q_{uu}^{-1}
```

**Source:** Sec. 4.2, App. A.3 (normal-inverse-Wishart prior from a Gaussian mixture), App. A.4.

## 4. Don't trust the fit too far

> A line through data is only right where the data is. L Q R doesn't know that. It'd happily compute an enormous torque, because the line says so.
>
> You already know the medicine. A limit on how far the new controller may move away from the old one, measured with the KL divergence. In twenty fifteen, the same group used it here and in TRPO.
>
> And here it fits in beautifully. A limit on the KL means: every deviation from the old controller costs something extra. The logarithm of a Gaussian is quadratic. So this extra cost is quadratic, too. And L Q R can take quadratic costs. The constraint simply disappears into the cost function.
>
> A price tag decides how expensive a deviation is. If the new controller has moved too far, raise the price, and calculate again. That takes milliseconds.

**On screen:** the cost bowl and the bowl "distance to the old controller". A slider η adds them together. The minimum moves from far away to the edge of the KL circle.

```math
\tilde c=\frac{1}{\eta+\nu_t}\,c-\frac{\eta}{\eta+\nu_t}\log\hat p(u_t|x_t),\qquad D_{KL}(p\,\|\,\hat p)\le\epsilon
```

**Source:** Sec. 4.2, App. A.4. Compare [TRPO](../../robot-rl/rl-algorithms/trpo.md).

## 5. The two have to meet

> Now the specialists know what to do, and the network copies them. But there's a snag. The specialists see the true state: the exact position of the bottle. The network only sees an image.
>
> A specialist may do something that can't be recognised in the image. Then the network can't follow it, and squared error makes it do something in between. We had that with the blind walker, too.
>
> So it goes both ways. The network should become like the specialists. And the specialists should become like the network. They get an extra cost for everything the network can't imitate.
>
> The two converge step by step. The specialist improves the movement. The network copies it. Wherever they disagree, the price for disagreement goes up. In the end, both do the same, and the specialists can go home. In optimisation, this is called the alternating direction method of multipliers. Two solvers, one shared constraint, and a price between them.

**On screen:** two curves of torque over time, blue specialist and orange network. With each round, both move towards each other. Between them, a spring that gets stiffer.

```math
\min_{p,\pi_\theta}\ \mathbb E_p[\ell(\tau)]\quad\text{s.t.}\quad p(u_t|x_t)=\pi_\theta(u_t|x_t)\ \ \forall t,x_t,u_t
```

**Source:** Sec. 4.1, Eqs. 1–3, App. A.1 (Bregman ADMM; α = 0.1, ν starts at 0.01 and is doubled or halved).

## 6. Where is it? The spatial softmax

> Now the eye of the network. Three convolutional layers. At the end, there are thirty-two maps, each with a hundred and nine by a hundred and nine pixels. Each map lights up where it sees its feature. One maybe at the edge of the cap, another at the fingertip.
>
> What does the arm need from it? Not the brightness. The place. So convert each map into one coordinate. First a softmax over all the pixels: the brightest gets most of the weight. Then the weighted average of the pixel positions.
>
> A small example in one dimension. Five pixels, at minus one, minus a half, zero, a half, and one. Activations zero, zero, four, three, zero. The softmax gives seventy percent to the middle one, twenty-six to its neighbour. The expected position: zero point one two. Between two pixels. So it's more precise than the grid.
>
> Thirty-two maps become sixty-four numbers. Nothing else gets through. And there's no pooling before it, because that would blur the places.

**On screen:** the heat map becomes a probability mountain, and then a dot. The dots follow the cap through the video. The five-pixel example as bars.

```math
s_{cij}=\frac{e^{a_{cij}}}{\sum_{i'j'}e^{a_{ci'j'}}},\qquad f_{cx}=\sum_{ij}s_{cij}\,x_{ij},\quad f_{cy}=\sum_{ij}s_{cij}\,y_{ij}
```

**Source:** Sec. 5.1, Fig. 2. The numbers are ours: weights (0.013, 0.013, 0.703, 0.259, 0.013), position 0.123.

## 7. The policy, as a distribution

> After that come two small layers with forty units each. Together with the joint angles, they give seven torques. Twenty times a second.
>
> Formally, the policy is a Gaussian. The network delivers the mean. The spread is the same for all images, and it's computed directly from the spreads of the specialists.
>
> The training loss follows from that. The KL divergence between two Gaussians with a fixed spread is a squared distance, weighted. The weight comes from the specialist's certainty. Where it says "this must be exact", an error is expensive. Where it says "doesn't matter", it's cheap.
>
> That's a lovely detail. In the first section, we asked which errors matter. Here's the answer: the specialist's value function knows it, and passes it on to the eye.

**On screen:** two moments: far from the bottle (a wide band, small penalty), at the thread (a narrow band, large penalty). The weight matrix as an ellipse.

```math
\mathcal L(\theta)\approx\sum_{i,t}\tfrac12\big(\mu^\pi_\theta(o)-\mu^p_{ti}(x)\big)^{\!\top}C_{ti}^{-1}\big(\mu^\pi_\theta(o)-\mu^p_{ti}(x)\big),\qquad \Sigma^\pi=\Big[\tfrac1{NT}\sum_{i,t}C_{ti}^{-1}\Big]^{-1}
```

**Source:** Sec. 4.3, App. A.2; the multiplier term is left out here.

## 8. Does together beat separate?

> Four tasks on a real robot. Hang up a coat hanger. Put a block into a shape sorter. Get the claw of a toy hammer under a nail. Screw on a cap.
>
> The comparison is fair: the same eye, the same training. In one case, the vision part is trained to estimate the position, and then frozen. In the other, everything continues to be trained together.
>
> The cap: fifty-eight percent separately, eighty-three together, at new positions. The shape sorter: eighty-three and ninety-two. The hanger: eighty-eight and a hundred. And if the control only gets the estimated position, the sorter fails completely.
>
> The price: a hundred and fifty to three hundred attempts per task. About a quarter of an hour of robot movement, and three to four hours in total. For twenty fifteen, that was sensational.

**On screen:** paired bars for four tasks, at new positions: 87.5 → 100, 83.3 → 91.7, 75 → 86.7, 58.3 → 83.3. The trial counter: 156, 171, 240, 288.

**Source:** Sec. 6.4, Fig. 9 ("spatial test"), Table 4.

## 9. What stayed, and what didn't

> The specialists need the true state in training. In the experiment, the robot itself holds the bottle with its other arm, so its position is known. In a normal kitchen, that isn't available. That's why this training method has become rare.
>
> With strange objects in the picture, it gets noticeably worse. Each map can only point to one place. If there are two bottles, it points in between.
>
> But the three ideas are alive. A network from pixels to movement: that's every model in the next videos. The spatial softmax: it sits in Diffusion Policy. And the privileged teacher, who knows more than the student: that's how robot dogs learn to walk.
>
> The simplest replacement for the specialists turned out to be a different one. A human being. And that's where we're going next.

**On screen:** three threads run from the paper to later ones: "pixels to action" (RT-1), "feature points" (Diffusion Policy), "privileged teacher" (Lee et al.).

**Source:** Secs. 6.4, 7. The lineage is our reading.

## Maths sheet

**M1. Backward pass.** With F = [f_x f_u]: Q_{xu,xu} = c̃_{xu,xu} + FᵀV_{xx,t+1}F; Q_{xu} = c̃_{xu} + FᵀV_{x,t+1} + FᵀV_{xx,t+1}f_c. V_xx = Q_xx − Q_uxᵀQ_uu⁻¹Q_ux; V_x = Q_x − Q_uxᵀQ_uu⁻¹Q_u.

**M2. Maximum entropy.** Minimising E[c̃] − H(p) gives C = Q_uu⁻¹: where the cost is flat in u, the controller explores.

**M3. Fitted dynamics.** Fit a joint Gaussian to [x; u; x′], with the prior; then f_xu = Σ_{x′,xu}Σ_{xu,xu}⁻¹, and F = Σ_{x′x′} − f_xu Σ_{xu,x′}.

**M4. Alternation.** θ-step: weighted regression. p-step: KL-limited LQR on ℓ − uᵀλ − ν·log π_θ, with π_θ linearised along the trajectories. Dual step: λ += α·ν·(difference of the means).

**M5. Policy.** Gaussian; log π is exact. But no ∇log π·Â is used: improvement comes from M1.

**M6. Gradient of the spatial softmax.** ∂f_x/∂a_ij = s_ij(x_ij − f_x). The same form as the score of a softmax policy.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Image | 240 × 240 × 3 | App. B.2 |
| CNN | 3 convolutional layers, no pooling, 32 maps of 109 × 109 | Sec. 5.1 |
| Head | 64 feature coordinates + robot configuration → 40 → 40 → 7 torques | Sec. 5.1 |
| Parameters | about 92,000 | Sec. 5.1 |
| Rate, episode | 20 Hz, 5 s | App. B.2 |
| Cost | w₂d² + w_log·log(d² + α) + w_u‖u‖², with 1e-3, 1.0, 1e-2 | App. B.2 |
| ADMM | α = 0.1, ν₀ = 0.01, ×2 or ÷2 | App. A.1 |
| Pretraining | pose regression, about 1,000 images; first layer from ImageNet | Sec. 5.2 |
| Trials | 156, 171, 240, 288 | Table 4 |
| ε, SGD settings | **not in our extraction** | n/a |

```python
for it in range(K):
    for i, cond in enumerate(conditions):             # the specialists
        traj = rollout(p[i] if it < warm else pi)
        dyn  = fit_linear_gaussian(traj, prior)
        eta = 1.0
        while True:                                    # search the price of deviation
            p_new = lqr((cost_aug(traj, pi, lam) - eta*logp(p[i])) / (eta + nu), dyn)
            if abs(kl(p_new, p[i]) - eps) < tol: break
            eta = adjust(eta, kl(p_new, p[i]) > eps)
        p[i] = p_new
    pi = regress(images -> K x + k, weight=inv(C))     # supervised learning
    lam += alpha * nu * (mean(pi) - mean(p))
```

**Tests for the future code**
1. LQR on a known linear system reproduces the solution of `scipy.linalg.solve_discrete_are` for a long horizon.
2. The fitted dynamics recover the true matrices of a noisy linear system.
3. With growing ε, the KL of the new controller grows up to the unconstrained solution.
4. The five-pixel example: 0.123.
5. Two equal activations at −1 and 1: position 0. That's the failure with two bottles.

**Start small.** A 2-link arm that should reach a coloured dot. First specialists with the true position, then a small CNN on 64 × 64 images.

## Check yourself
1. Why must the specialist know the state, while the network mustn't get it?
2. What would DAgger do instead of the dual variables λ?
3. How would you change the spatial softmax, so that it can handle two identical objects?
