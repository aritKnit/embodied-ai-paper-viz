# Decision Transformer: ask for the return you want

**Paper:** Chen, Lu, et al., NeurIPS 2021, [arXiv:2106.01345](https://arxiv.org/abs/2106.01345)
**The question:** what if there's no value function at all, only a sequence model that has read many trajectories?
**By the end you can:** build the token sequence and the evaluation loop, and say exactly when conditioning on return fails.
**Assumed:** transformers, language-model training. **Built here:** return-to-go, return-conditioned policies, stitching and its limits. [IQL](iql.md) gives the contrast.

Lines starting with `>` are narration, spoken word for word.

## 1. Two worlds of machine learning

> In one world, you collect a large dataset, choose a big model, minimise a cross-entropy, and it gets better with scale. That's language modelling.
>
> In the other, you have two networks chasing each other, targets that move, slow copies to calm them down, and pessimism to stop them from hallucinating. That's offline reinforcement learning, as we've seen it so far.
>
> And the data is the same kind of thing. A trajectory is a sequence. State, action, reward, state, action, reward. If a transformer can continue a sentence, why can't it continue a trajectory?
>
> This paper tries exactly that. No Bellman equation. No critic. No discount factor. One supervised loss.

**On screen:** left, a sentence being completed token by token. Right, the tangle of actor, critic and targets. The tangle fades and a trajectory appears as a line of tokens under the sentence.

**Source:** Sec. 1.

## 2. The obvious problem

> Train a sequence model on logged trajectories, and it learns to produce logged trajectories. If the drivers were mediocre, it will be a very faithful mediocre driver. That's behaviour cloning with a longer memory.
>
> First repair: throw away the bad data. Keep only the best ten percent of trips, and clone those. It's crude, and it's a strong baseline. The authors test it honestly, and we'll see the result.
>
> But it wastes ninety percent of what you have. And bad trips contain information. They tell you what the world does. They tell you what a bad decision looks like.
>
> So don't delete the bad trips. Label them. Tell the model how well each one went, and at test time, ask for a good one.

**On screen:** a pile of trajectories coloured by return. First, a cut removes 90%. Rewind. Instead, each gets a price tag with its return.

**Source:** percentile BC is Sec. 5.1 and Table 3.

## 3. The token that changes everything

> Which label? Not the reward so far. That's the past, and the past can't guide a decision. Use the reward still to come. From this step to the end of the trip, how much will be collected? It's called the return-to-go.
>
> We can compute it, because the log is finished. We know how every trip ended. That's called hindsight.
>
> Now write each step as three tokens. Return-to-go, state, action. And train the model to predict the action, from everything before it. In effect: someone was in this state, and from here on they collected eighty. What did they do?
>
> At test time, turn the question round. I'm in this state, and I want to collect eighty. What should I do?

**On screen:** a trajectory with rewards 0, 0, 1, 0, 2. The returns-to-go fill in from the right: 3, 3, 3, 2, 2. Then the token strip R̂, s, a, R̂, s, a … with the causal mask as a sliding shadow.

```math
\hat R_t=\sum_{t'=t}^{T}r_{t'},\qquad \tau=(\hat R_1,s_1,a_1,\hat R_2,s_2,a_2,\dots,\hat R_T,s_T,a_T)
```

**Source:** Sec. 3, Eq. 2. The five-step example is ours.

## 4. The machine

> The architecture is a small GPT. Each of the three kinds of token gets its own linear layer, to bring it to the model's width. A state that's an image goes through a small convolutional network first.
>
> There's one detail. The position embedding is per time step, and not per token. The three tokens of one step share it. The model should know that they belong together.
>
> Causal attention, and then read the output at the position of the state token. It has seen the return we want, the state we're in, and the last K steps. It hasn't seen the action. Predict that. Cross-entropy for buttons, squared error for torques.
>
> So what's the policy? A conditional distribution, as always: the action, given the history and the desired return. For continuous actions, with squared error, it's just the mean. One number per joint, no spread. The gradient is that of plain cloning, weight one for every sample.

**On screen:** tokens → three embeddings plus the shared time embedding → transformer → action read off the state position. Then the foundations table gains a row: "weight 1, but conditioned on R̂".

```math
a_t\sim\pi_\theta\big(\cdot\mid \hat R_{t-K+1:t},\,s_{t-K+1:t},\,a_{t-K+1:t-1}\big),\qquad L=\mathbb E_{\mathcal D}\big[\|a_t-\hat a_t\|^2\big]\ \text{or cross-entropy}
```

**Source:** Sec. 3, Algorithm 1.

## 5. Running it

> Let's drive it. Choose a target. For the hopper, they ask for three thousand six hundred, which is about expert level.
>
> The model sees thirty-six hundred, and the first state, and gives an action. The simulator answers with a reward, say three. So now thirty-five hundred and ninety-seven is still to come. Append that, append the new state, and ask again.
>
> The target counts down as you collect. It's a promise to yourself, and at each step it says what remains to be delivered.
>
> The context matters more than you'd think. On Atari Pong, with the last fifty steps, it scores a hundred and six. With only the current step, two point five. The authors suggest that the history lets the model work out which kind of player it's imitating.

**On screen:** the loop: target 3600 → action → reward 3 → target 3597. Then two bars: 106.1 with context 50, 2.5 with context 1.

**Source:** Algorithm 1, Table 9 (targets), Table 5 (context, gamer-normalised). The reward of 3 is ours.

## 6. Why it can beat the data

> Can it do more than repeat a good trip? They show it on a small graph. Twenty nodes, and a thousand random walks. The goal is to reach one node by the shortest path. No walk was trying to do that.
>
> Reward is minus one per step, so return-to-go is minus the number of steps left. Train on those random walks. Then ask for a short path. The model produces paths shorter than anything in the data from that start. It's combining the start of one walk with the end of another.
>
> So there's some stitching. But look at where it comes from. The model has seen, at the middle node, both short and long continuations, each with its label. We ask for a short one, and it knows what that looks like from there.
>
> Nothing computes that the pieces fit together. In Q-learning, that's the job of the Bellman equation. Here it has to emerge from generalisation. Sometimes it does.

**On screen:** the graph with faded random walks. Two of them are highlighted, and their good halves join into the shortest path. The R̂ token counts −3, −2, −1.

**Source:** Fig. 1 and App. A.3 (20 nodes, 1,000 walks). About 15.8% of generated paths didn't appear in the data.

## 7. When luck looks like skill

> Now the deepest problem, and it isn't in the experiments. Consider one decision. The safe action always pays one. The gamble pays five, one time in ten, and otherwise nothing. On average, a half. The safe action is better.
>
> Ask the model for a return of five. Who in the data ever got five? Only the gamblers who were lucky. So the model gambles, every time. It gets a half on average, when it could have had one.
>
> The label told us how well things went. It didn't tell us whether that was the decision or the dice. The model answers: what did people do when it went well? And we wanted: what should I do, so that it goes well?
>
> IQL separated those two on purpose. Lean over actions, average over the world. Here they're mixed in a single number. In worlds that are nearly deterministic, like most of these benchmarks, you'll hardly notice. With slippery floors and other people around, you will.

**On screen:** the decision tree. Ten gamblers, one with a gold coin. The query "R̂ = 5" lights up only that one. Then 1,000 replays: mean 0.5 against 1.0.

```math
P(\text{gamble}\mid \hat R=5)=1\quad\text{although}\quad \mathbb E[R\mid\text{gamble}]=0.5<\mathbb E[R\mid\text{safe}]=1
```

**Source:** our example. This weakness was analysed in later work; the paper doesn't test it.

## 8. The evidence

> On the walking benchmarks, it averages seventy-four point seven, against sixty-three point nine for CQL as reported at the time. A strong result for a method without any reinforcement learning machinery.
>
> But remember the crude baseline: clone the best ten percent. On the comparison that includes one more robot, it averages fifty-six point seven. Decision Transformer averages fifty-six point one. The same. On these datasets, a large part of the success is explained by finding the good trips.
>
> On Atari it's different. There, data is scarce, and cloning ten percent of it is far worse: two point five against a hundred and six on Pong. When data is short, using all of it matters.
>
> And in the mazes, where stitching is essential, IQL's authors measured it at a hundred and twelve in total, against three hundred and seventy-eight. That fits what we saw. No explicit mechanism for joining pieces.

**On screen:** three panels: locomotion (74.7 against 63.9), percentile cloning (56.7 against 56.1), AntMaze totals (112.2 against 378.0). One caption per panel: "good trips exist", "find them", "join pieces".

**Source:** Tables 2, 3 and 4; AntMaze from IQL's Table 1. Note that IQL reruns CQL on the newer datasets and gets higher numbers.

## 9. Where it shines

> One setting suits it well. Suppose the reward only comes at the very end. Hopper, but you're told the total score after the last step. For CQL, almost every transition then says zero, and value has to travel back through hundreds of bootstrapped steps. Its score falls from a hundred and eleven to nine.
>
> Decision Transformer hardly notices: a hundred and seven. The return-to-go is the same number at every step until the end, and attention can look directly at whatever mattered.
>
> There's a test for that too. Pick up a key in the first room, or don't. Wander through a second room. In the third, there's a door, and the key decides everything. Trained on random walks, it solves this seventy-two percent of the time with a thousand trajectories. CQL, thirteen.

**On screen:** the reward trace collapses into one spike at the end. The CQL chain fades step by step; the attention arrow jumps straight from the door to the key.

**Source:** Table 7 (medium-expert hopper), Table 6 (Key-to-Door, 1K trajectories).

## 10. What it started

> So is it reinforcement learning? There's no trial, no error, and no improvement step. It's imitation with a volume knob, and the knob is only trustworthy in the range the data covers. Ask for ten times the best return ever seen, and you shouldn't expect it.
>
> But it changed how people think about robot data. A trajectory is a sequence of tokens. Then why only one task? Why only one robot? Why not add language, and images? R T one, Gato, Octo and the rest are built on that view. Most of them drop the return token, and condition on an instruction instead.
>
> The question to ask is always the same. What are you conditioning on, and is it a consequence of the decision, or of luck?

**On screen:** the R̂ token morphs into a text token: "put the apple in the bowl". The strip of tokens extends to other robots.

**Source:** our synthesis. See the RT-1 and Octo scripts.

## Maths sheet

**M1. Return-to-go.** R̂_t = r_t + R̂_{t+1}, with R̂_{T+1} = 0. Undiscounted.

**M2. What the model learns.** The Bayes posterior π(a | s, R̂) ∝ π_β(a | s)·P(R̂ | s, a). It's an improvement over π_β only if a high R̂ is evidence for a good action, and not only for luck.

**M3. The gamble.** Behaviour 50/50. P(5 | gamble) = 0.1, P(5 | safe) = 0. The posterior for gamble given 5 is 1. Given a target of 1, it's 0.

**M4. Is log π available?** Categorical actions: yes. Continuous with squared error: only as a Gaussian with fixed variance, so there's no real distribution.

**M5. Complexity.** 3K tokens per forward pass. K = 20 gives 60 tokens, and attention over 60² = 3,600 pairs per head.

## Build sheet

| Setting | Locomotion | Atari | From |
|---|---|---|---|
| Layers, heads, width | 3, 1, 128 | 6, 8, 128 | Tables 8, 9 |
| Context K | 20 | 30 (Pong 50) | Tables 8, 9 |
| Batch | 64 | 128 (Pong 512) | Tables 8, 9 |
| Learning rate | 1e-4, 1e5 warm-up steps | 6e-4 | Tables 8, 9 |
| Weight decay, dropout | 1e-4, 0.1 | 0.1, 0.1 | Tables 8, 9 |
| Gradient clip | 0.25 | 1.0 | Tables 8, 9 |
| Training | 1e5 steps | 5 epochs | Tables 8, 9 |
| Target return | cheetah 6000, hopper 3600, walker 5000 | Breakout 90, Qbert 2500, Pong 20, Seaquest 1450 | Tables 8, 9 |
| Return scaling | divide R̂ by a constant (1,000 is common) | n/a | **not in our extraction**, our note |

```python
def forward(R, s, a, t):                         # each [B, K, ·]
    e = time_emb(t)
    x = stack([emb_R(R) + e, emb_s(s) + e, emb_a(a) + e], dim=2).reshape(B, 3*K, d)
    h = gpt(layernorm(x), causal=True)
    return head(h[:, 1::3])                      # read at the state tokens: action not yet visible

# evaluation
R, s, a, t = [target], [env.reset()], [], [0]
while not done:
    a_t = forward(R[-K:], s[-K:], a[-K+1:] + [zeros], t[-K:])[-1]
    s2, r, done = env.step(a_t)
    a.append(a_t); s.append(s2); R.append(R[-1] - r); t.append(t[-1] + 1)
```

**Tests for the future code**
1. Rewards (0, 0, 1, 0, 2) give returns-to-go (3, 3, 3, 2, 2).
2. Causality: changing a_t must not change the prediction for a_t, and must change the one for a_{t+1}.
3. Padding: the same trajectory with left padding and an attention mask gives identical predictions.
4. The gamble: train on 10,000 samples and query R̂ = 5: the model gambles, mean return ≈ 0.5.
5. Sweep the target return: the achieved return should follow it up to about the best in the data, then flatten.

**Start small.** The graph example: 20 nodes, random walks of 10 steps, a 2-layer transformer. It trains in minutes, and shows both stitching and its failures.

## Check yourself
1. Write down the returns-to-go for a trajectory with reward −1 per step that reaches the goal in 4 steps. What do you ask for at test time if you don't know the distance?
2. In the gamble, which extra information in the token sequence would let a model tell luck from skill?
3. Why doesn't Decision Transformer need pessimism, although it trains offline?
