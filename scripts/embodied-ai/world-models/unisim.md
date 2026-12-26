# UniSim: a simulator made of video

**Paper:** Yang, Du, Ghasemipour, Tompson, Kaelbling, Schuurmans, Abbeel, ICLR 2024, [arXiv:2310.06114](https://arxiv.org/abs/2310.06114)
**The question:** can one video model answer "what happens if I do this?" for robots, people and cameras alike?
**By the end you can:** turn any dataset into (observation, action, next video) triples, use guidance to enforce an action, and train a policy against a video model.
**Assumed:** video diffusion, classifier-free guidance, REINFORCE. **Built here:** unified actions, autoregressive simulation, learned environments. Watch [World Models](world-models.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Who builds the kitchen?

> If you want to train a robot in simulation, somebody has to build the simulation. Every cupboard, every drawer, every tomato. With mass, friction, texture. An artist needs days for one kitchen. And in the end, the tomato still looks like plastic, and you can't cut it.
>
> At the same time, there are more videos on the internet than anyone could watch in ten thousand years. Tomatoes being cut, doors being opened, cloths being wrung out. The physics of the world is in there, filmed a million times over.
>
> A video model learns to continue such films. But a film isn't a simulator. In a film, what happens, happens. In a simulator, I can ask: and what if I'd pushed the cup to the left?
>
> The difference is one word: action. A simulator is a video model that listens.

**On screen:** left, an artist models a drawer. Right, a river of videos. Then a film with a lever attached: moving the lever changes the continuation.

**Source:** Sec. 1.

## 2. What's an action, anyway?

> Now here's the difficulty. A robot has motor commands. Seven numbers. A video of somebody cutting onions doesn't have any numbers at all. At best, there's a caption: "cutting onions". A tour through a flat has camera movements. A photo on the internet has a line of text.
>
> Is any of that an action? The authors say: all of it. An action is whatever explains why the next image looks different from the last.
>
> So translate everything into one language. Text goes through a language model. Motor commands are normalised, and divided into fine steps, four thousand and ninety-six per number. Camera movements become words like "turn left". A single photo is a film with only one image, and its caption is the action that led to it.
>
> With this definition, suddenly everything fits together. Robot data teaches precise movements. Videos of people teach which things there are, and how they behave. And pictures teach what the world looks like.

**On screen:** five sources, each with its "action": numbers, sentence, camera arrow, caption. All flow into the same slot.

```math
a\in\{\text{text},\ \text{motor}\in\{1..4096\}^d,\ \text{camera},\ \text{caption}\}\ \longrightarrow\ \text{embedding},\qquad o_t\sim p(o_t\mid h_{t-1},a_{t-1})
```

**Source:** Sec. 2.1, App. B, Table 5.

## 3. One step of the simulator

> The model itself is a video diffusion model. It gets the last four images and an action. It starts with noise, and out of it emerges the next piece of film. The principle is known from Diffusion Policy. Only that the output isn't a movement. It's the world after the movement.
>
> So it's the mirror image of a policy. The policy asks: given the world, what do I do? The simulator asks: given what I do, what happens to the world?
>
> The loss is the usual one. Take a real piece of film, add noise, and guess the noise. The policy maths isn't needed here at all, as there isn't any policy yet. It's going to come later, and will live in this simulator.
>
> The model has five point six billion parameters. First it draws small, with twenty-four by forty pixels, and then two further models enlarge that. Training: five hundred and twelve processors for twenty days.

**On screen:** four images + action → noise becomes film. Next to it, the mirror: the policy π(a|o) and the simulator p(o′|o, a), as two halves of a circle.

```math
\mathcal L=\big\|\epsilon-\epsilon_\theta\big(\sqrt{1-\beta^{(k)}}\,o_t+\sqrt{\beta^{(k)}}\,\epsilon,\;k\mid h_{t-1},a_{t-1}\big)\big\|^2
```

**Source:** Sec. 2.2, App. C, Table 6.

## 4. Making it listen

> There's a danger. The model sees four images of a hand moving to the left. And the action says: to the right. What does it do? In most films, hands carry on moving in the same direction. So it ignores the action, and lets the hand go left. It's a good film. And a useless simulator.
>
> The remedy is an old acquaintance: guidance. Ask the model twice. Once with the action, once without. The difference shows what the action changes. Amplify it.
>
> We've already used this in pi star zero point six, to make a movement better. Here, it makes the world more obedient. It's the same formula.
>
> It costs something, though. If you turn it up too far, the images become unnatural. Between a pretty world and one that obeys, there's a dial.

**On screen:** the hand, two predictions: "without action: goes on to the left", "with: a little to the right". The amplified difference: clearly to the right. The slider η.

```math
\hat\epsilon=(1+\eta)\,\epsilon_\theta(o^{(k)},k\mid h,a)-\eta\,\epsilon_\theta(o^{(k)},k\mid h)
```

**Source:** Sec. 2.2, Eq. 1.

## 5. Long stories

> One piece of film lasts a second or so. For a long task, you put them together. The last images of one are the beginning of the next. Open the drawer. Put the bowl in. Close the drawer.
>
> What does the model need to remember for that? They compare. If it only sees the last image, it gets clearly worse. With four recent ones, better. One image contains no speeds.
>
> But four images aren't much, either. If the camera turns away and comes back, the cup may be a different one. What isn't in the picture doesn't exist for the model. A classical simulator has a list of all objects. This one only has a short-term memory.
>
> That's perhaps the deepest difference between the two. One knows everything about a small world. The other knows a little about everything, and forgets it after a second.

**On screen:** a chain of three film pieces. Then the pan: cup, away, back, and now it's blue. Table: 1 image FVD 316, 4 images 211.

**Source:** Table 1 (Ego4D), Secs. 3.1, 6.

## 6. A policy that lives in a film

> And now we use it. Take a policy that sees an image and a sentence, and outputs small movements. Pretrained on demonstrations. In the test, it manages fifty-eight percent of the tasks. For pointing at things, only twelve.
>
> Now let it practise in the film. The policy outputs a movement. The video model shows what happens. The policy looks at that, and moves again. At the end, a reward: was the instruction fulfilled? And then the simplest of all learning rules, REINFORCE. Make what led to success more likely.
>
> For that, the policy needs a log probability. This one has it, because it outputs tokens. The video model doesn't need one. It's just the environment.
>
> After this: eighty-one percent. For pointing, seventy-one. And these policies were then tried on a real robot, without any further training. The film was good enough to learn something true from it.

**On screen:** the loop: policy → action → video model → image → policy. The bars 58 → 81, and 12 → 71. Then the change of scene to the real robot.

```math
\nabla_\theta J=\mathbb E_{\hat p,\pi_\theta}\Big[\sum_t\hat A_t\,\nabla_\theta\log\pi_\theta(a_t\mid o_t,\ell)\Big],\qquad o_{t+1}\sim\hat p(\cdot\mid o_t,a_t)
```

**Source:** Sec. 4.2, Table 3, App. D.2 (48 tasks, judged in simulation). The transfer to the robot is shown in figures, without success rates.

## 7. Planning by looking back

> You can also train a planner with it. The task: push blocks of different colours together. A language model proposes instructions, one after the other.
>
> Here, there's a trick that you know from hindsight experience replay. Let the simulator run for ten thousand long sequences, with all kinds of instructions. At the end, look at what's come out, and say: that was the goal. So each sequence becomes a perfect example for some goal.
>
> The planner that's trained on this is three to four times as good as the one that has only seen the demonstrations. No robot has moved for it. Ten thousand sequences would be weeks of laboratory work.
>
> There's a sober reading of these numbers, though. The measure is how much closer the blocks get to the goal, and it rose from zero point one one to zero point three four. That's a big improvement on something small.

**On screen:** many dreamed sequences with random endings. A label is stuck on each ending: "goal". Then the bars 0.11 and 0.34.

**Source:** Sec. 4.1, Table 2 (relative reduction of distance to goal).

## 8. When does it lie?

> Where are the limits? If you give the model an action that makes no sense, it invents something. "Wash your hands", on a table with a robot. Suddenly, a sink appears, or hands. It never says: that's not possible.
>
> For a policy that practises there, it's a risk. We've seen it with the first world model: whoever optimises looks for the errors. If the video model believes that objects are drawn to the gripper, then the policy will learn not to grasp.
>
> And there are no forces. The picture doesn't show how hard you're pressing. For everything in which feeling matters, a film is the wrong teacher.
>
> Then there's the speed. Two hundred and fifty-six steps of denoising for each piece. The paper is a proof that it works. It isn't a tool for everyday use yet.

**On screen:** the instruction "wash your hands" on a robot table: a sink grows out of the wood. Then a gripper that doesn't touch, and the object floats along.

**Source:** Sec. 6, Table 6. The floating object is our illustration.

## 9. Where it leads

> UniSim turned the question round. Not: how do I build a simulator? But: which videos do I need so that one emerges?
>
> Two things are missing. It needed captions and motor data. What about the vast majority of videos, where nothing is noted down? That's what Genie is for. It invents the actions itself.
>
> And second: if the video model already knows what happens next, why do you still need a separate policy? Can't you just let it film the solution, and copy that? That's the question of the last three papers in this cluster.

**On screen:** two arrows from UniSim: "without action labels" → Genie; "the film is the policy" → Video Policy, Cosmos Policy, DreamZero.

**Source:** our outlook; see [Genie](genie.md), [Video generators as policies](video-generators-robot-policies.md).

## Maths sheet

**M1. Simulator as a POMDP.** (O, A, p̂(o′|h, a), r, γ). Policy gradients need no derivative of p̂.

**M2. Guidance.** ε̂ corresponds to sampling from p(o|h, a)·[p(o|h, a)/p(o|h)]^η.

**M3. Model error.** For a policy π in p̂ instead of p, |J_p̂ − J_p| is at most of the order γ·R_max·E[TV(p̂, p)]/(1 − γ)². Long horizons are expensive.

**M4. Hindsight.** (o_0, g = o_T, a_{0:T}) for each sequence.

**M5. Policy.** Tokens, log π exact. The simulator has no tractable likelihood, and doesn't need one.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Model | video U-Net, 5.6B, base 16 × 24 × 40, two enlargers up to 192 × 320 | Sec. 2.2, Table 6 |
| History | 4 images, joined along the channels | App. C |
| Actions | T5 embedding + 4,096 bins per motor dimension | App. B |
| Training | Adam 1e-4, batch 256, 1M steps, dropout 0.1, average 0.9999 | Table 6 |
| Sampling | 256 steps, cosine schedule | Table 6 |
| Compute | 512 TPU-v3, 20 days | Sec. 2.2 |
| RL | REINFORCE, γ = 0.9, at most 100 steps, reward × 0.05, batch 64 | App. D.2, Table 7 |
| η | **not in our extraction** | n/a |

```python
def step(history, action):
    c, n = (history, embed(action)), (history, None)
    o = randn(T, H, W, 3)
    for k in reversed(range(K)):
        e = (1 + eta) * net(o, k, c) - eta * net(o, k, n)
        o = ddim(o, e, k)
    return upsample(o)

for ep in range(N):
    h = start_images(); traj = []
    while not done:
        a, logp = policy.sample(h[-1], text)
        h = append(h, step(h[-4:], a)); traj.append((logp, h[-1], a))
    R = success_classifier(h[-1], text)
    reinforce(traj, R)
```

**Tests for the future code**
1. The same start, two opposite actions: the results differ in the right direction. Measure this over η.
2. With η = 0, it equals the ordinary conditional model.
3. Long-run test: 1, 2, 4, 8 pieces in a row, and the error against a real simulator.
4. The policy improves in the video model AND in the real toy world. If only the first is true: exploitation.
5. A nonsensical action: what comes out? Collect examples.

**Start small.** Video diffusion with 32 × 32 pixels on a pushing game with known physics. There, you can check every prediction.

## Check yourself
1. Why is a caption a poor action for training a simulator, and yet useful?
2. How would you make the model say "I don't know"?
3. The reward also comes from a model. How many models can the policy deceive now?
