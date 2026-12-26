# Eureka: let a language model write the reward

**Paper:** Ma et al., ICLR 2024, [arXiv:2310.12931](https://arxiv.org/abs/2310.12931)
**The question:** reward functions are code, and people are bad at writing them. Can a language model do it, if it's allowed to see what happens?
**By the end you can:** separate the fitness from the reward, build the search loop, and judge when it's worth its compute.
**Assumed:** reinforcement learning with PPO, prompting. **Built here:** the reward design problem, evolutionary search over programs, reward reflection. [PPO](../rl-algorithms/ppo.md) is the inner loop.

Lines starting with `>` are narration, spoken word for word.

## 1. The number twenty

> A simulated hand has to turn a cube to a target orientation. You're the engineer. You write a reward. Something like: e to the minus k times the angle error. The closer, the better.
>
> What's k? Try twenty. Now compute it. At a tenth of a radian, the reward is zero point one four. At half a radian, five hundred-thousandths. At one radian, two billionths. The hand starts far from the target, and from there, the reward is a flat plain. It learns nothing.
>
> Try two. At one radian you now get zero point one four, and there's a slope to follow. The hand turns.
>
> One number in one line decided between a skill and a paperweight. And nothing in the code warned you. You found out after an hour of training. Now imagine ten such terms, with ten such numbers. That's a normal week in robot learning.

**On screen:** exp(−kθ) for k = 20 and k = 2 over 0–π. A hand on the plain, and a hand on the slope.

```math
e^{-20\cdot0.5}=4.5\times10^{-5},\qquad e^{-20\cdot1}=2.1\times10^{-9},\qquad e^{-2\cdot1}=0.135
```

**Source:** the exp(−20·rot_diff) term appears in the paper's example, App. G.1. The analysis is ours.

## 2. Two different things called reward

> Let's untangle something. There are two functions here, and we tend to mix them up.
>
> The first says what we want. Did the cube reach the orientation, yes or no? How far did the robot run? It's easy to write, and often hard to learn from. The paper calls it the fitness.
>
> The second is a teaching device. It gives credit for small progress, and penalises jerky motion. Nobody cares about its value. It's good if, after training on it, the first number is high.
>
> So designing a reward is an optimisation problem itself. The variable is a program. The score is the fitness, after a complete reinforcement learning run. No gradient, and each evaluation costs up to hours. That's a search, and usually the search algorithm is a tired graduate student.

**On screen:** two nested loops. Inner: policy trained on reward R. Outer: R is edited, and judged by the fitness F. The person in the outer loop looks exhausted.

```math
\max_{R}\ F\big(\pi^*_R\big),\qquad \pi^*_R=\mathcal A_M(R)=\arg\max_\pi\ \mathbb E_\pi\Big[\sum_t\gamma^t R(s_t,a_t)\Big]
```

**Source:** Definition 2.1. The arg max is the ideal; in practice it's one PPO run.

## 3. First attempt: just ask

> So ask a language model. It has read a lot of code, and a lot of robotics. "Write a reward function that makes the hand turn the cube."
>
> The first problem is mundane. It doesn't know your variables. Is it called object rotation, or cube quat? Is it a tensor for thousands of environments? The code doesn't run.
>
> The authors' solution is simple. Paste in the source code of the environment. Not the reward, just the part that defines the observations. Now the model sees what exists, what it's called, and what shape it has.
>
> The second problem is deeper. The code runs, but the k is wrong. The model can't know which number works. You couldn't either. The information isn't in the text. It's in the physics, and in the learning process.

**On screen:** prompt with the environment code; the generated reward uses the correct names (green). Then the training curve: flat. A question mark over "temperature = 20".

**Source:** Sec. 3.1, App. A and D.

## 4. Sample many

> So don't ask once. Ask sixteen times. The answers differ: other terms, other weights. Some crash. But the chance that all sixteen crash is tiny. In every environment, at least one of the first sixteen ran.
>
> Think about that. If half of the programs fail, the probability that sixteen fail together is one in sixty-five thousand. Sampling turns an unreliable author into a reliable source.
>
> Train a policy with each one, in parallel. Thousands of simulated robots on a graphics card make that feasible. Measure the fitness. Keep the best.
>
> Is that enough? The authors test it. Thirty-two samples in one round, without any iteration. It's worse than two rounds of sixteen. The same budget, with less result. So the second look is worth more than more tickets in the lottery.

**On screen:** sixteen programs fan out, four crash, twelve training curves grow, one wins. Then two strategies with equal budgets: 32 × 1 against 16 × 2.

```math
P(\text{all 16 fail})=p^{16}:\quad p=0.5\Rightarrow1.5\times10^{-5}
```

**Source:** Sec. 3.2, Sec. 4.3, Fig. 5. The probability assumes independent samples with p = 0.5, our illustration.

## 5. Show it what happened

> What does the second look consist of? You could just report the score. "Zero point three. Do better." That's not much to go on.
>
> A good engineer looks inside. How did each term behave during training? So the reward program must return its parts separately. During training, record each part at regular checkpoints, along with the fitness. Then give the model the table, as text.
>
> Now it can reason. The rotation term stays at zero from beginning to end: it isn't teaching anything, so change its temperature. The velocity penalty is a hundred times larger than everything else: scale it down. This term doesn't move at all: throw it out, or rewrite it.
>
> The paper calls this reward reflection. If you leave it out, the average score drops by almost twenty-nine percent. It's credit assignment, done with words.

**On screen:** three sparkline rows: "rotation_reward: 0.00, 0.00, 0.00", "ang_vel_penalty: −3.1, −2.8 …", "success: 0.02 …". The model's comment points at the flat line. The new code has temperature 2.

**Source:** Sec. 3.3, App. A (prompt tips), App. F (28.6%). The numbers in the sketch are illustrative.

## 6. The loop, complete

> Here's the algorithm. Prompt the model with the task, and the environment code. Draw sixteen rewards. Train sixteen policies. Pick the best by fitness. Write the reflection. Put the best program and its reflection into the next prompt, and ask for improved versions. Five rounds.
>
> That's an evolutionary algorithm. A population, a selection, and mutation. The unusual part is the mutation. In normal evolution, it's blind. Here, it has read the experiment's log.
>
> Count what one search costs. Five rounds of sixteen: eighty trained policies. On eight large graphics cards, that's less than a day. For a task that a simulator can run thousands of times in parallel, it's fine. For a real robot, it's out of the question.

**On screen:** the loop with five generations. A family tree of programs with their fitness; the winning branch in yellow. Counter: 80 policies.

**Source:** Algorithm 1, Sec. 3.2 (K = 16, N = 5), App. D.4 (8 × A100, under a day).

## 7. The policy underneath

> Where's the reinforcement learning? In the inner loop, and it's ordinary. PPO, with a Gaussian policy, a critic, and the settings that came with each environment. Nothing was tuned for the generated rewards.
>
> But let's see what the reward does in there, mathematically. The policy gradient is the average of grad log pi, times the advantage. The reward enters only through the advantage.
>
> Two consequences. Add a constant to the reward, and with a good critic the advantage hardly changes. The constant is learned and subtracted. But change the relative scale of two terms, and you change which actions count as better than average. So the ratios between terms matter, and the offset mostly doesn't.
>
> And a flat term contributes zero advantage. Everywhere. That's the mathematical meaning of the sentence "this component doesn't change". It's what the reflection looks for.

**On screen:** the policy gradient with Â highlighted. Two terms feed it. The first is constant, and its contribution to Â cancels to zero. The second is steep and dominates.

```math
\nabla_\theta J=\mathbb E[\nabla_\theta\log\pi_\theta(a|s)\,\hat A(s,a)],\qquad R\to R+c\ \Rightarrow\ V\to V+\tfrac{c}{1-\gamma},\ \ A\to A
```

**Source:** PPO is the fixed inner algorithm (Sec. 4). The invariance is standard; it assumes episodes without early termination. If falling ends the episode, a positive constant is a survival bonus.

## 8. The evidence

> Twenty-nine tasks, with ten kinds of robots. Nine classic ones, from cart-pole to a humanoid, and twenty that involve two dexterous hands. The comparison is with the rewards written by the researchers who built those environments.
>
> The generated rewards do better on eighty-three percent of the tasks, with an average improvement of fifty-two percent. On all of the classic tasks, they're at least as good. On the hands, in fifteen of twenty.
>
> Are they just rediscovering what people wrote? No. The authors compared, state by state, how the two rewards rate the same situation. The correlation is mostly weak. In a few cases it's negative, and the result is still better. For the hand that turns a cube: a correlation of minus zero point two six, and a score one point four five times the human one.
>
> So the human reward wasn't the truth. It was one possible teacher.

**On screen:** 29 dots, normalised by the human result at 1. Then the scatter of correlation against score, with the shadow hand at (−0.26, 1.45).

**Source:** abstract, Secs. 4.2–4.3, Fig. 4, Fig. 6, App. G.2. The scores are normalised so that 0 is training on the sparse fitness and 1 is the human reward, and clipped to [0, 3] per task before averaging (App. D).

## 9. Pens, and people

> The showpiece is a hand spinning a pen, as students do in lectures. Directly, it doesn't work, even with a good reward. So first they learn to turn the pen to random orientations, and then fine-tune on the sequence of a spin. Only the combination spins. A good reward didn't replace a good curriculum.
>
> People can step in, too. Give the system a mediocre human reward as its starting point, and it improves on it. It does better than either alone. Or write feedback in plain words. For a running humanoid, people asked for a more natural gait. The result was slower, five point six metres per second instead of seven point five. And fifteen of twenty viewers preferred it.
>
> That's an important detail. Speed was measurable, so it was in the fitness. Natural movement wasn't. The search optimises exactly what you wrote down.

**On screen:** the pen, in three versions: from scratch, pre-trained, both. Then two humanoid gaits side by side, with speeds and votes.

**Source:** Sec. 4.3, Fig. 7; Sec. 4.4, Figs. 8–9. The unit of the velocity follows the environment.

## 10. When is it worth it?

> What does it need? A fast simulator. A fitness you can compute. And a lot of compute. If your fitness is wrong, you'll get an excellent solution to the wrong problem, and faster than before.
>
> There's a gap to reality as well. In this paper, everything stays in simulation. A reward that produces the best score there may exploit something that no real motor can do. Follow-up work took that up, and let the model propose the randomisation as well.
>
> But the pattern is general, and you'll see it again. Don't use the language model as an oracle. Use it as a proposal generator, inside a loop with an honest measurement. The knowledge comes from the model. The truth comes from the experiment.

**On screen:** the loop reduced to two boxes: "propose" (language model) and "measure" (simulator). The arrow between them carries a table of numbers.

**Source:** the follow-up is DrEureka, by several of the same authors. The limitations section of the paper wasn't in our copy, so check App. H.

## Maths sheet

**M1. The bilevel problem.** Outer variable: a program R. Inner problem: PPO on R. The outer objective F(π_R) is a noisy sample, because each training run has its own seed.

**M2. Selection noise.** Picking the best of 16 noisy scores overestimates the winner, as with the maximum in the DDPG and CQL scripts. So retrain the final reward with fresh seeds. The paper uses 5 PPO runs.

**M3. Human-normalised score.** (Method − Sparse)/|Human − Sparse|.

**M4. Exponential shaping.** R = exp(−kd) has slope −k·exp(−kd). For a given distance d₀, the slope is largest at k = 1/d₀. So choose k near 1/(typical initial error).

**M5. Potential-based shaping.** Adding γΦ(s′) − Φ(s) never changes the optimal policy (Ng et al., 1999). Generated rewards have no such guarantee.

**M6. Policy.** Gaussian, PPO. log π available. The reward program needs no gradient.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Model | gpt-4-0314 (GPT-3.5 is weaker, but often still at human level on the classic tasks) | Sec. 4, App. F |
| Samples K, rounds N | 16, 5 | Sec. 3.2 |
| Independent searches | 5 per task | App. D |
| Seeds | 1 PPO run per candidate, 5 for the final reward | App. D, Sec. 4.2 |
| Evaluation | 10 checkpoints per run | Sec. 4.2 |
| Prompt content | role, observation code, output format: total reward plus a dict of components, one named temperature per transformed component | App. A |
| Reflection tips | success near 0: rewrite; flat component: rescale, rewrite or drop; dominant component: rescale | App. A |
| Compute | 8 × A100, under one day per task; up to 8 GB per PPO run | App. D.4 |

```python
best, prompt = None, make_prompt(task, env_obs_code)
for it in range(5):
    codes = llm.sample(prompt, n=16)
    runs  = parallel(train_ppo, [c for c in codes if compiles_and_steps(c)])
    top   = max(runs, key=lambda r: r.fitness)
    if best is None or top.fitness > best.fitness: best = top
    prompt = make_prompt(task, env_obs_code) + top.code + reflect(top)

def reflect(run, n=10):
    return "\n".join(f"{k}: {sample_every(v, n)}, max {max(v):.2f}, mean {mean(v):.2f}, min {min(v):.2f}"
                     for k, v in {**run.components, "fitness": run.fitness_curve}.items())
```

Run generated code in a sandbox: a separate process, no network, and a time limit.

**Tests for the future code**
1. A reward with a syntax error or a wrong tensor shape is rejected without stopping the loop.
2. The sum of the logged components equals the total reward.
3. Adding a constant to R leaves the normalised advantages unchanged, up to critic error, when episodes have a fixed length.
4. Replace the language model by a fixed list of 16 known rewards: the loop must pick the best one.
5. Rerun the winner with 5 new seeds: expect a lower mean than its selection score (M2).

**Start small.** CartPole, with a fitness of "seconds upright", four samples and two rounds. The loop matters here, not the task.

## Check yourself
1. Your fitness for a walking robot is distance travelled. Name two unwanted solutions, and say whether you'd fix the fitness or the reward.
2. The typical initial error is 3 rad. Which temperature k would you start with, according to M4?
3. Why is one PPO seed per candidate acceptable during the search, but not for the final result?
