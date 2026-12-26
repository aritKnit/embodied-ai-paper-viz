# CQL: distrust what you have never seen

**Paper:** Kumar, Zhou, Tucker, Levine, NeurIPS 2020, [arXiv:2006.04779](https://arxiv.org/abs/2006.04779)
**The question:** you have a log file and no robot. How do you improve on the behaviour in the log without inventing a fantasy?
**By the end you can:** explain why Q-learning diverges on fixed data, derive the conservative penalty and its gradient, and add it to a SAC implementation.
**Assumed:** Q-functions and actor-critic, softmax gradients. **Built here:** offline RL, out-of-distribution actions, conservative values. Watch [SAC](../rl-algorithms/sac.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. A log file and no robot

> You have ten thousand hours of driving logs. Or a year of data from a factory arm. The operators were decent, not perfect. You'd like a controller that's better than them. And you're not allowed to try anything. No new data. Only the file.
>
> We already have a tool that learns from old data. Soft actor-critic takes random draws from a replay buffer. So load the file into the buffer, switch off data collection, and train.
>
> The authors report what happens, on a simulated hopper with mediocre data. That kind of critic predicts returns that are wrong by many orders of magnitude. With an ensemble of two critics, the error is twenty-six trillion. With twenty critics, it's still in the hundreds of thousands. The true scores are in the low thousands.
>
> Nothing was wrong with the code. What went wrong?

**On screen:** the SAC loop, with the arrow from robot to buffer cut by scissors. The predicted value climbs off a log-scale axis to 2.6 × 10¹³ while the true return stays flat.

**Source:** Table 4, hopper-medium, "Ens(2)" and "Ens(20)". The framing examples are ours.

## 2. The question nobody can answer

> Look at the label we use to train the critic. Reward, plus the discounted value of the next state, and in there, the value of the action that our new policy would take.
>
> The log contains the operators' actions. The new policy proposes something else. Has anybody ever done that, in that state? If not, the critic is asked about a point where it has no data. It extrapolates. Sometimes too low, sometimes too high.
>
> Too low is harmless: the policy ignores it. Too high is a magnet. The policy moves there, because it looks good. Then the inflated value is copied into the label of the previous state, and from there to the one before.
>
> Online, this heals itself. The robot tries the action, it's disappointed, and the value comes down. Offline, nobody ever tries it. The mistake has no way to be corrected.

**On screen:** Q over actions for one state. Data points cluster on the left; the fit is good there and rises wildly on the right. The policy's dot slides right. A chain of states behind it inflates one by one. The "try it" arrow is missing.

**Source:** Sec. 2, on out-of-distribution actions in offline RL.

## 3. How a small error becomes a huge one

> Put a number on it. Ten actions, all worth exactly zero. The critic's estimates carry a little noise, with a standard deviation of one. Take the maximum of ten noisy zeros. On average, it's one point five four.
>
> So each step back in time adds one and a half units of pure imagination. With a discount of zero point nine nine, the imagination adds up over about a hundred steps. The total is about a hundred and fifty. From a world in which nothing is worth anything.
>
> And that's with fixed noise. In a real network, the policy actively searches for the largest error, so it's worse.
>
> Two repairs suggest themselves. First: forbid the policy to leave the data. Stay close to what the operators did. Earlier methods do that. But you must first model the operators' behaviour, and if you hold on too tightly, you just copy them.

**On screen:** ten noisy zeros, the largest in red, average 1.54. A corridor of states where the red bar grows as it's passed backward, to 152.

```math
\mathbb E\Big[\max_{i\le10}\varepsilon_i\Big]\approx1.54,\qquad \sum_{k\ge1}\gamma^k\cdot1.54=\frac{0.99}{0.01}\cdot1.54\approx152
```

**Source:** our calculation. The comparison with policy-constraint methods follows Secs. 1 and 5.

## 4. Repair the critic instead

> The second repair is this paper's. Let the policy search wherever it likes. But make sure that the critic has nothing attractive to offer there.
>
> Add a term to the critic's loss. Push down the values of the actions that the policy likes. That's it. If a high value isn't supported by data, nothing holds it up, and it sinks.
>
> But that would push down good actions too, so the whole surface becomes too gloomy. So add the opposite. Pull up the values of the actions that are really in the log.
>
> Think of a rubber sheet. The data nails it at some points. Everywhere else, a weight pulls it down. The peaks of the sheet now lie at the nails. Maximise over that as much as you like: the maximum is somewhere we've been.

**On screen:** the wild Q curve becomes a sheet. Blue nails at data points; red weights hang from the unsupported bump until it sags. The policy's dot rolls back to the nails.

```math
\min_Q\ \alpha\Big(\mathbb E_{s\sim\mathcal D,\,a\sim\mu}[Q(s,a)]-\mathbb E_{(s,a)\sim\mathcal D}[Q(s,a)]\Big)+\tfrac12\,\mathbb E_{\mathcal D}\big[(Q-\hat{\mathcal B}^\pi\hat Q)^2\big]
```

**Source:** Eqs. 1–2. The rubber sheet is our image.

## 5. Which actions to push down?

> Which actions should we push? The ones with the highest values, since those attract the policy. So let mu be the distribution that looks for high values, with an entropy term, so that it isn't too sharp.
>
> We've solved this before, in soft actor-critic. The best such distribution is e to the Q, normalised. Put it back in, and the expectation and the entropy collapse into the logarithm of the sum of e to the Q. A soft maximum.
>
> So the penalty is: the soft maximum over all actions, minus the value of the action in the data. Now look at that as a machine learning person. Negative Q of the true label, plus log-sum-exp. It's cross-entropy. The very loss of a classifier, with Q as the logits, and the logged action as the class.
>
> So it's behaviour cloning, hidden in the critic. The normal Bellman term says how good each action is. The new term says: and remember which ones we have evidence for.

**On screen:** the penalty written out. The two terms rearrange and the words "logits" and "label" appear beneath: cross-entropy. An arrow from "classifier" to "critic".

```math
\mathcal L_{CQL(\mathcal H)}=\alpha\,\mathbb E_{s\sim\mathcal D}\Big[\log\sum_a e^{Q(s,a)}-\mathbb E_{a\sim\hat\pi_\beta}[Q(s,a)]\Big]+\tfrac12\,\mathbb E_{\mathcal D}\big[(Q-\hat{\mathcal B}^{\pi}\hat Q)^2\big]
```

**Source:** Eqs. 3–4, App. A. The cross-entropy reading is a direct rewriting; the wording is ours.

## 6. The gradient, by hand

> Take one state and three actions. The critic currently says: one, one point two, and three. The log contains only the first two, equally often, with true values of one and one point two. The third was never tried. Its three is a hallucination.
>
> The gradient of the penalty is a softmax minus the data frequencies. The softmax is ten, thirteen and seventy-seven percent. Subtract a half, a half, and nothing. So we get minus zero point four, minus zero point three seven, and plus zero point seven seven. Gradient descent lifts the first two a little, and pushes the third down hard.
>
> Iterate. After a hundred steps the hallucination is at zero. After a thousand, minus two point seven. And the first two have settled at one point zero six and one point one six. Close to the truth, with the right order.
>
> And the third keeps falling, for ever, because no data holds it. In a table that's fine. In a neural network it means that alpha needs care.

**On screen:** three bars, 1.0, 1.2, 3.0. The gradient arrows −0.40, −0.37, +0.77. Then an animation of the bars through steps 10, 100, 1000. The policy's choice jumps from the third to the second.

```math
\frac{\partial}{\partial Q(s,a)}\Big[\log\sum_{a'}e^{Q(s,a')}-\mathbb E_{\hat\pi_\beta}Q\Big]=\underbrace{\frac{e^{Q(s,a)}}{\sum_{a'}e^{Q(s,a')}}}_{\text{softmax}}-\ \hat\pi_\beta(a|s)
```

**Source:** our example, run with α = 1 and learning rate 0.1. The gradient is standard.

## 7. What is guaranteed

> The paper proves what this buys. In a simplified setting, and with alpha large enough, the value of the policy under this critic is a lower bound on its true value. If the critic says a hundred, then you get at least a hundred. For a machine you aren't allowed to test, that's precisely the kind of statement you want.
>
> Notice that it's a bound on the value of the policy, not on every single action. In our example, the logged actions came out slightly too high. That's allowed. It's the trade for not being too gloomy.
>
> And measure it. On the hopper with mediocre data, the plain critic was off by trillions. This one predicts seven point five below the truth. Without the pull-up term, a hundred and fifty-seven below.
>
> The proof doesn't cover deep networks trained by gradient descent. The authors say so. There, it's evidence, not a guarantee.

**On screen:** a number line of predicted minus true value: CQL at −7.5, the simple variant at −157, the ensemble far off to the right on a broken axis.

**Source:** Theorems 3.1–3.3, Table 4 (hopper-medium), Sec. 7.

## 8. In code

> With joint torques you can't sum over all actions. So estimate the sum. Draw ten actions uniformly, and ten from the current policy. Weight each with one over its probability, and average. Twenty extra evaluations per state.
>
> The policy itself doesn't change. It's the squashed Gaussian from soft actor-critic, with the same reparameterised gradient. All of the conservatism is in the critic. The authors count about twenty added lines.
>
> That leaves alpha. Too small, and the fantasies return. Too large, and the critic is only a classifier, and you're back to copying. In the robot experiments they adjust it automatically. Choose a threshold for the penalty: ten for the walking tasks, five for the manipulation tasks. If the penalty exceeds it, alpha rises.
>
> And here is the uncomfortable part. How do you choose these numbers, without trying the policy on the robot? You're offline. That's an open question in this whole field.

**On screen:** the SAC update code in grey, with the CQL lines appearing in colour. Then the dial for α between "fantasy" and "copy".

**Source:** Sec. 4, App. F: N = 10 of each, thresholds 10 and 5, policy learning rate 3e-5.

## 9. The evidence

> The most revealing test is a maze. An ant with four legs, and logs that never contain a complete good route. To solve it, you have to join pieces from different journeys. Copying can't do that. In the medium maze, cloning scores zero. So do the earlier offline methods. CQL reaches sixty-one. In the large maze it's fifteen point eight. Not solved, but not zero.
>
> When the data comes from a mixture of experts and beginners, the gap is large as well. When it's nearly all expert, plain cloning is just as good: a hundred and twelve against a hundred and eleven on the hopper. Remember that. With excellent data, you may not need any of this.
>
> And on the human demonstrations with a dexterous hand, the scores are low for every method. Few demonstrations, many joints, and conservatism has little to work with.

**On screen:** the maze with coloured fragments of journeys, joined into one route. Bars: 0, 0, 61.2 and 15.8. Then hopper-medium-expert: 111.9 against 111.0.

**Source:** Tables 1–2 (four seeds). Some baseline rows in our copy of Table 1 repeat between tasks, so we only quote the ones above.

## 10. Pessimism as a principle

> So: online, be optimistic, because the world will correct you. Offline, be pessimistic, because nobody will.
>
> CQL still asks about unseen actions. It asks, and then punishes the answer. That costs extra evaluations, and a delicate dial. It also makes fine-tuning on the robot awkward later, since the pessimism has to be unlearned first.
>
> Is there a way never to ask? To find the best action within the data, without evaluating a single one outside it? That sounds impossible, because the best action is a maximum over actions. It turns out that it only needs an unusual kind of average. That's IQL.

**On screen:** two mottos on a balance: "optimism + feedback", "pessimism + no feedback". Then the unseen region is not pushed down but simply never lit.

**Source:** the fine-tuning difficulty is reported in the IQL paper's comparison, Table 2. The mottos are ours.

## Maths sheet

**M1. Inner maximisation.** max_μ E_μ[Q] + H(μ) = log Σ_a exp Q(s, a), attained by μ ∝ exp Q (App. A).

**M2. Tabular fixed point.** For a logged action: Q = y + (α/π̂_β)(π̂_β − softmax(Q)). For an unlogged action the gradient is always positive, so Q → −∞ slowly.

**M3. Lower bound.** With μ = π and α above a threshold that depends on the counts |D(s, a)|: E_π[Q̂(s, ·)] ≤ V^π(s) (Thm. 3.2). It's not a pointwise bound for every action.

**M4. Continuous log-sum-exp by importance sampling.**

```math
\log\int e^{Q(s,a)}da\approx\log\Big(\frac1{2N}\sum_{a_i\sim U}\frac{e^{Q(s,a_i)}}{U(a_i)}+\frac1{2N}\sum_{a_i\sim\pi}\frac{e^{Q(s,a_i)}}{\pi(a_i|s)}\Big)
```

For actions in [−1, 1]^d: log U = −d log 2.

**M5. Lagrange version.** max over α ≥ 0 of α·(penalty − τ): α rises while the penalty exceeds the threshold τ.

**M6. The policy.** Same squashed Gaussian as SAC. log π is available, and needed for M4.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Base | SAC (continuous), QR-DQN (discrete) | App. F |
| Q learning rate | 3e-4 | App. F |
| Policy learning rate | 3e-5 | App. F |
| Sampled actions | 10 uniform + 10 from π per state | App. F |
| Threshold τ | 10 (MuJoCo), 5 (Kitchen, Adroit) | App. F |
| Fixed α | 5.0 (D4RL ablation); Atari 4.0 with 1% of data, 1.0 with 10% | App. F |
| Backup | actor-critic; max over 10 policy samples helps on AntMaze and Kitchen | App. F |
| Steps | 1M gradient steps, 4 seeds | App. F |
| Network size | **not stated** in the parts we read. Check the released code | n/a |

```python
def cql_penalty(Q, s, a_data, N=10):
    B, d  = a_data.shape
    a_u   = rand(B, N, d) * 2 - 1;        lp_u = full((B, N), -d * log(2))
    a_p, lp_p = pi.sample(s, N)           # no gradient into pi here
    q = cat([Q(s, a_u) - lp_u, Q(s, a_p) - lp_p], dim=1)      # [B, 2N]
    lse = logsumexp(q, dim=1) - log(2 * N)
    return (lse - Q(s, a_data)).mean()

pen    = cql_penalty(Q1, S, A) + cql_penalty(Q2, S, A)
q_loss = 0.5 * bellman_mse + alpha * (pen - 2 * tau)
alpha_loss = -(log_alpha.exp() * (pen.detach() - 2 * tau))
```

**Tests for the future code**
1. Q = (1, 1.2, 3), data 50/50 on the first two: penalty gradient (−0.396, −0.373, 0.769).
2. The same problem, α = 1, lr 0.1, 1000 steps: Q ≈ (1.061, 1.161, −2.709).
3. M4 with Q ≡ 0 returns the log-volume, d·log 2, exactly for any sample.
4. Set α = 0 on a fixed buffer: mean Q should run away. If it doesn't, your buffer has good coverage, so pick a harder one.
5. After training, mean Q(s, π(s)) should be below the true discounted return.

**Start small.** A 2-D point maze with logs from random walks and one demonstrator. Plot the value map of plain SAC and CQL side by side.

## Check yourself
1. The log contains every action equally often in each state. What does the penalty do then?
2. Why does the pull-up term use the dataset's actions, and not the policy's?
3. You have expert demonstrations only. When could CQL still beat cloning?
