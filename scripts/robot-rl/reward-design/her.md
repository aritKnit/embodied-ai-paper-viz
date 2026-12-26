# HER: every failure reaches some goal

**Paper:** Andrychowicz et al., NeurIPS 2017, [arXiv:1707.01495](https://arxiv.org/abs/1707.01495)
**The question:** if the reward is "did it work, yes or no", and it never works, what is there to learn from?
**By the end you can:** relabel a trajectory by hand, implement the replay buffer, and say when relabelling is not allowed.
**Assumed:** off-policy actor-critic. **Built here:** goal-conditioned policies and values, hindsight relabelling. Watch [DDPG](../rl-algorithms/ddpg.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. A thousand failures, no information

> A robot arm should slide a puck to a red mark on a long table. The reward is honest: zero if the puck stops at the mark, and minus one otherwise.
>
> The untrained arm swings, and the puck ends up somewhere. Minus one. It swings again. Somewhere else. Minus one. After a thousand attempts, we have a thousand recordings, and every single number in them is the same.
>
> The critic learns quickly. Everything is worth the same. That's a perfect fit, and it's useless. There's no slope to climb.
>
> But look at those recordings as a human would. On the third try, the puck landed twenty centimetres to the left. You learned something from that. You learned how to hit twenty centimetres to the left.

**On screen:** a table with a red mark. Pucks stop all over it. The reward column fills with −1. Then the third puck glows, and its own position gets a small flag.

**Source:** the sliding task is Sec. 4.1; the motivation is Sec. 3.

## 2. How bad is it, exactly?

> Let's measure the problem on something tiny. A row of n lamps, on or off. An action flips one lamp. Start with a random pattern, and try to reach another random pattern. You have n flips. The reward is minus one, until the pattern matches.
>
> If you know the rule, it's trivial. Flip the lamps that differ. But a learner that acts at random has to hit one pattern among two to the power n. With thirteen lamps, that's eight thousand. A random episode finds it about once in six hundred. With forty lamps, it's a trillion patterns. You will never see a success. Not once.
>
> In the paper, a deep Q-network solves this up to thirteen lamps, and then it stops. More training doesn't help, and neither does a larger network. There's nothing in the data.

**On screen:** a row of lamps and the target row above. A counter of patterns: 2¹³ = 8,192, 2⁴⁰ ≈ 1.1 × 10¹². A plot of success against n that falls off a cliff at 13.

**Source:** Sec. 3.1, Fig. 1. The one-in-600 rate is our simulation of 200,000 random 13-flip episodes (0.17%).

## 3. The usual repair, and why it hurts

> The usual repair is to give hints. Reward the arm for bringing the puck closer. This is called reward shaping, and every robotics lab has spent weeks on it.
>
> The authors tried it here, seriously. Distance, squared distance, the change in distance, with different weights. None of them solved any of the tasks.
>
> They give two reasons. First, the hint isn't the goal. Getting closer on average is a different objective from being there at the end. Second, a hint punishes. If the arm touches the puck clumsily and it moves away, that costs something. So the safest thing is never to touch it. The robot learns to keep its hands to itself.
>
> The honest reward, yes or no, has neither problem. It's exactly what we want. It's just silent.

**On screen:** two robots. The shaped one hovers next to the puck, with "−0.3 for touching". The sparse one is free but gets no signal.

**Source:** Sec. 4.4, Fig. 5. The clumsy-touch story paraphrases the paper's second reason.

## 4. Change the question, not the reward

> Here's the idea. The attempt failed at reaching the red mark. But it succeeded, perfectly, at reaching the place where the puck stopped.
>
> So take the recording, and change one thing. Pretend that this place had been the goal all along. Now the last step has a reward of zero instead of minus one. The same movement, the same physics, and suddenly there's a success in the data.
>
> For this, the policy has to know which goal it's working on. So it gets the goal as an extra input. State and goal in, action out. The critic too: how good is this action, in this state, for this goal?
>
> And then every failure is a lesson for some goal. Goals that are near each other need similar movements. So the lessons spread, from the places where pucks happen to land, to the place we care about.

**On screen:** the failed trajectory. The red mark fades, a new flag rises where the puck stopped, and the reward row changes from (−1, −1, −1, −1) to (−1, −1, −1, 0). Then many flags across the table, with their knowledge spreading as overlapping halos.

```math
r_g(s,a)=-\,[\,f_g(s')=0\,],\qquad f_g(s)=\big[\|g-m(s)\|\le\epsilon\big],\qquad \pi(s,g),\ Q(s,a,g)
```

**Source:** Secs. 3.2–3.3. m(s) picks the goal that a state achieves; here it's the object's position.

## 5. By hand

> Four lamps. Start: all off. Goal: all on. The policy, which knows nothing, flips the first lamp, then the third, then the first again. We end with only the third lamp on. Three rewards of minus one.
>
> Now relabel with the final state. The goal is: only the third lamp on. Go through the steps again. After the first flip, lamp one is on: not the goal. Minus one. After the second, one and three: minus one. After the third, only three: the goal. Zero.
>
> The critic now has something. In the last state, for this goal, flipping lamp one is worth zero. One step earlier, it's worth minus one. The values start to count the distance.
>
> And the network can notice what all these examples share: flip a lamp where state and goal differ. That rule isn't about any particular goal. That's why it works for goals that it has never reached. With this trick, the same network solves fifty lamps.

**On screen:** four lamps, three steps, two rows of rewards, original and relabelled. Then the values −2, −1, 0 below the steps. Then n = 50, with the curve no longer falling.

| Step | State after | r for goal 1111 | r for goal 0010 |
|---|---|---|---|
| flip 1 | 1000 | −1 | −1 |
| flip 3 | 1010 | −1 | −1 |
| flip 1 | 0010 | −1 | **0** |

**Source:** Fig. 1 for n = 50. The four-lamp example is ours.

## 6. Why this isn't cheating

> We changed the goal after the fact. Isn't the data now a lie?
>
> Ask what a transition claims. In this state, this action led to that state. That's true, whatever we were hoping for. Physics doesn't know our goal. Only the reward depends on it, and we can compute the reward for any goal we like.
>
> What isn't true any more is that our policy, working on the new goal, would have chosen this action. So the data doesn't come from the current policy. For PPO, that's forbidden: it needs the probability under the policy that acted. A Q-learner doesn't care who acted, or why. So this needs an off-policy method. In the paper, that's DDPG.
>
> There's one real condition. The goal must not change the physics. If the goal were "leave through the left door", and the door only opens for people who chose it, then relabelling would lie.
>
> And one subtle bias. If the world is random, you only relabel with what happened to occur. Lucky outcomes look more reachable than they are.

**On screen:** the transition card (s, a, s′) stays fixed; only the g and r stickers are swapped. Two stamps: "Q-learning: valid", "PPO: not valid".

**Source:** Sec. 3.3 on off-policy requirements. The door and the bias are our remarks; the bias in stochastic worlds was studied in later work.

## 7. Which goals to pretend?

> A recording has fifty steps. Which places should we use as pretend goals?
>
> The final one is the simplest. Better, it turns out: for every step, pick four random moments that came later in the same episode. Whatever was achieved then becomes the goal. This gives many goals at many distances. Some are one step away, and some are forty.
>
> The number four matters. Each real transition is joined by four relabelled ones. So eighty percent of the buffer is hindsight, and twenty percent is the original question. With more than eight, performance drops, because the learner hardly ever sees the goals we actually want.
>
> Goals from random other episodes don't help. Most of them have nothing to do with this movement, so the reward is minus one again.

**On screen:** the timeline of an episode. At step 12, four later moments are picked, and four copies of the transition appear with new flags. A pie: 20% original, 80% relabelled. A small curve against k with its peak at 4–8.

**Source:** Sec. 4.5, Fig. 6 ("future", k = 4 or 8 best).

## 8. The policy that learns from it

> Now the setup, as you'd build it. The policy sees the gripper, the object relative to the gripper, and the target relative to the object. It outputs four numbers: where to move the gripper, and how far to open the fingers. It's deterministic, as in DDPG. Three layers of sixty-four units. No log probability anywhere.
>
> The values have a known range. Each step costs at most one, and the discount is zero point nine eight. So the worst possible value is minus fifty, and the best is zero. The authors clip every target to that range. It's a small line of code that makes an exploding critic impossible.
>
> For exploration: one time in five, a completely random action. Otherwise the policy's action, plus a little noise.
>
> And notice what we didn't need: no reward engineering, no demonstrations for pushing and sliding, and no curriculum. The curriculum creates itself. At first the pretend goals are near, because the arm barely moves things. As it improves, they get further away.

**On screen:** the network with goal input. A gauge for Q with hard stops at −50 and 0. Then the cloud of achieved goals growing outward epoch by epoch.

```math
Q\in\Big[-\frac{1}{1-\gamma},\,0\Big]=[-50,\,0]\quad\text{for }\gamma=0.98
```

**Source:** Sec. 4.1, App. A. The implicit curriculum is mentioned in Sec. 3.3.

## 9. The evidence

> Three tasks in simulation. Push a box, slide a puck, and pick up a box and hold it at a point in the air. Without hindsight, DDPG solves none of them. With it, all three, almost perfectly, using the best relabelling strategy. For pushing and picking, that's about two and a half hours on eight processor cores.
>
> Picking needed a little help. Half of the training episodes started with the box already in the gripper. Otherwise the arm never lifts anything, and then there's no achieved goal in the air to learn from. That tells you where the limit is. Hindsight can only teach what happens by accident.
>
> Then the real robot, without any further training. A camera and a separate network estimate the position of the box. Two successes out of five. The policy had never seen an imprecise position. They trained again, with a centimetre of noise on the observation: five out of five. A small sample. But a good lesson about what simulation leaves out.

**On screen:** three pairs of learning-curve sketches. Then five real trials: ✓✓✗✗✗, "add 1 cm noise", ✓✓✓✓✓.

**Source:** Secs. 4.2, 4.6, Fig. 3, footnote 3, App. A–B. Curves only, so no invented values.

## 10. Where it goes

> Hindsight has clear limits. You need goals that can be read off a state. "The box is here" works. "The kitchen is tidy" is harder. And you need accidents that are at least somewhat related to what you want.
>
> But the idea keeps returning in new clothes. Decision Transformer labels each trajectory with the return it happened to achieve, and later asks for more. Instruction-following robots label a recording with a sentence that describes what happened, even if the operator had something else in mind. It's all the same move. Don't ask whether the attempt succeeded. Ask what it succeeded at.

**On screen:** the flag changes form: a point on the table, then the number R̂, then a sentence: "pushed the sponge to the left".

**Source:** our synthesis. See the Decision Transformer script.

## Maths sheet

**M1. Goal-conditioned Bellman equation.** Q(s, a, g) = r_g(s′) + γ·Q(s′, π(s′, g), g). The goal is constant along the target.

**M2. Validity.** p(s′ | s, a, g) = p(s′ | s, a) is all that relabelling needs. The policy's distribution never appears in M1.

**M3. Value as distance.** If the goal is reached for good after n steps (reward −1 on each step before arrival, 0 from arrival on): Q = −(1 − γ^{n−1})/(1 − γ). For γ → 1 this is −(n − 1).

**M4. No terminal state.** Episodes don't end at success, and the paper keeps the discount on the last transition as well (App. A). So success means "arrive and stay".

**M5. Share of relabelled data.** k/(k + 1): 0.8 for k = 4, 0.89 for k = 8.

**M6. Is log π available?** Not needed. The actor is deterministic. HER with SAC works in the same way.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Episode | 50 steps; each step is 10 simulator steps of 0.002 s, so 0.02 s | Sec. 4.1 |
| Success distance | 7 cm (push, pick), 20 cm (slide) | Fig. 3 |
| Networks | 3 × 64, ReLU, tanh output scaled to ±5 cm | App. A |
| Adam lr | 1e-3 for both | App. A |
| γ | 0.98 | App. A |
| Target clip | [−50, 0] | App. A |
| Target networks | updated once per cycle with decay 0.95 | App. A |
| Cycle | 16 episodes, then 40 updates with batch 128 | App. A |
| Epoch | 50 cycles; 200 epochs | App. A |
| Buffer | 1e6 transitions | App. A |
| Exploration | 20% uniform; else Gaussian with 5% of the range | App. A |
| Inputs | normalised with running statistics, clipped to ±5 | App. A |
| Actor penalty | squared pre-activations | App. A |
| Parallel | 8 workers, parameters averaged | App. A |
| k | 4, "future" | Sec. 4.5 |

```python
def sample(buf, batch, k=4):
    ep, t = random_episodes(batch), randint(0, T, batch)
    s, a, s2, g = buf.obs[ep, t], buf.act[ep, t], buf.obs[ep, t+1], buf.goal[ep]
    her  = rand(batch) < k / (k + 1)
    fut  = randint_between(t + 1, T + 1)               # achieved at t+1 .. T
    g    = where(her, buf.achieved[ep, fut], g)
    r    = -(norm(buf.achieved[ep, t+1] - g) > eps)    # recompute, never reuse the stored reward
    return s, a, r, s2, g

y = (r + 0.98 * Q_t(s2, mu_t(s2, g), g)).clamp(-50, 0)
```

**Tests for the future code**
1. The four-lamp episode gives the reward rows in section 5.
2. With `fut = t + 1` the relabelled reward is always 0.
3. About 80% of a large batch has a changed goal for k = 4.
4. Bit flipping: DQN alone fails at n = 20, and with relabelling it succeeds.
5. The critic never leaves [−50, 0] in its targets.

**Start small.** Bit flipping with a single hidden layer of 256 units (App. A). It runs on a laptop and shows the cliff in section 2.

## Check yourself
1. The final state equals the start: the arm never touched the box. What does relabelling teach, and could that be a problem?
2. Why must the reward be recomputed for the original goal's transitions too, if you change ε?
3. Formulate a goal for "drive to the charging station without collisions". Which part can be relabelled?
