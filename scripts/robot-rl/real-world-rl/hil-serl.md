# HIL-SERL: a hand on the shoulder

**Paper:** Luo, Xu, Wu, Levine, 2024, [arXiv:2410.21845](https://arxiv.org/abs/2410.21845)
**The question:** what is the smallest amount of human help that makes real-robot RL work on almost anything?
**By the end you can:** store corrections in the right buffers, combine a continuous actor with a discrete gripper critic, and tell reactive from open-loop skills.
**Assumed:** everything from the SERL script. **Built here:** interventions as off-policy data, hybrid action spaces. Watch [SERL](serl.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Stuck, four hundred times

> The robot has to put a memory module into a computer. It's learned a great deal already. It grasps it, brings it over, sets it down. And there it gets stuck. The module is tilted by two degrees. It presses, nothing happens, end of attempt.
>
> Next attempt: the same thing. It's been like this for four hundred attempts. The critic has never seen what's behind it. All values there are bad, because nothing ever came of it.
>
> You're standing next to it, and you can see what's wrong. Tilt it back a bit, then press. That would take you two seconds. But in the methods so far, you aren't allowed to say anything. You showed twenty demonstrations at the beginning, and after that you're only the audience.
>
> So let's change that. You get a joystick.

**On screen:** the module at an angle on the slot. The counter of attempts runs. Next to it, a person, whose hand twitches towards the joystick.

**Source:** motivation in Secs. 1 and 3.4. The four hundred attempts are our illustration.

## 2. Take over, and let go

> The rule is simple. The policy drives. When it's getting nowhere, you take over, for a few steps. Then you let go. Several times in one attempt, if necessary.
>
> Where does the data go? That's the crux. Your corrections go into the memory for demonstrations. And also into the one for own experience. What the policy did itself, before and after, goes only into the second.
>
> Each batch still takes half from each. So your two seconds are seen again and again, and don't drown.
>
> And notice the difference from imitation. Nobody says: do exactly what the person did. The correction is a transition like any other. State, action, reward, next state. The critic checks what it was worth. If your correction was clumsy, it gets a low value. The policy may do it better than you.

**On screen:** an attempt as a line: green (policy), orange (human), green. The orange piece falls into both containers, the green ones only into the right-hand one.

**Source:** Secs. 3.1, 3.4.

## 3. Why the same thing fails with imitation

> There's a well-known method that also uses corrections, but as imitation. You collect everything the person did, and copy it. It's called DAgger. Give both methods the same amount of human help. For the memory module: twenty-nine percent with imitation. A hundred with reinforcement learning.
>
> Why? The one that imitates takes every correction as the truth. But people are imprecise. Two people correct in two different ways, and squared error takes the average. And in the last millimetre, the average is wrong.
>
> The one that learns by reinforcement has a judge. Did the module go in? The corrections only show it a region that it wouldn't have found by itself. What's best there, it works out itself.
>
> So the human contribution isn't the solution. It's exploration. You take the robot by the shoulder, and lead it into the right room. It finds the light switch on its own.

**On screen:** the state space as a flat with rooms. The policy wanders in the first room, and the orange arrow leads through the door. Then two bars: 29 and 100.

**Source:** Table 1 (HG-DAgger with the same number of episodes and interventions).

## 4. The help must fade

> At the beginning, you intervene often. After a while, less. In the end, not at all. They plot this: the share of steps that a person takes over. It falls towards zero, for every task. That's a wonderful progress indicator, because it's in human units. It says how much you're still needed.
>
> There's one trap, and it's instructive. Don't always help to the very end. Suppose you take over every time shortly before the goal, and lead it in. What does the critic learn? In this state, things almost always turn out well. The value is high. But that's thanks to you, and not to the policy.
>
> The authors warn about it. The value becomes too optimistic, and the training gets unstable. So short nudges, then let go, and let it fail sometimes. If you've ever taught a child to ride a bicycle, you know this.

**On screen:** the intervention rate over time, falling to zero. Then a state just before the goal, where the value is 0.95 with help, and 0.3 without. The label: "credit goes to the wrong one".

**Source:** Secs. 3.4–3.5, 4.3, Fig. 5. The values are ours.

## 5. Two kinds of action

> A detail of the policy, which you'll need as soon as a gripper is involved. The arm moves continuously. Six numbers, a Gaussian. But the gripper has only three options: open, close, leave it.
>
> If you press that into a Gaussian, you get a gripper that flutters around the middle. So they separate it. For the arm, the usual actor-critic. For the gripper, a second critic of its own, of the kind we know from Atari. Three outputs, one value each, take the best. With two arms, there are nine combinations.
>
> When acting, first the continuous part is drawn, then the discrete one is looked up, and the two are put together.
>
> So half of this policy is a distribution, with a log probability and an entropy. The other half is a maximum over a table. That's allowed. Each half learns with the rule that suits it.

**On screen:** the state goes into two branches. Left: a six-dimensional cloud. Right: three bars, "open", "close", "stay", the highest one lit. They join to form one action.

```math
a=(a^c,a^d),\quad a^c\sim\pi_\theta(\cdot|s),\quad a^d=\arg\max_{a'}Q^d_\psi(s,a');\qquad y^d=r+\gamma\,\bar Q^d\big(s',\arg\max_{a'}Q^d_\psi(s',a')\big)
```

**Source:** Sec. 3.3, Eq. 3. The target is written in the double-DQN form; check Eq. 3 for the exact variant.

## 6. What it can do

> The list is remarkable. Insert a memory module. Mount a drive. Pick up a U S B stick, and plug it in. Clip a cable into its holder. Assemble a shelf from parts, with two arms. Fit a car's dashboard. Put a timing belt over pulleys: soft, changing shape, with two arms at the same time, six hours of training.
>
> And then two that look like circus tricks. Flip an object in a pan. And whip a single block out of a Jenga tower.
>
> A hundred out of a hundred, for almost every task. In one to two and a half hours of training, mostly. The imitation with the same help gets fifty percent on average. And the learned policy is nearly twice as fast: five point four seconds instead of nine point six.

**On screen:** a mosaic of the tasks, with training time and two bars each. The timing belt stands out: 2 against 100.

**Source:** Table 1. The complete shelf was tested ten times (10/10), the others 100 times.

## 7. Two very different skills

> Now look inside. The policy is a Gaussian, so it tells us how certain it is. The authors plot the spread over time, for two tasks.
>
> The memory module. At the beginning, the spread is large: around zero point six. It's still far away, and it doesn't matter exactly how you approach. Closer to the slot, it gets narrow. There, every action counts. That's a policy that looks, and reacts.
>
> The Jenga whip. The spread is almost zero, from the first to the last moment. There's nothing to react to. The movement takes a fraction of a second. By the time the image has been processed, it's over. This policy has learned one precise movement by heart, and refined it with each attempt.
>
> The same algorithm has found both. For the one a feedback controller, and for the other a feedforward one. Nobody told it which kind of problem it was.

**On screen:** two plots of σ over time: RAM falls from 0.6 to small, Jenga lies flat near 0. Beneath: "feedback" and "feedforward".

**Source:** Sec. 5.2, Fig. 8.

## 8. Which part does the work?

> They leave things out. Without demonstrations and without corrections: zero, on all three test tasks. With demonstrations, but without corrections: forty-eight percent for the memory module, and zero for the dashboard. The full version: a hundred, everywhere.
>
> For flipping in the pan, the demonstrations are enough. It's short, and you can't intervene in the middle of a toss anyway. So corrections matter most when the task has several stages, and you can get stuck in between.
>
> Other methods, which build on a cloned policy and improve it, do well when the cloning was already good, and fail otherwise. If the foundation is at zero, there's nothing to correct.

**On screen:** the table as a heat map: three tasks, versions of the method from "nothing" to "everything". The dashboard column stays black until the last row.

**Source:** Table 1b, Sec. 4.5. The paper's text and its table disagree on the diffusion policy's dashboard score (28 and 18%), so we leave that out.

## 9. The bill

> Is it practical? One person, one to two hours, one graphics card. For a factory task that then runs a million times, that's very little.
>
> But each task starts from zero. The robot that can insert the memory module doesn't know anything about the belt. And there was little variation: the same objects, the same light. Whether it works in a strange kitchen wasn't tested.
>
> So there are now two worlds in robotics. Here, one skill, perfect, in an hour. There, the large models that can do a thousand things, but each of them only fairly well. The next paper tries to bring the two together. Take a large model, and let it learn from its own mistakes.

**On screen:** a plane with axes "number of tasks" and "reliability". HIL-SERL at the top left, the large models at the bottom right. An arrow from the second towards the top right.

**Source:** Sec. 6; see [π*0.6](pi-star-0-6.md).

## Maths sheet

**M1. Buffers.** D_demo ← demonstrations ∪ interventions. D_RL ← policy steps ∪ interventions. Batch: half and half.

**M2. Why interventions are allowed off-policy data.** The critic's target uses a′ ~ π, not the person's next action. So the source of a doesn't matter.

**M3. The trap.** The target is unbiased for one step. But if interventions always follow state s, then D contains almost no transitions of π from there, and Q(s, π(s)) is pure extrapolation.

**M4. Gripper critic.** Input: state only. Output: 3 or 9 values. ε-greedy or human data provides the exploration.

**M5. Critical states.** Var over a + U(−0.2, 0.2) of Q(s, a), with 100 samples (Eq. 4): large where small changes in the action matter.

**M6. Confidence.** 100/100 gives p > 0.970 at 95%. 10/10 only gives p > 0.741.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Demonstrations | 20–30 | Sec. 3.5 |
| Classifier | about 200 positive and 1,000 negative images, > 95% accurate, 5 minutes to collect | Sec. 3.5 |
| Images | 128 × 128 after cropping; ImageNet ResNet-10, shared | Sec. 3.3 |
| Action | 6-D twist per arm in the hand's frame; gripper open, close, stay | Sec. 3.3 |
| Dynamic tasks | commanded forces (feedforward wrench) | Sec. 3.3 |
| Device | SpaceMouse | Sec. 3.4 |
| Training | 1–2.5 h for most, 6 h for the belt, one RTX 4090 | Table 1 |
| Monitor | intervention rate, averaged over 20 episodes | Sec. 4.3 |
| Learning rates, batch, γ, updates per step | in the supplement, **not in our copy** | n/a |

```python
a_pi = concat(pi.sample(s), Qd(s).argmax())
a_h, active = spacemouse.read()
a = a_h if active else a_pi
s2, r, done = env.step(a)                       # store the action that was EXECUTED
rl_buf.add(s, a, r, s2, done)
if active: demo_buf.add(s, a, r, s2, done)

b = concat(demo_buf.sample(n//2), rl_buf.sample(n//2))
critic_c_step(b); critic_d_step(b); actor_step(b)
```

**Tests for the future code**
1. During an intervention, the stored action equals the human's, not the policy's.
2. An intervention increases both buffers by one, a policy step only the RL buffer.
3. The argmax of the gripper critic is stable: hysteresis or "stay" prevents fluttering.
4. In a 2-D maze with a narrow door: plain SAC with sparse reward fails, five short interventions are enough.
5. The intervention rate falls over the training. If it doesn't, check the reward classifier first.

**Start small.** The 2-D maze from test 4 with the arrow keys as the "SpaceMouse". That's an afternoon, and you feel M3 for yourself.

## Check yourself
1. You only intervene when the robot does something dangerous, never when it's stuck. What does the critic learn?
2. Would HIL-SERL's data be usable for training IQL afterwards? What would you expect?
3. How would the σ curve look for screwing in a light bulb?
