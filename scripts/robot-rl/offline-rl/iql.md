# IQL: the best action, without asking about any other

**Paper:** Kostrikov, Nair, Levine, ICLR 2022, [arXiv:2110.06169](https://arxiv.org/abs/2110.06169)
**The question:** can we do Q-learning on a fixed dataset without ever evaluating an action that isn't in it?
**By the end you can:** compute an expectile by hand, say why it approximates a maximum, and implement the three losses.
**Assumed:** Q-learning, least squares, quantiles. **Built here:** expectile regression, implicit Q-learning, advantage-weighted cloning. Watch [CQL](cql.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Two half-journeys

> Two people drive through a town. The first goes from A to B, quickly, and then gets lost. The second gets lost on the way to B, and then goes quickly from B to C.
>
> You want to go from A to C. Nobody in the log ever did it well. But the answer is in there: the first half of one trip, and the second half of the other. This is called stitching, and it's the reason to use reinforcement learning on logs. A copy of either driver is mediocre.
>
> To stitch, you must know that B is a good place to be. That's a value function, and it has to carry information across trips.
>
> But we've seen the danger. Standard Q-learning asks for the best action at B, over all actions, including ones that nobody ever took. And the critic answers with fantasies.

**On screen:** a town map with two routes in two colours, each half straight and half tangled. The straight halves light up and join at B.

**Source:** the idea of stitching is from Secs. 1 and 5.2. The example is ours.

## 2. The safe way, and its limit

> There's a completely safe version. In the label, use the action that the driver really took next. State, action, reward, next state, next action. All five are in the log. The critic is never asked about anything unknown.
>
> What does it learn? The value of driving the way these drivers drove. On average. At B, half of them got lost, so B looks mediocre. The good second half is diluted by the bad one.
>
> You can then improve on that, once, by picking the better actions. Some methods do exactly this, and on easy datasets it works well. But one step of improvement doesn't carry far. In the authors' maze, those values fade quickly with distance from the goal.
>
> So here's the wish. Not the average over what the drivers did next. The best of what they did. But only from what they did.

**On screen:** at B, four outgoing actions from the log with Q values. A line at their average, labelled "SARSA". A second line at the highest, labelled "what we want". Outside the four, fog.

```math
\underbrace{r+\gamma\,Q(s',a'_{\text{log}})}_{\text{safe, average}}\qquad\text{versus}\qquad \underbrace{r+\gamma\max_{a':\,\pi_\beta(a'|s')>0}Q(s',a')}_{\text{what we want}}
```

**Source:** Eqs. 2–4, Sec. 5.1, Fig. 2.

## 3. An average that leans

> Now a tool from statistics. The mean of some numbers is the point that minimises the squared distance to all of them. Errors above and below count the same.
>
> Change one thing. Let errors on one side count more. If a number lies above my estimate, multiply its squared error by zero point nine. If it's below, by zero point one. Now it's expensive to be too low, and the estimate moves up.
>
> The result is called an expectile. Take three numbers: zero, zero, and one. The mean is a third. At zero point seven, it's zero point five four. At zero point nine, zero point eight two. At zero point nine nine, zero point nine eight.
>
> As the dial goes to one, the estimate goes to the largest number. It never passes it. A maximum, obtained by regression. And nobody was asked about any number that wasn't on the list.

**On screen:** three dots on a line and a movable estimate on springs. The upper spring stiffens as τ rises. The estimate climbs 0.33 → 0.54 → 0.82 → 0.98.

```math
L_2^\tau(u)=|\tau-\mathbb 1(u<0)|\,u^2,\qquad m_\tau=\arg\min_m\sum_i L_2^\tau(x_i-m)
```

**Source:** Sec. 4.1, Lemma 1. The numbers are ours.

## 4. Two networks, for a subtle reason

> So let's use it. Train a value function V, for states only. Its target is Q of the logged action. Its loss is the leaning one. V then learns roughly: the value of the better actions that people took here.
>
> Then train Q with ordinary squared error, towards the reward plus the discounted V of the next state. Look at what's needed: state, action, reward, next state. All from the log. No action is ever invented.
>
> Why two networks? Why not lean directly in Q's loss? Because there's a second kind of randomness: the world. Suppose an action leads to a jackpot one time in a hundred. If Q leans towards the high outcomes, it'll believe that the jackpot is normal. It confuses a lucky outcome with a good decision.
>
> So lean where you have a choice, over actions. And average where you don't, over the outcomes of the world. V leans, and Q averages. That separation is the core of the design.

**On screen:** a tree: state → actions (we choose) → next states (the world chooses). V's leaning loss acts on the first branching, Q's plain loss on the second. A lottery ticket shows what happens if they're swapped.

```math
L_V=\mathbb E_{(s,a)\sim\mathcal D}\big[L_2^\tau(Q_{\hat\theta}(s,a)-V_\psi(s))\big],\qquad L_Q=\mathbb E_{(s,a,s')\sim\mathcal D}\big[(r+\gamma V_\psi(s')-Q_\theta(s,a))^2\big]
```

**Source:** Eqs. 5–6, Sec. 4.2. The jackpot is our example of the paper's point about stochastic transitions.

## 5. The dial

> What does the dial do, over many steps? At one half, V is the average, and we're back to the safe method: evaluate the drivers, as they are. As tau approaches one, we get Q-learning, restricted to actions that somebody took. The paper proves both ends, assuming unlimited data and capacity.
>
> So one number slides from imitation to full optimisation.
>
> Why not turn it all the way? Because the estimates are noisy. Close to one, the maximum listens to the single largest error, and we have our old problem again. Also, the regression becomes hard: it learns from very few points.
>
> For the walking robots they use zero point seven. For the mazes, where stitching is everything, zero point nine. In their ablation, that larger value is crucial in the mazes.

**On screen:** the slider τ between "copy the drivers" (0.5) and "Q-learning in the data" (1.0). Beneath, a maze value map that spreads further from the goal as τ rises. Marks at 0.7 and 0.9.

**Source:** Sec. 4.4 (Lemma 2, Theorem 3), Fig. 3, App. B for the values.

## 6. Now we need a policy

> We have values, but nobody to act. And we can't use the usual trick, pushing the policy along the critic's slope. That would leave the data again.
>
> So go back to imitation, with judgement. Clone the logged actions, but give each one a weight: e to the beta times its advantage. The advantage is Q of that action, minus V of the state. Was it better than what's usual here?
>
> With beta equal to three: an action that's zero point two better gets a weight of one point eight. One that's zero point three worse gets zero point four. Good decisions are copied loudly, and bad ones quietly.
>
> This is the third time we meet the same formula. The gradient of log pi, times a weight. In cloning the weight was one. In PPO it was the advantage, and could be negative. Here it's an exponential of the advantage, so it's always positive. We never learn "don't do this". We only learn "do this more".

**On screen:** logged actions as dots with sizes given by the weight. The Gaussian policy slides toward the large dots. Then the table from the foundations video gets a third row.

```math
L_\pi(\phi)=-\,\mathbb E_{(s,a)\sim\mathcal D}\Big[\min\!\big(e^{\beta(Q_{\hat\theta}(s,a)-V_\psi(s))},100\big)\,\log\pi_\phi(a|s)\Big]
```

**Source:** Eq. 7; the clip at 100 is from App. B/C. The weights are our arithmetic: e^0.6 = 1.82, e^−0.9 = 0.41.

## 7. The whole algorithm

> Here's all of it. Three networks, plus a slow copy of Q. Each with two layers of two hundred and fifty-six units.
>
> Draw a batch. Update V with the leaning loss. Update Q with the plain one. Move the slow copy. Update the policy by weighted cloning.
>
> And notice something odd. The policy appears in none of the value losses. You could train the values first, and the policy a week later. In most actor-critic methods, actor and critic chase each other. Here there's no loop between them, so there's one less way to become unstable.
>
> It's also cheap. No sampled actions, and no log-sum-exp. A million updates take less than twenty minutes on a graphics card from 2016. That's about four times faster than CQL in the authors' own implementation.

**On screen:** the dependency graph: V ← Q ← V, and π hanging off to the side with a one-way arrow. The code fits on one screen.

**Source:** Algorithm 1, Sec. 4.3, App. B/C, runtimes in Table 1 (GTX 1080).

## 8. The evidence

> On the walking tasks, it's a tie. Six hundred and ninety-two points in total for IQL, six hundred and ninety-eight for CQL. Even cloning the best ten percent of trips gets six hundred and sixty-six. Those datasets contain good complete runs, so nobody needs to stitch.
>
> The mazes separate them. Decision Transformer, which we'll see next, gets a hundred and twelve in total. One-step improvement, a hundred and twenty-five. CQL three hundred and four. IQL three hundred and seventy-eight. In the largest maze, cloning scores zero, and IQL about forty.
>
> So the more the answer is scattered over the log, the more you gain by letting values flow.

**On screen:** two groups of bars. Locomotion: 466.7, 666.2, 698.5, 692.4. AntMaze: 100.2, 112.2, 125.3, 303.6, 378.0. The first group is flat, the second a staircase.

**Source:** Table 1 (totals over 9 and 6 datasets).

## 9. Then continue on the robot

> Here's what makes this method popular in robotics. After the logs, you often do get a little time on the real system. So start from the offline result, and continue online, with one update per step.
>
> CQL has a problem here. Its critic has been taught to be gloomy about everything new, and exploration is new. On three of the six mazes, its score fell to zero. IQL went up on all six, from three hundred and seventy to four hundred and seventy-four in total.
>
> Because it never needed pessimism. It only ever learned about actions that happened. When new actions happen, it learns about those too, with the same three losses. Nothing has to be switched off.

**On screen:** paired bars before and after 1M online steps for six mazes. CQL: two rise, one inches up, three at zero. IQL: six rising pairs.

**Source:** Sec. 5.3, Table 2. The explanation about gloom is the authors' line of reasoning in our words.

## 10. What it can't do

> The price of never asking is that you never find out. The policy is a weighted copy. It can't discover an action between or beyond those in the log, even if the critic could have guessed correctly.
>
> And the policy here is one Gaussian. If the log contains two good ways around an obstacle, the weighted copy lands in the middle, and we're back at the very first scene of the Diffusion Policy film. People have since combined the two: values from this paper, and a diffusion model as the policy.
>
> One idea to take with you. When you need a maximum but can't trust your model outside the data, use an average that leans.

**On screen:** the weighted dots in two clusters around the obstacle, and the Gaussian between them: the crash from the Diffusion Policy film. Close on the leaning springs.

**Source:** our synthesis. See the [Diffusion Policy script](../../embodied-ai/imitation-learning/diffusion-policy.md).

## Maths sheet

**M1. Expectile condition.** m_τ solves τ Σ_{x>m}(x − m) = (1 − τ) Σ_{x<m}(m − x). For {0, 0, 1}: m = τ/(2 − τ).

**M2. Limits.** m_{0.5} is the mean. m_τ increases with τ, and tends to the largest value in the support as τ → 1 (Lemma 1).

**M3. Fixed point.** V_τ(s) = expectile over a ~ π_β of Q_τ(s, a), Q_τ = r + γE_{s′}[V_τ(s′)]. V_τ is monotone in τ (Lemma 2), and tends to the in-support optimum (Theorem 3).

**M4. Where the policy loss comes from.** Maximise E_π[A] subject to KL(π‖π_β) ≤ ε. The solution is π ∝ π_β·exp(βA), and projecting it on a network gives weighted cloning. The normaliser Z(s) is dropped.

**M5. The policy.** Gaussian with state-independent standard deviation. log π of **logged** actions is needed. With a tanh-squashed policy you'd need atanh(a), so clip a to ±(1 − 1e-6), or use an unsquashed Gaussian with a tanh on the mean.

**M6. Gradient weights.** |τ − 1(u < 0)| is a constant for each sample, so ∇L_V = −2·w·u·∇V.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Networks | MLP 256–256, ReLU | App. B/C |
| Adam lr | 3e-4; cosine decay for the actor | App. B/C |
| Target update | 0.005 | App. B/C |
| Double Q | min of two for V and policy targets | App. B/C |
| Weight clip | exp(βA) ≤ 100 | App. B/C |
| Locomotion | τ = 0.7, β = 3 | App. B |
| AntMaze | τ = 0.9, β = 10; rewards minus 1 | App. B |
| Kitchen, Adroit | τ = 0.7, β = 0.5, policy dropout 0.1 | App. B |
| Reward scaling (locomotion) | divide by (best − worst trajectory return) | App. B |
| Batch size, γ | **not in our extraction**. The usual values are 256 and 0.99 | our note |

```python
S, A, R, S2, D = data.sample(256)
with no_grad(): q = minimum(Q1t(S, A), Q2t(S, A))
u = q - V(S)
v_opt.step((where(u > 0, tau, 1 - tau) * u**2).mean())
with no_grad(): y = R + gamma * (1 - D) * V(S2)
q_opt.step(mse(Q1(S, A), y) + mse(Q2(S, A), y))
soft_update(Q1t, Q1, 0.005); soft_update(Q2t, Q2, 0.005)
with no_grad(): w = exp(beta * (q - V(S))).clamp(max=100)
pi_opt.step(-(w * pi(S).log_prob(A).sum(-1)).mean())
```

**Tests for the future code**
1. Expectiles of [0, 0, 1]: 0.3333, 0.5385, 0.8182, 0.9802 for τ = 0.5, 0.7, 0.9, 0.99.
2. τ = 0.5 must reproduce plain SARSA-style evaluation.
3. Jackpot test: one state, one action, reward 100 with p = 0.01, else 0. Q must converge to 1 for every τ.
4. V(s) never exceeds the largest logged Q(s, a) in a tabular run.
5. Freeze Q and V, retrain π from scratch: the result shouldn't depend on whether π was trained together with them.

**Start small.** The authors' own toy: a U-shaped maze, reward 10 at the goal, 25% random moves, 1 good and 99 random trajectories, γ = 0.9, τ = 0.95 (Sec. 5.1). Draw the value map for τ = 0.5, 0.7, 0.95.

## Check yourself
1. Show that a τ-expectile of {0, 1}, equally likely, is τ itself.
2. In the jackpot example, what would happen if you applied the leaning loss to Q directly?
3. All weights hit the clip at 100. What has the policy loss become, and what would you change?
