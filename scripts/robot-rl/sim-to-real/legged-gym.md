# Legged Gym: four thousand robots, twenty minutes

**Paper:** Rudin, Hoeller, Reist, Hutter, CoRL 2021, [arXiv:2109.11978](https://arxiv.org/abs/2109.11978)
**The question:** what changes in reinforcement learning when data suddenly costs nothing?
**By the end you can:** choose robots, steps and batch sizes, handle time-outs correctly, and write a curriculum in five lines.
**Assumed:** PPO and advantages, the ANYmal control stack. **Built here:** massively parallel training, bootstrapped resets, a game-like curriculum. Watch [PPO](../rl-algorithms/ppo.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The slowest part of your research

> You change one weight in the reward. Then you wait until tomorrow to see whether it was a good idea. Next change, next day. After a month, you've had thirty ideas checked.
>
> Where does the time go? Into the simulation. The physics runs on the processor, a few dozen robots at a time. The network runs on the graphics card. And between the two, data is copied back and forth, at every step.
>
> What if everything lived on the graphics card? The physics, the observations, the network, the learning. No copying. Then you don't simulate thirty robots, but thousands.
>
> This paper does that, and gets a robot to walk on rough ground in twenty minutes. On flat ground, in under four. But the interesting part isn't the speed. It's what they had to change in the algorithm.

**On screen:** a calendar with one idea per day. Then the data path: CPU ↔ GPU with a traffic jam, and the version in which everything is on one chip.

**Source:** abstract, Secs. 1–2. Isaac Gym, one RTX A6000.

## 2. More robots, or longer steps?

> The learner needs a batch. Say, a hundred thousand steps. You can get that from ten robots that each walk ten thousand steps. Or from four thousand robots with twenty-four steps each. The same number.
>
> The second is much faster, because the robots run at the same time. So as many robots as possible, and as few steps as possible?
>
> There's a limit. Twenty-four steps are half a second. That's less than one stride. How is a robot to find out within half a second that a movement was good? By the critic. It estimates what comes after, and the rest is cut off there.
>
> Let's calculate. The advantage estimator weighs the future by gamma times lambda at each step: zero point nine four. After twenty-four steps, twenty-three percent of the weight is still left. So they're cutting off something that isn't quite negligible. With fewer than about twenty-five steps, the authors see training begin to suffer.

**On screen:** one rectangle, robots × steps = 98,304, being stretched: 10 × 9,830 … 4,096 × 24. Beneath it, the decaying curve (γλ)^k with a cut at 24.

```math
B=n_{\text{robots}}\cdot n_{\text{steps}}=4096\times24=98{,}304,\qquad (\gamma\lambda)^{24}=(0.99\cdot0.95)^{24}\approx0.23
```

**Source:** Sec. 2.2.1, Table 3. The weight calculation is ours. Note that the paper warns about fewer than 25 steps and uses 24.

## 3. The bug that everybody has once

> Each episode ends after twenty seconds, even if the robot is still walking happily. You have to start afresh now and then. That's a time limit.
>
> Now the critic learns. In the last step before the limit, what's the value of this state? If you treat it like a fall, the answer is: nothing comes after this. Value almost zero.
>
> But the robot was walking perfectly. If it gets one point per step, with a discount of zero point nine nine, this state is worth a hundred. An instant before, in the same posture, the critic said a hundred. Now it's told: one. The robot's observation doesn't contain the clock, so it can't know why.
>
> For the learner, that looks like a random punishment for walking well. And with thousands of robots, resets happen all the time. The repair is one line. If the end is a time-out, add the critic's own estimate for the final state. If it's a fall, don't. The authors measure ten to twenty percent more reward.

**On screen:** two endings side by side: a fall and a clock. The value target: 1 for the fall, 1 + 99 for the clock. Then the wrong version, with a tooth in the critic's value at each reset.

```math
V^{\text{targ}}=r+\gamma\cdot\begin{cases}0&\text{fell}\\ V(s_{T})&\text{time-out}\end{cases},\qquad \sum_{k\ge0}0.99^k=100
```

**Source:** Sec. 2.2.2, App. A.2. The numbers for a constant reward are ours.

## 4. A video game for robots

> Now the terrain. We've seen two clever curricula: exams at the boundary, and a particle filter. With thousands of robots, there's a much simpler way.
>
> Build one large map. Slopes, rubble, obstacles, stairs. In one direction, it gets harder: steps from five centimetres up to twenty. And put the robots on it, everyone at the beginning.
>
> The rule is that of a video game. Whoever makes it out of their square moves up one level. Whoever covers less than half of the required distance moves down. Whoever completes the last level is sent back to a random one.
>
> That's all. Nobody computes a probability. The thousands of robots themselves are the distribution. If you look at the map during training, you see how good the policy is: it's where the crowd is standing. The last rule matters too. Without it, everyone would be at the top, and would forget how to walk on easy ground.

**On screen:** the map from above, with 4,096 dots. After 500 iterations the crowd has passed the slopes; after 1,000 it reaches the top. Loopers jump back.

**Source:** Sec. 3.1, Figs. 2–3 (8 m tiles; slope up to 25°).

## 5. The policy and its reward

> The policy sees the body's velocity, the direction of gravity, twelve joint angles and speeds, its last action, the command, and this time also the ground: a hundred and eight height measurements around the robot. It outputs twelve joint targets, fifty times a second. A Gaussian, as usual.
>
> The reward has nine terms. The main one asks: how close is my velocity to the commanded one? e to the minus error squared over a quarter. If you're exact, you get the full point. If you're half a metre per second off, thirty-seven percent.
>
> The others are small. Don't bounce. Don't use much torque. Don't change the action abruptly. And one is a bit unusual: a reward for long steps. Without it, the robots shuffle along with tiny ones.
>
> You see, the reward is still handwork. But now you know after twenty minutes whether a term helps. That changes the way one works. It's no longer theory, it's trying things out.

**On screen:** the height samples as a grid of dots around the robot. The kernel exp(−e²/0.25) with the points (0, 1) and (0.5, 0.37). The nine terms as mixing-desk sliders.

```math
r_{\text{vel}}=\exp\!\Big(-\frac{\|v^{*}_{xy}-v_{xy}\|^2}{0.25}\Big),\qquad a_t\sim\mathcal N(\mu_\theta(o_t),\sigma^2)\in\mathbb R^{12}
```

**Source:** Sec. 3.2, Table 2. The entropy bonus is 0.01, so the policy stays random for longer.

## 6. PPO, with a thermostat

> The learning rule is ordinary PPO. Clip zero point two. Five passes over the data, in four large pieces of twenty-four thousand samples each. Large pieces, because the robots all do similar things at the same time.
>
> There's one trick with the step size. After each update, measure the KL divergence between the old and the new policy. Is it more than twice the target? Then make the learning rate smaller. Less than half? Make it larger. The target is zero point zero one. That's the same number as the budget in TRPO.
>
> So here all the ideas come together again. The clip limits each sample. The thermostat keeps the overall change in behaviour constant. And nobody needs to know the right learning rate.
>
> Count the whole run. Fifteen hundred updates of ninety-eight thousand steps. A hundred and forty-seven million steps. At fifty per second, that's thirty-four days of walking, in twenty minutes.

**On screen:** the KL as a needle in a band, the learning rate as the control. Then the counter: 147 M steps = 34 days; 20 min of real time; a factor of about 2,450.

```math
\alpha\leftarrow\begin{cases}\max(10^{-5},\alpha/1.5)&KL>2\cdot0.01\\ \min(10^{-2},1.5\,\alpha)&KL<0.5\cdot0.01\end{cases}
```

**Source:** Table 3, Algorithm 1, Sec. 4.2. The conversion is ours.

## 7. How many robots is too many?

> Then more must be better. Twenty thousand robots? They measured it. Keep the batch size fixed, and use more and more robots. Each one then walks fewer steps. The time per update falls. But beyond a certain point, the result gets worse, because the snippets are too short.
>
> The other direction isn't good either. A few robots with long recordings: slow, and all the data looks alike.
>
> The best range is between two and four thousand robots, with a batch of one or two hundred thousand. That's a useful rule of thumb, and it fits on one graphics card: four thousand robots need nine gigabytes at most.
>
> So even when data costs nothing, there's an optimum. The learner isn't short of samples any more. It's short of variety, and of patience.

**On screen:** the reward against the number of robots at constant batch size: rising, a plateau at 2,048–4,096, falling. Labels at the ends: "too similar", "too short".

**Source:** Sec. 4.1, Fig. 4, App. A.1. The curve is to be drawn as a qualitative sketch.

## 8. On the robot

> In simulation, the policy climbs stairs with steps of twenty centimetres almost without fail. For slopes, twenty-five degrees is the end.
>
> For the real robot, some things are added that we know: noise on all measurements, random friction, a push every ten seconds, and the learned motor model from the ANYmal paper. The heights come from a map that the robot builds with a laser scanner.
>
> It works. ANYmal climbs stairs with a policy that took twenty minutes. But with some caution. They lowered the maximum speed to zero point six metres per second. The weak point is the map: it's sometimes wrong, and the policy trusts it. In simulation, the heights were noisy, but never entirely false.
>
> And the authors are honest about their goal. They didn't want the most robust controller. They wanted a fast one. The robustness of the last paper, with its teacher and its student, could be combined with it. Others have done that since.

**On screen:** success over step height: near 100% up to 0.2 m. Then the elevation map with a hole in it, and the foot going there.

**Source:** Secs. 3.3, 4.2, 4.3, 5, Table 4.

## 9. What it changed

> The code was published, and that may be the most important result. Most of the walking robots you've seen in videos since then began in a relative of this program.
>
> When something becomes a hundred times faster, it doesn't only get faster. You use it differently. You try rewards like you try out parameters. Eureka, which lets a language model write sixteen rewards at a time, isn't possible without this.
>
> And it's a good test for the ideas in this series. PPO throws its data away. We called that wasteful. Here you see why nobody minds. When the world runs inside the graphics card, simplicity wins against thrift. On a real robot, it's the other way round. That's where we're going next.

**On screen:** the balance: "simulation: samples cheap → PPO" and "reality: samples dear → off-policy, models, demonstrations". The arrow points to DayDreamer and SERL.

**Source:** our synthesis. See the [Eureka](../reward-design/eureka.md) and [SERL](../real-world-rl/serl.md) scripts.

## Maths sheet

**M1. GAE with truncation.** The rollout ends at n_steps without the episode ending: bootstrap with V(s_{t+n}). A time-out inside the rollout: add γV(s_T) to the reward and set done = 1. A fall: done = 1 without bootstrap.

**M2. Effective horizon of GAE.** 1/(1 − γλ) = 16.8 steps, or 0.34 s at 50 Hz. The critic covers everything beyond.

**M3. Order of events.** V(s_T) must be evaluated on the state before the reset. Many simulators return the observation after it. Without the final observation, V(s_{T−1}) is the common substitute.

**M4. Updates per iteration.** 5 epochs × 4 minibatches = 20 gradient steps. 1,500 iterations: 30,000 gradient steps.

**M5. Policy.** Diagonal Gaussian with a state-independent σ; log π is exact.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Robots × steps | 4096 × 24 = 98,304 | Table 3 |
| Minibatch | 24,576 | Table 3 |
| Epochs, clip, entropy | 5, 0.2, 0.01 | Table 3 |
| γ, λ | 0.99, 0.95 | Table 3 |
| Learning rate | adaptive, KL target 0.01, range 1e-5 to 1e-2 | Alg. 1 |
| Iterations | 1,500 on rough terrain | Sec. 4.2 |
| Rates | policy 50 Hz, physics 0.005 s (4 per action) | App. A.1.1 |
| Episode | 20 s | Sec. 2.2.1 |
| Reward weights (× dt) | linear velocity 1, angular velocity 0.5, vertical and roll/pitch motion 4 and 0.05, joint motion 0.001, torque 2e-5, action rate 0.25, collisions 0.001, air time 2 | Table 2 |
| Terrain | 8 m tiles: slope 0–25°, rough ±0.1 m, stairs 0.3 m wide and 5–20 cm high, obstacles up to ±0.2 m | Sec. 3.1 |
| Randomisation | friction 0.5–1.25; push every 10 s up to ±1 m/s | Sec. 3.3 |
| Noise | joint angle ±0.01 rad, joint speed ±1.5 rad/s, linear velocity ±0.01 m/s in our copy, angular ±0.2 rad/s, gravity ±0.05, heights ±0.1 m | Table 4 |
| Network size, PD gains | **not stated in the paper**. The released code has them | n/a |

```python
obs, rew, fell, timeout = env.step(actor.sample(obs))
rew  = rew + gamma * critic(obs_before_reset) * timeout
done = fell | timeout

# curriculum, only for the robots that are being reset
dist = norm(pos - origin)
up   = dist > tile / 2
down = (dist < 0.5 * norm(cmd_xy) * episode_len) & ~up
level += up.int() - down.int()
level  = where(level > max_level, randint_like(level, max_level + 1), level.clamp(min=0))
```

**Tests for the future code**
1. Constant reward 1, γ = 0.99, no falls: the critic converges to 100, with no dips at time-outs.
2. Same without the time-out line: the critic settles clearly lower.
3. Curriculum with a fake robot of fixed ability: the levels gather around that ability, instead of spreading.
4. The KL stays within 0.005–0.02 for most iterations.
5. exp(−0.5²/0.25) = 0.368.

**Start small.** Flat ground first (under four minutes on their hardware). Then stairs without the curriculum, to see what it's worth.

## Check yourself
1. You halve the control rate to 25 Hz and keep 24 steps. What changes in M2, and what would you adjust?
2. Why is it dangerous to put the remaining time into the observation, if the robot is to walk without a limit later?
3. Why does the KL thermostat need large minibatches?
