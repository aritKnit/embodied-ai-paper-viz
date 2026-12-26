# RMA: feeling the ground through your own mistakes

**Paper:** Kumar, Fu, Pathak, Malik, RSS 2021, [arXiv:2107.04034](https://arxiv.org/abs/2107.04034)
**The question:** a robot can't measure friction or payload. How can it adapt to them in under a second?
**By the end you can:** explain why estimating the true physics is the wrong target, and trace information through the two-rate loop.
**Assumed:** state estimation, PD control, neural networks. **Built here:** identifiability, privileged training, extrinsics, on-policy regression. Watch [Policies and the one gradient](../../foundations/policy-math.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Same command, different world

> A small quadruped is walking. The controller sends a target angle to a knee joint. The knee moves. All is well.
>
> Now put a heavy bag on its back. Or pour oil on the floor. The controller sends the same command, and something different happens. The leg sags, or the foot slides.
>
> The robot in this paper is a Unitree A1. It has joint encoders, a body orientation estimate, and contact switches in the feet. It has no camera in the loop, no friction sensor, and no scale. The thing that changed is precisely the thing it can't measure.
>
> If you've worked on state estimation, this is familiar. There's a hidden variable, and we only see its consequences. What would you try first?

**On screen:** two copies of the robot get the same joint command. On the left, normal ground. On the right, oil. The trajectories start together and separate. The visible sensors are listed, with friction and payload greyed out as "not measured".

**Source:** Sec. IV-A.

## 2. First attempt: be ready for everything

> Attempt one. Train a single policy in simulation across many worlds, with random friction, payload, and motor strength. Don't tell the policy which world it's in. It must find behaviour that survives all of them.
>
> This is domain randomisation, and it does work, up to a point. But think about what we've asked for. One reaction, for ice and for rubber. The policy has to compromise. It tends to become cautious everywhere, because somewhere, caution was needed.
>
> In the paper's simulated tests, this robust policy succeeds sixty-two point four percent of the time. So hiding the world from the policy costs something. The policy should know where it is.

**On screen:** gait bars for ice and rubber, each with its own optimum. A single slider is forced to sit between them, good for neither.

**Source:** Table II, "Robust" row.

## 3. Second attempt: identify the physics

> Attempt two. Estimate the physics. Watch the recent motion, regress the friction, the mass and the motor strength, and give those numbers to the policy. This is system identification, and it sounds clearly right.
>
> It scores fifty-six point five. Worse than not knowing.
>
> The paper says that estimating these numbers explicitly is difficult, and also unnecessary. Here's a toy version that shows how both can be true. One mass, pushed by one motor. The acceleration is the motor strength, times the command, divided by the mass. Now double the strength and double the mass. The acceleration is identical. Every trajectory is identical. No estimator, however clever, can separate those two worlds from motion alone.
>
> But look closer. Does the controller need to separate them? If the two worlds respond identically to every command, then the right command is identical as well. All we need is the ratio.
>
> So we were asking a question that is both unanswerable and unnecessary. Don't estimate the physics. Estimate what the physics does to your control.

**On screen:** a = k·u/m. Two blocks, (k, m) = (1, 1) and (2, 2), slide in perfect lockstep under the same input. In the (m, k) plane, the line of constant k/m glows: every point on it is the same world to the controller.

**Source:** Table II, "SysID" row; motivation Sec. III. The one-mass example is ours.

## 4. Proving you can't tell them apart

> Let's make that precise, because it's a test you can run on any estimation problem.
>
> Differentiate the motion with respect to each unknown. For strength, k, the derivative is u over m. For mass, m, it's minus k u over m squared. Now stack those two columns over time.
>
> At every instant, the second column is the first, multiplied by minus k over m. The same factor, for every input you could choose. The columns are parallel. The matrix has rank one, with two unknowns.
>
> So there's a direction in parameter space that the data can't see. Scale k and m by the same factor, and nothing changes. More data won't help, and neither will a cleverer input. The only thing you can recover is the ratio.
>
> In filter language: the pair is unobservable, and the ratio is observable. A learned encoder is free to keep the ratio, and drop the rest.

**On screen:** the sensitivity matrix fills row by row. Its two columns, drawn as arrows, always lie on one line.

```math
\ddot x=\frac{k}{m}u,\qquad \frac{\partial \ddot x}{\partial k}=\frac{u}{m},\quad \frac{\partial \ddot x}{\partial m}=-\frac{k\,u}{m^2}=-\frac{k}{m}\cdot\frac{\partial \ddot x}{\partial k}\ \Rightarrow\ \text{rank}=1
```

**Source:** ours, as a formal version of the paper's claim that estimating e is difficult and unnecessary.

## 5. Phase one: cheat in simulation

> How do we find that useful quantity without designing it by hand? Let the policy learn it.
>
> In simulation, we know everything. Collect the hidden facts into a vector, e: payload and where it sits, the strength of twelve motors, friction, local terrain height. Seventeen numbers. Pass it through a small encoder that squeezes it to eight. The paper calls these eight numbers the extrinsics, z.
>
> The policy receives z, along with its own state and its previous action, and outputs twelve target joint positions. Encoder and policy are trained together, by reinforcement learning. Nobody tells z what to mean. It keeps whatever helps the robot earn reward, and it's free to merge anything that doesn't need to be separate, like our mass and motor strength.
>
> The reward asks for forward speed, capped at zero point three five metres per second, and subtracts penalties for energy, impact, slipping, and jerky motion. There's a trap here. With the full penalties from the start, the robot learns that the cheapest thing to do is stand still. So the penalties begin small, and grow on a schedule.
>
> Training takes one point two billion simulated steps, about a day on one desktop GPU. If each step is one tick of a hundred-hertz policy, that's roughly a hundred and thirty-nine days of walking.
>
> There's one problem. On the real robot, nobody can give us e. So we have no z.

**On screen:** 17 sliders feed the encoder μ and come out as 8 bars. The bars feed policy π, which drives the legs. Then the simulator is unplugged: the 17 sliders go dark, the 8 bars vanish, and the robot stumbles.

**Source:** Secs. III-A, IV-A, IV-B; curriculum Sec. III-A and Supp. S1. The 139-day conversion is ours: the paper gives a 100 Hz policy but also a 0.025 s simulation step, so treat it as an order of magnitude.

## 6. The reinforcement learning underneath

> We said "trained by reinforcement learning". Let's open that box, because this is the part you'd have to code.
>
> The policy is a Gaussian. Its input is fifty numbers: thirty for the state, twelve for the previous action, eight for z. Two hidden layers of a hundred and twenty-eight, then twelve means, one target angle per joint. It's a tiny network: about twenty-five thousand parameters.
>
> The reward is a weighted sum of ten terms. Take forward speed. It's worth twenty times the speed, capped at zero point three five. So the most it can ever pay is seven per step. Everything else subtracts: sideways motion, energy, impact, jerk, slipping.
>
> The learning rule is PPO, with a clip of zero point two. Each iteration collects eighty thousand steps, computes advantages, and reuses the batch for four passes of four minibatches. That's sixteen gradient steps, then the data is thrown away. Fifteen thousand iterations of eighty thousand steps: there's the one point two billion.
>
> Here's the elegant part. The encoder has no loss of its own. The policy gradient flows into the policy, through its z input, and back into the encoder. So z is shaped only by the question: what about this world would have changed my action?
>
> And the penalty schedule is one line. The multiplier starts at zero point zero three, and each iteration it's raised to the power zero point nine nine seven. After five hundred iterations, it's near a half. After two thousand, it's almost one.

**On screen:** gradient arrows run from the PPO loss through π, through z, into μ. Then the curriculum curve k_t, marked 0.46 at 500, 0.84 at 1000 and 0.99 at 2000.

```math
\nabla_{\mu}J=\mathbb E\Big[\hat A_t\;\frac{\partial\log\pi(a_t\mid x_t,a_{t-1},z_t)}{\partial z_t}\;\frac{\partial z_t}{\partial\mu}\Big],\qquad k_{t+1}=k_t^{\,0.997},\ k_0=0.03
```

**Source:** Secs. III-A, IV-B, Supp. S1. The curriculum exponent (0.997) and the reward scale of 21 came through badly in our text copy of the paper, so check both against the PDF before coding. The parameter count assumes three linear layers.

## 7. Phase two: read the world from your own errors

> What does the robot have? Its own recent history: what it commanded, and what actually happened.
>
> Think about how a joint is driven. The torque is a gain times the position error, minus a damping term. On the hardware, the gain is fifty-five. So if a knee is a tenth of a radian from its target, that's five and a half newton-metres before damping. If the leg now moves less than usual, something is resisting. If it moves more, something gave way.
>
> The gap between expected and actual motion is a measurement of the world. The robot is its own probe.
>
> So train a second network, the adaptation module. It takes the last fifty steps of states and actions, half a second of experience, and predicts z. In simulation we know the true z, so this is plain regression with squared error. No reward, and no exploration.
>
> If you like filters, think of it as a learned observer over a sliding window. A Kalman filter would need a model of how friction affects motion. Here, the simulator supplies examples instead.

**On screen:** a 50-column strip of commanded against actual joint angles, with the gap shaded. The strip slides through a 1-D convolution and becomes 8 bars, which settle onto the true z bars drawn as outlines.

**Source:** Secs. III-B, IV-A, IV-B.

## 8. The data has to include the stumbles

> Where should the training histories come from? The natural choice is to let the good policy walk with the true z, and record it.
>
> That would fail. Those recordings contain only good walking. But early on, the adaptation module's guesses are poor, so the robot will wobble, and enter states no expert recording contains. The module would be least reliable exactly when it's needed most.
>
> So they let the module drive. Use its own imperfect estimate, collect whatever happens, label it with the true z from the simulator, and train on that. Then repeat. Its mistakes generate the very data needed to correct them. If you've met the DAgger algorithm, this is the same idea.

**On screen:** a narrow tube of expert states. The learner's path drifts out of it into unlabelled space. Then new labelled points appear along the drifted path, and the tube widens to contain it.

**Source:** Sec. III-B.

## 9. Two clocks

> Now deployment, and this part is worth stealing for other systems.
>
> The policy runs at a hundred hertz. The adaptation module is heavier, and runs at ten. They're not synchronised. The policy simply reads the most recent z available, and never waits.
>
> Is it safe to use an old estimate? Count it. A new z arrives every hundred milliseconds, so the policy may reuse the same one for ten steps. But it still receives fresh joint states at every one of those steps. Fast feedback handles balance. The slow estimate describes the surface and the load, which usually don't change every ten milliseconds.
>
> So put the latency where the signal is slow. You'll recognise this split if you've ever run a heavy estimator next to a fast controller. And everything here runs on the robot's own computer.

**On screen:** two timelines. π ticks every 10 ms, φ every 100 ms. Each φ tick releases a z value that is held flat across ten π ticks. A slip event lands between φ ticks, and its effect on ẑ appears only at later ones.

**Source:** Sec. III-C, Fig. 2.

## 10. Does it work?

> In simulation, the adaptive policy succeeds seventy-three point five percent of the time. The expert, which is handed the true z, gets seventy-six point two. So estimating z from history costs less than three points. The robust policy was at sixty-two point four. Remove the adaptation module, and it falls to fifty-two point one.
>
> On the real robot, my favourite test is the oil. They pour it on a plastic sheet, and wrap the feet in plastic. As the robot starts to slip, two components of the estimated z shift. The gait is disturbed, then recovers its rhythm. It succeeds in ninety percent of trials.
>
> It also carried twelve kilograms, about its own weight, although training stopped at six. Outdoors, it walked through sand, mud and tall vegetation without a failure. On stairs, going down a hiking trail, it managed seventy percent. It had never seen stairs in simulation.

**On screen:** bars: 52.1, 56.5, 62.4, 73.5, 76.2. Then the oil test, with foot slip above and two ẑ traces below on a shared time axis.

**Source:** Table II, Secs. V-A, V-B, V-D, Fig. 4. The hardware comparisons use only 2–5 trials per method, so read them as strong demonstrations rather than tight statistics. The ẑ traces must be redrawn as a labelled sketch, since we don't have the raw data.

## 11. The limit of feeling

> The method has a clear boundary. The robot learns about the ground by stepping on it. The evidence arrives after the contact. For a slippery floor, that's fine: slip a little, then adapt. For a missing stair, the first piece of evidence may be the fall.
>
> The authors say it plainly. Reliable walking will also need vision, so that the robot can know before it steps.
>
> Two ideas are worth carrying away. Train with information you won't have later, then learn to reconstruct it from what you will have. And when a quantity can't be identified, check whether you needed it, or only its effect.

**On screen:** the footstep timeline: contact, then evidence, then adaptation. A camera cone reaches ahead of the foot as the closing image.

**Source:** Sec. VI.

## Maths sheet

**M1. The two policies.** Training: a_t ~ N(π(x_t, a_{t−1}, z_t), σ²I) with z_t = μ(e_t). Deployment: the mean action, with ẑ_t = φ(x_{t−50:t−1}, a_{t−50:t−1}).

**M2. Torque.** τ = Kp(q̂ − q) + Kd(0 − q̇), with Kp = 55 and Kd = 0.8 on the robot. 0.1 rad of error at rest gives 5.5 N·m.

**M3. Reward.** r_t is the sum of scale × term. Terms 3–10 are also multiplied by the curriculum factor k_t.

| # | Term | Scale |
|---|---|---|
| 1 | min(v_x, 0.35) | 20 |
| 2 | −‖v_y‖² − ‖ω_yaw‖² | 21 |
| 3 | −\|τᵀ(q_t − q_{t−1})\| (work) | 0.002 |
| 4 | −‖f_t − f_{t−1}‖² (ground impact) | 0.02 |
| 5 | −‖τ_t − τ_{t−1}‖² (smoothness) | 0.001 |
| 6 | −‖a_t‖² (action size) | 0.07 |
| 7 | −‖q̇_t‖² (joint speed) | 0.002 |
| 8 | −‖θ_roll,pitch‖² | 1.5 |
| 9 | −‖v_z‖² | 2.0 |
| 10 | −‖diag(g_t)·v_foot‖² (slip, g = contact) | 0.8 |

**M4. Phase 2.** Minimise E‖φ(history) − μ(e)‖². The optimum is the conditional mean E[z | history], so ẑ hedges when the history is uninformative, for example just after a reset. This is the same averaging as in the Diffusion Policy script. It's acceptable here if z has one plausible value for a given history.

**M5. Why on-policy.** The loss must be small under the state distribution that π visits **when driven by ẑ**, not by z. That's why the rollouts use ẑ while the labels use μ(e).

## Build sheet

| Setting | Value | From |
|---|---|---|
| x (30) | 12 joint angles, 12 joint speeds, roll, pitch, 4 contacts | Sec. IV-A |
| e (17) | payload mass and position (3), motor strength (12), friction (1), terrain height (1) | Sec. IV-A |
| π | MLP 50 → 128 → 128 → 12, absolute joint targets | Sec. IV-B |
| μ | MLP 17 → 256 → 128 → 8 | Sec. IV-B |
| φ | each (x, a) of 42 → 32; 1-D convs [kernel, stride] = [8,4], [5,1], [5,1] with 32 channels; linear → 8 | Sec. IV-B |
| PPO | 80,000 steps per iteration, 4 minibatches, 4 epochs, clip 0.2, value weight 0.5, no entropy bonus, σ ≥ 0.2 | Supp. S1 |
| Discount, GAE | γ = 0.998, λ = 0.95 | Supp. S1 |
| Adam | lr 5e-4 in both phases | Sec. IV-B |
| Phase 2 | 1000 iterations × 80,000 steps | Sec. IV-B |
| Reset when | height < 0.28 m, \|roll\| > 0.4 or \|pitch\| > 0.2 rad | Sec. IV-A |
| Randomise (train) | friction 0.05–4.5, Kp 50–60, Kd 0.4–0.8, payload 0–6 kg, motor 0.9–1.1; resample with p = 0.004 per step | Table I |
| Number of environments, activation, critic network, initial σ | **not stated in the paper**: to be chosen | n/a |

```python
# Phase 1: PPO on (pi, mu, critic) together
for it in range(15000):
    roll out: z = mu(e); a = pi(x, a_prev, z) + sigma * randn(12); store logp, r, v
    adv, v_targ = gae(...)                          # see foundations/policy-math.md
    for epoch in range(4):
        for mb in minibatches(4):
            z = mu(mb.e)                            # recompute, so the gradient reaches mu
            loss = ppo_loss(logp(pi(mb.x, mb.a_prev, z), mb.a), ...)
            adam.step(loss)
    k = k ** 0.997

# Phase 2: supervised, pi and mu frozen
for it in range(1000):
    roll out with z_hat = phi(history); label z = mu(e)
    adam.step(mse(z_hat, z))                        # gradient only into phi

# Deployment: two loops, no shared clock
every 100 ms: z_shared = phi(last 50 (x, a))
every  10 ms: q_target = pi(x, a_prev, z_shared)    # reads whatever z is newest
```

**Tests for the future code**
1. φ's time axis must shrink 50 → 11 → 7 → 3, so the last linear layer takes 96 inputs.
2. π has 24,588 parameters, excluding σ.
3. The curriculum gives 0.458 after 500 iterations and 0.840 after 1000.
4. One-mass toy: (k, m) = (1, 1) and (2, 2) must give identical trajectories. A regressor for k/m succeeds, and one for k alone can't beat its prior.
5. In phase 1, the gradient on μ's weights must be non-zero. If it's zero, z was cached from the rollout.

**Start small.** Before a quadruped, build this on the one-mass toy: a policy tracks a target speed with a hidden k/m, first given z, then using φ. The whole two-phase pipeline fits in one file and trains on a CPU.

## Check yourself
1. In the one-mass example, add viscous friction: m·a = k·u − c·v. Which combinations of (k, m, c) can motion reveal?
2. You double the history from 50 to 100 steps. What improves, and what gets worse just after the robot steps onto ice?
3. Where would a two-rate split like this fit in a visual SLAM and control stack? Which quantity plays the role of z?
