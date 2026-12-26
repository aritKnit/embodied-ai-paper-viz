# SERL: twenty minutes to insert a connector

**Paper:** Luo, Hu, Xu, Tan, Berg, Sharma, Schaal, Finn, Gupta, Levine, ICRA 2024, [arXiv:2401.16013](https://arxiv.org/abs/2401.16013)
**The question:** everyone says real-world RL is too slow. What if it was only badly engineered?
**By the end you can:** assemble a working real-robot RL stack: learner, reward, resets, controller and frames.
**Assumed:** SAC, impedance control, rigid transforms. **Built here:** RLPD, learned rewards, reset-free training, safe references. Watch [SAC](../rl-algorithms/sac.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The last millimetre

> A robot has to push a connector into a circuit board. The pins fit with a fraction of a millimetre to spare.
>
> You try imitation. A person guides the arm a hundred times, and the network copies them. It gets close. But in the last millimetre, it doesn't work. A small error, the pin sits on the edge, and in the demonstrations, nobody was ever in that position. The network doesn't know what to do.
>
> For the last millimetre, you need the robot's own experience. Touch, slip, correct. That's reinforcement learning. And everyone knows: on a real robot, that takes forever.
>
> In this paper, it takes twenty minutes. A hundred successes in a hundred attempts. And the algorithm is almost entirely one that we already know. What's new is that everything around it is done properly.

**On screen:** a pin, a hole, and an error of half a millimetre. Clone: it gets stuck at the edge. Then a clock: 20 min, and 100/100.

**Source:** Table 2, Fig. 6. In the paper, imitation got 100 demonstrations and reinforcement learning only 20.

## 2. The learner: SAC with a head start

> The core is soft actor-critic. A critic that learns from everything that's stored. A policy that climbs up it, and stays random as long as possible.
>
> From scratch, it would take ages. So give it a start: twenty demonstrations. But how? You could simply put them in the memory. Then after half an hour, they've drowned among thousands of the robot's own clumsy attempts.
>
> The trick is simple. Two memories. Demonstrations in one, own experience in the other. And each batch takes exactly half from each. So the critic sees a success in every single batch, from the first minute on.
>
> And two more things. Do many learning steps for each step on the robot, because the robot's time is what's expensive. And put a layer normalisation in the critic. Why that? It limits how large its output can get for unfamiliar inputs. That stops the fantasies that we know from offline learning, without explicit pessimism.

**On screen:** two containers, one small and gold, one large and grey. The batch is filled half and half. Then the critic, with a cap on the extrapolation outside the data.

```math
\mathcal L_Q=\mathbb E_{\tfrac12\mathcal D_{\text{demo}}+\tfrac12\mathcal D_{\text{online}}}\Big[\big(Q_\theta(s,a)-(r+\gamma\,\mathbb E_{a'\sim\pi}[\bar Q(s',a')])\big)^2\Big]
```

**Source:** Sec. 4.1, following RLPD (Ball et al., 2023). The paper doesn't give the number of updates per step in the text we read.

## 3. Who says that it worked?

> On a real robot, no simulator tells you the reward. How does the robot know that the plug is in?
>
> You could write a rule. But rules on camera images are fragile. So train a classifier. Show it a few pictures of success, and a few of failure. It outputs a probability. The reward is its logarithm.
>
> Look at what that means. If it's certain of success, the reward is zero. If it's fifty percent sure, minus zero point seven. If it's one percent sure, minus four point six. So the robot is rewarded for convincing the classifier.
>
> And it'll do that by any means. It'll find poses that look like success, but aren't. That's an old acquaintance: the optimiser that finds errors. The repair: collect what the policy does, label it as failure, and train the classifier again. Now it has to be convinced honestly.

**On screen:** the classifier with a needle from 0 to 1, and the reward below it: 0, −0.7, −4.6. Then a wrong pose that fools it. It goes into the "no" pile, and the needle drops.

```math
r(s)=\log p_\psi(e=1\mid s)
```

**Source:** Sec. 4.2. The second version is called VICE (Fu et al., 2018).

## 4. Who tidies up?

> After each attempt, somebody has to put everything back to the start. In simulation that's one line of code. In the lab, it's a student.
>
> For the plug, the robot can do it itself: pull it out, move to a random place, start again. But if it's supposed to move an object from one bin to another, the object is in the wrong bin afterwards.
>
> The answer: learn the way back, too. Two policies, each with its own critic and its own reward. One brings the object over. The other brings it back. The end of one is the beginning of the other. The robot can practise all night, with nobody there.
>
> In the end, you get two skills for the price of one and a bit. The whole thing took an hour and three quarters, for both together.

**On screen:** two bins, two arrows, forwards in green and backwards in blue. A night sky in the window.

**Source:** Sec. 4.3, Table 2 (105 min for both policies).

## 5. The controller underneath

> Now the part that's missing in most papers, and that decides here whether the robot survives.
>
> The policy says ten times a second where the hand should go. Below it, a controller runs a thousand times a second. It behaves like a spring and a damper between the actual position and the target. That's impedance control. If the hand meets resistance, it yields.
>
> But look closely. The force is stiffness times distance. If an untrained policy sets the target ten centimetres inside the table, the spring pulls with full force. At a stiffness of a thousand newtons per metre, that's a hundred newtons.
>
> The obvious remedy would be a soft spring. But then it's imprecise, and the pin doesn't go in. The better remedy: keep the spring stiff, and limit the distance. The target may never be more than, say, one centimetre away from the hand. Then the spring never pulls with more than ten newtons. In free space, that doesn't disturb, because the target simply moves ahead of the hand.

**On screen:** the hand, the target and the spring between them. The target dives into the table, and the force grows to 100 N. Then a short leash holds the target at 1 cm: 10 N.

```math
F=k_p\,e+k_d\,\dot e+F_{ff}+F_{cor},\qquad |e|\le\Delta\ \Rightarrow\ \text{spring force}\le k_p\Delta:\ \ 1000\cdot0.01=10\ \text{N}
```

**Source:** Sec. 4.5, Fig. 3 (policy 10 Hz, controller 1 kHz). The stiffness and Δ are ours, for illustration. The paper's bound also contains a damping term.

## 6. Only what's relative

> And then a question of coordinates, which looks boring and isn't.
>
> If the robot sees its position in the coordinates of its base, it learns: at forty-three centimetres, press. If you move the board by five centimetres, it's helpless.
>
> So start each attempt from a random position, and state everything relative to it. And the action: a small movement, in the coordinate system of the hand itself. Forward is where the fingers point.
>
> Then what matters is only the relationship between hand and target, and that's what the wrist cameras show. If the board is moved, it all looks the same to the policy. The symmetry is built into the coordinates, instead of learned from data.
>
> That's worth remembering. Before you collect more data, ask whether the choice of coordinates can save you half of it.

**On screen:** the board in two places. In base coordinates, two different numbers; in the hand's frame, identical. The transformation as a triangle of coordinate frames.

```math
\tilde T_t=T_{b_0}^{-1}\,T_{b_t},\qquad {}^{\text{base}}V=\text{Ad}_{T_{b_t}}\;{}^{\text{hand}}V
```

**Source:** Sec. 4.6, App. 7.1.

## 7. The policy

> The policy itself is modest. One or two wrist cameras, through a small, pretrained image network. A bit of information about the pose. Then two layers, and out comes a Gaussian over six numbers: three for translation, three for rotation. Squashed, as in soft actor-critic.
>
> The gradient is the known one. Sample an action with fixed noise, ask the critic, go uphill, and stay random enough.
>
> Learning and acting run in separate processes, as with the robot dog. The arm keeps its ten hertz, whatever the graphics card is doing.
>
> And that's the entire system: learner, reward, reset, controller, coordinates. No single part is spectacular. But leave one out, and the twenty minutes turn into a week, or into a broken gripper.

**On screen:** the five building blocks as a wheel around the robot. Each disappears once, and what goes wrong is shown: "drowned demos", "fooled reward", "student needed", "100 N", "board moved".

**Source:** Sec. 4 as a whole. The consequences are our summary, not measured ablations.

## 8. The evidence

> Three tasks. Insert the connector: twenty minutes. Press a cable into a clip: thirty-one minutes. Move an object between bins, there and back: an hour and three quarters. In each case, a hundred out of a hundred.
>
> How certain is that? If you see a hundred successes in a hundred attempts, then with ninety-five percent confidence, the true rate is above ninety-seven percent. That's good. It isn't "always".
>
> The imitation, with five times as many demonstrations, manages about a tenth of that for the connector. And the learned policy is faster than the people who showed it: up to three times. Imitation can't do that. Whoever copies never gets faster than the original.
>
> Another university set up the system from the instructions, with its own part. Set-up under three hours, training nineteen minutes, a hundred out of a hundred. For robotics, that's perhaps the most impressive number in the paper.

**On screen:** three pairs of bars, and the ratio 10×, 5×, 1.7×. Then the clock comparison between human and robot. A second lab on the map.

```math
p^{100}=0.05\ \Rightarrow\ p\approx0.970
```

**Source:** Sec. 5, Figs. 6–8, Table 2. The confidence bound is ours.

## 9. Where it stops

> These are short tasks. A few seconds, one arm, a clear end. If the task takes a minute and has ten steps, then the reward at the end is far away, and random attempts don't get there.
>
> The demonstrations help at the start, but then the person is out of the picture. If the robot gets stuck in the same mistake, nobody tells it.
>
> So what if the person stays? Not for the whole time. But to take over for a moment, when it's getting nowhere. That's the next paper, by the same group, and it gets much further with it.

**On screen:** a long task as a chain. The robot gets stuck at link four, over and over. A hand comes in from the edge of the screen.

**Source:** Sec. 6; see [HIL-SERL](hil-serl.md).

## Maths sheet

**M1. RLPD.** SAC with symmetric sampling (50/50), layer normalisation in the critic, and a high update-to-data ratio. No offline pretraining, no cloning term.

**M2. Why LayerNorm bounds Q.** For a last layer Q = wᵀ·relu(LN(ψ)), |Q| ≤ ‖w‖·‖relu(LN(ψ))‖ ≤ ‖w‖·√d (unit gain). So the value can't grow without limit away from the data.

**M3. Reward.** r = log p. With p clipped to [0.01, 1]: r ∈ [−4.6, 0].

**M4. Reference limiting.** Clip e to ±Δ at 1 kHz in the controller, not in the action. Then the target can still travel M·Δ in one policy step, with M = 100 controller ticks.

**M5. Frames.** T̃ = T_{b0}⁻¹T_{bt}. If the whole scene is moved by a rigid G, then T̃ doesn't change: (GT_{b0})⁻¹(GT_{bt}) = T̃.

**M6. Policy.** Tanh-Gaussian over 6 numbers, log π as in SAC.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Demonstrations | 20 | Table 2 |
| Vision | ImageNet-pretrained ResNet-10, then a 2-layer MLP | Sec. 5 |
| Cameras | 2 wrist cameras (1 wrist, 1 side for the bins) | Table 2 |
| Rates | policy 10 Hz, controller 1 kHz | Sec. 4.5 |
| Computer | one RTX 4090 | Sec. 5 |
| Arm | Franka Panda | Sec. 5 |
| Reward | known pose (connector), classifier (cable, bins) | Table 2 |
| Randomised start | 10 × 10 cm, 20 × 20 cm, 20 × 30 cm | Table 2 |
| Learning rates, batch, γ, updates per step | **not in the paper's text**. RLPD uses 20 updates per step and batches of 256; the released code has the values | our note |

```python
# learner
b = concat(demo_buf.sample(128), online_buf.sample(128))
for _ in range(utd - 1): critic_step(b_i)
critic_step(b); actor_step(b); alpha_step(b)

# controller, 1 kHz
e = clip(p_ref - p, -delta, delta)
F = kp * e - kd * v + F_ff + F_coriolis

# environment, 10 Hz
obs  = dict(img=wrist, pose=inv(T0) @ T, vel=..., gripper=...)
T_ref = T @ exp_se3(a[:6] * scale)               # action in the hand's frame
r    = log(clf(img).clamp(min=0.01))
```

The sign convention: the paper uses e = p − p_ref. The code above uses the opposite, so that kp > 0 pulls towards the target.

**Tests for the future code**
1. Move the target 10 cm into a wall: the spring force must not exceed kp·Δ.
2. Shift the entire scene by a constant transform: observations stay identical to within rounding.
3. Every batch contains exactly half demonstrations.
4. The classifier's false positives on policy images fall after each retraining round.
5. Stop the learner for five seconds: the arm must go on at 10 Hz.

**Start small.** Simulated peg insertion in MuJoCo with the same impedance controller. First with the true reward, then with a classifier.

## Check yourself
1. Your demonstrations are all from the same start position. Which of the five building blocks suffers most?
2. Why should the limit be applied at 1 kHz, and not to the policy's action at 10 Hz?
3. How many successes in a row do you need, to claim more than 99% with 95% confidence?
