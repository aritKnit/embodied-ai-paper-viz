# ANYmal: learn the motor, not the physics

**Paper:** Hwangbo et al., Science Robotics 2019, [arXiv:1901.08652](https://arxiv.org/abs/1901.08652)
**The question:** which part of the simulator is actually wrong, and can we replace only that part?
**By the end you can:** build a hybrid simulator with a learned actuator, train a joint-target policy in it, and tame its penalties.
**Assumed:** rigid-body dynamics, PD control, policy gradients. **Built here:** actuator networks, bounded cost kernels, cost curricula. Watch [TRPO](../rl-algorithms/trpo.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The robot that can't take a step

> ANYmal is a four-legged robot, about as heavy as a large dog. Twelve joints, each with a motor, a gearbox and a spring.
>
> You train a walking policy in simulation. It runs beautifully. You copy it to the robot. It doesn't take a single step before it falls.
>
> So where's the error? A simulator has many parts. The body: masses, lengths, inertia. That comes from the C A D files, perhaps twenty percent off. The ground contacts: imperfect, but we have decent solvers. And the motors: you ask for a torque, and the simulator delivers it. Instantly, and exactly.
>
> No real motor does that. The team tested it, and the answer surprised many people. The bodies were good enough. The motors were the problem.

**On screen:** the simulator as three blocks: bodies, contacts, actuators. The first two glow green-yellow, the third red. The robot collapses in the first step.

**Source:** Introduction, and the ablation in Results (movies S4, S5) with an ideal actuator model.

## 2. Between the command and the torque

> Let's follow a command. The policy asks for a joint angle. A small controller turns that into a desired torque. That becomes a desired current. The motor's electronics regulate the current. The motor accelerates against friction. The gearbox adds more. The spring compresses, and only that presses on the leg.
>
> Each stage has its delay, its limits and its own software. Some of the software isn't documented.
>
> You can write equations for it. The authors did. A detailed model with many parameters, tuned for more than a week. A policy that was trained with it still fell over on its first step.
>
> So the classical way is closed, not because it's impossible, but because it's never finished. Let's ask differently. Do we need to understand the motor? Or do we only need to know what comes out, given what goes in?

**On screen:** the chain, stage by stage, with a delay clock on each. It gets boxed in: "target and joint state in, torque out".

**Source:** Methods. "At least three weeks" for the analytical model including its development, per the Discussion; "more than a week" of tuning.

## 3. Four minutes of wiggling

> This is a regression problem, and the data is cheap. Put the robot on a stand, let the feet draw sine waves, with different sizes and speeds, and push against the legs by hand now and then. Measure the torque in each joint. Four hundred samples a second, all twelve joints in parallel. After less than four minutes, there are more than a million samples.
>
> The network is tiny: three layers of thirty-two units. What are its inputs? The difference between the desired and the real angle, and the joint speed. Now, one hundredth of a second ago, and two hundredths ago.
>
> Why the past? Because of the hidden state. The current in the coil, the compression of the spring. We don't measure those. But the recent past gives them away. It's the same trick as in R M A: what you can't measure, you read from history.
>
> The result: an error of zero point seven four newton-metres. The ideal motor is off by three point five five. The torque sensor itself is only exact to zero point two.

**On screen:** the feet draw sine waves. Measured torque in white, ideal model in red, network in green, lying on the white. Error bars: 3.55 and 0.74 N·m.

```math
\hat\tau_t=f_\phi\big(e_t,e_{t-0.01},e_{t-0.02},\ \dot q_t,\dot q_{t-0.01},\dot q_{t-0.02}\big),\qquad e=q^{\text{des}}-q
```

**Source:** Methods, Figs. 5–6. On data from a trained policy, the errors are 0.966 and 5.74 N·m.

## 4. The hybrid simulator

> Now put it together. The policy gives twelve joint targets. The actuator network turns them into twelve torques. An ordinary physics solver moves the bodies, and resolves the contacts.
>
> Physics where we know it, and learning where we don't. That's a good division. The laws of rigid bodies hold for every movement, including movements that aren't in the data. A network for the entire robot would have to learn gravity from examples.
>
> And it's fast. Half a million steps per second on one desktop computer, about a thousand times faster than reality. Half of that time goes into the little networks.
>
> There's still some randomisation. Thirty copies of the robot, with masses changed by up to fifteen percent, and centres of mass by two centimetres. But that's modest, compared with the hand that turned a cube. When the model is right where it matters, you need less protection against it.

**On screen:** the loop: policy (learned) → actuator net (learned from data) → rigid bodies and contacts (equations) → state. Colours for "learned" and "known".

**Source:** Introduction and Methods. Comparison with Dactyl is ours.

## 5. The policy

> The policy network sees: the direction of gravity, the height and velocity of the body, all joint angles and speeds, a bit of joint history, the last action, and the command, such as "one metre per second forwards". Two hidden layers, two hundred and fifty-six and a hundred and twenty-eight units.
>
> The output is twelve target angles. Not torques. A fixed law turns them into a desired torque: fifty times the angle error, minus a little damping.
>
> Think about what this does. The target angle isn't supposed to be reached. If the policy wants to push harder into the ground, it sets the target below the ground. An angle error of a tenth of a radian means five newton-metres. It's a spring whose rest position the policy moves. If nothing happens for a moment, the spring still holds the robot. That's why joint targets are easier to learn than torques.
>
> For learning, it's a Gaussian around those twelve numbers. On the robot, just the mean. One evaluation takes twenty-five microseconds on one processor core.

**On screen:** a leg with a ghost leg at the target, below the ground. The gap is drawn as a spring. Slide the ghost, and the contact force arrow changes.

```math
\tau^{\text{des}}=k_p(q^{\text{target}}-q)-k_d\,\dot q,\qquad k_p=50\ \tfrac{\text{N·m}}{\text{rad}},\ k_d=0.1:\quad 0.1\,\text{rad}\to5\,\text{N·m}
```

**Source:** Methods. Raising k_p to 80 didn't change much. The learning rule is TRPO, which uses a stochastic policy during training.

## 6. Costs that don't frighten

> What should be optimised? Follow the commanded velocity. Use little torque. Don't slip. Lift the feet. Hold the body level.
>
> Take the velocity term. The natural choice is the squared error. But at the beginning, the robot falls over, and the error is huge. With a square, the punishment grows without limit. The best way to escape it is to end the episode quickly. The robot learns to die.
>
> So they use a cost that saturates. Near zero error, it's a normal bowl. Far away, it goes flat. Look at some values. With no error, minus zero point two five. At one, minus zero point two. At three, almost zero. So being bad costs hardly more than being very bad. And there's always something to win by getting closer.
>
> The second danger is the opposite. Too many penalties for effort, and standing still becomes the best plan. So all the penalties start at thirty percent, and grow slowly to full strength. After five hundred iterations they're at seventy-six percent. First learn to walk. Then learn to walk nicely.

**On screen:** squared cost and the logistic kernel over the error. Then the curriculum factor climbing from 0.3 to 1. A robot that stands, then walks messily, then walks well.

```math
K(x)=-\frac{1}{e^{x}+2+e^{-x}}:\ K(0)=-0.25,\ K(1)=-0.197,\ K(3)=-0.045;\qquad k_{j+1}=k_j^{\,0.997},\ k_0=0.3
```

**Source:** Eq. 2, Methods. The values are our calculation. RMA later used the same curriculum rule with k₀ = 0.03.

## 7. Training

> The learning rule is TRPO, with standard settings. We know it from its own video: a careful step, measured in behaviour. About two hundred and fifty million steps. That's roughly four hours on one desktop computer with one graphics card.
>
> For getting up after a fall, it takes about eleven hours. There, the robot starts in random poses. They drop it from a metre in simulation, and wait until it has come to rest somehow. That's how you get starting positions that nobody would think of.
>
> The people's time is worth noting as well. The walking costs took about two days to design. Getting up took about a week, mostly to express safety: don't hit yourself, don't slam the joints. That's the work that remains. The controller is learned. The wishes still have to be written by hand.

**On screen:** a timeline: motor data 4 min → actuator network → policy 4 h → robot. A rain of falling robots as initial states for the recovery task.

**Source:** Methods, Discussion.

## 8. On the real robot

> Then onto the machine, without any adjustment. It follows commands for minutes, while people push it. Compared with the best existing controller on the same robot, it uses about thirty percent less torque, and follows the velocity more exactly.
>
> Next they asked for speed. The robot's record stood at one point two metres per second. The learned policy ran at one and a half. It uses the full torque and the full joint speed that the hardware allows. A designer keeps a margin. An optimiser goes to the limit, and it can, because it knows the motor.
>
> And then getting up. Nine random poses, including almost upside down. Nine successes, in under three seconds each. There was no controller of this kind for the robot before.
>
> And the comparison that carries the paper: the same method, the same policy, the same costs, but with the ideal motor in training. It falls on the first step.

**On screen:** three clips as drawings: pushes, sprint (1.2 → 1.5 m/s), getting up (9/9). Then the ablation: ideal motor, analytical motor, learned motor: ✗, ✗, ✓.

**Source:** Results, Figs. 2–4, Fig. S2 (torque 8.23 against 11.7 N·m). The recovery success of 100% came after relaxing the joint-speed limits.

## 9. The limits

> The robot is blind. It feels only itself. And each skill is its own network. Walking doesn't know how to get up. Somebody has to switch.
>
> The actuator model treats each motor separately. For hydraulics, where all joints share one pressure tank, that wouldn't be right. And it's a model of this robot's motors. If you change the motor, wiggle again for four minutes.
>
> The method became a standard, though. The next two papers in this cluster, from the same lab, use this actuator model again: once on rough terrain, and once with thousands of robots at the same time.
>
> The lesson is a debugging lesson. When your simulation fails in reality, don't randomise everything at once. Find the part that's wrong, measure it, and replace just that.

**On screen:** the three simulator blocks from the beginning. The red one is swapped for a small network and turns green. Two signposts: rough terrain, Legged Gym.

**Source:** Discussion. See the scripts for [Lee et al.](lee-terrain-2020.md) and [Legged Gym](legged-gym.md).

## Maths sheet

**M1. Hybrid dynamics.** M(q)q̈ + h(q, q̇) = Sᵀτ̂ + Jᵀλ, with τ̂ from the actuator network and λ from the contact solver (hard contacts, Coulomb friction cone).

**M2. Logistic kernel.** K(x) = −1/(eˣ + 2 + e⁻ˣ) = −¼·sech²(x/2). Its slope is largest at about |x| = 1.32, so scale errors so that typical ones are of order 1.

**M3. Curriculum.** k_j = k₀^(0.997^j): 0.41 at 100, 0.765 at 500, 0.942 at 1000. It multiplies all costs except the task term.

**M4. Horizon.** γ = 0.9988 has a half-life of 577 steps. The paper gives 5.77 s, which implies a step of 0.01 s in training, although the policy runs at 200 Hz on the robot.

**M5. The policy.** Gaussian over 12 joint targets, log π available. TRPO with a KL constraint.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Actuator net | MLP 3 × 32, softsign, 6 inputs, 1 output, one network per joint | Methods, Fig. 5 |
| Actuator data | 400 Hz, > 1M samples, 90/10 split; foot sine waves of 5–10 cm at 1–25 Hz, plus manual pushes | Methods |
| Policy | MLP 256, 128, tanh | Methods |
| PD | k_p = 50, k_d = 0.1, target speed 0 | Methods |
| Costs (locomotion) | torque 0.005, joint speed 0.03, clearance 0.1 (0.07 m), slip 2.0, orientation 0.4, smoothness 0.5; velocity terms with K, c_v = −10, −4, c_ω = −6; all × Δt | Methods S3 |
| Curriculum | k₀ = 0.3, k_d = 0.997 | Methods |
| γ | 0.9988 (walking), 0.993 (recovery) | Methods |
| Randomisation | centre of mass ±2 cm, mass ±15%, joint positions ±2 cm | Methods |
| Noise | joint speed ±0.5 rad/s, linear velocity ±0.08 m/s, angular ±0.16 | Methods |
| Commands | forward ±1.0 m/s, lateral ±0.4 m/s, turn ±1.2 rad/s | Table S1 |
| Episode | 6 s | Methods |

```python
# 1. actuator net: plain regression on logged data
x = cat([e[t], e[t-4], e[t-8], qd[t], qd[t-4], qd[t-8]])       # 400 Hz log: 0.01 s = 4 samples
fit(actuator_net, x, tau_measured)

# 2. hybrid step
def sim_step(q_target):
    tau = actuator_net(history(q_target - q, qd)).clamp(-40, 40)
    q, qd = rigid_body_step(q, qd, tau)

# 3. cost
K = lambda x: -1 / (exp(x) + 2 + exp(-x))
cost = c_v * dt * K(norm(v - v_cmd)) * (-1) + k_curr * dt * (0.005 * tau.pow(2).sum() + ...)
```

Check the signs of the kernel terms against Eqs. 3–4 before coding: the coefficients in our copy are negative, and so is K.

**Tests for the future code**
1. K(0) = −0.25, K(1) = −0.1966, K(3) = −0.0452.
2. Curriculum: 0.765 after 500 iterations.
3. The actuator net's error on held-out data beats the ideal PD model by at least a factor of 3.
4. Feed a step command: the predicted torque must lag. If it jumps at once, the history inputs are misaligned.
5. Free fall with zero torque: the base accelerates at 9.81 m/s² in the hybrid simulator.

**Start small.** One joint with a pendulum. Simulate the "real" motor with a delay, a current limit and friction. Learn it from data, train a swing-up policy with the ideal and with the learned motor, and test both on the "real" one.

## Check yourself
1. Why are errors in the actuator model more harmful than a mass error of 15%?
2. Your actuator network was trained on data without contact forces. What could go wrong in stance?
3. With a squared velocity cost, when is falling over immediately the optimal behaviour?
