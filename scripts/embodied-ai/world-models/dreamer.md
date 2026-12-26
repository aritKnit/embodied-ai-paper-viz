# Dreamer: gradients through imagined futures

**Paper:** Hafner, Lillicrap, Ba, Norouzi, ICLR 2020, [arXiv:1912.01603](https://arxiv.org/abs/1912.01603)
**The question:** if the world model is a neural network, why not differentiate the future with respect to the action?
**By the end you can:** write the latent model's loss term by term, train an actor and a critic purely in imagination, and explain what the critic adds.
**Assumed:** VAEs, reparameterisation, actor-critic. **Built here:** recurrent state-space models, latent imagination, analytic value gradients. Watch [World Models](world-models.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Breeding or calculating

> In the last video, an agent learned in its dream. It had eight hundred and sixty-seven numbers, and they were bred. Sixty-four candidates, the best survive, again.
>
> That works, but it's blind. The breeder only knows: this one lived longer. It doesn't know why. Not which steering movement at which moment made the difference.
>
> But the dream is a neural network. Every arrow in it is a formula. If I had steered a bit further to the left here, then the next state would've been a bit different, and the one after that as well, and the reward at the end. All these little changes can be calculated, with the chain rule.
>
> So don't ask: which driver was better? Ask: which direction makes this driver better? That's Dreamer. And with that, the policy can suddenly have hundreds of thousands of parameters.

**On screen:** left: 64 cars, a sorting machine. Right: a single path in the dream, along which an arrow runs backwards from the reward to the steering angle.

**Source:** Sec. 1.

## 2. A state you can dream in

> First, we need the dream. The model from the last video had two separate parts, seeing and predicting. V knew nothing of what M needed. Here, they're trained together.
>
> There are two ways to get to a state. One with your eyes open: you know the last state, the action, and you see the new image. That's the representation. The other with your eyes closed: you only know the last state and the action. That's the transition.
>
> And now the central requirement: both should say the same. What you'd expect with your eyes closed should be what you'd conclude with your eyes open. Because later, in the dream, there are no images. Then the transition has to manage on its own.
>
> How do you measure the disagreement between two bells? With the KL divergence. It's the bridge between waking and dreaming.

**On screen:** two bells above each time step: blue "eyes open", orange "eyes closed". A spring labelled KL pulls them together. Then the images disappear, and only the orange chain continues.

```math
\underbrace{p(s_t\mid s_{t-1},a_{t-1},o_t)}_{\text{representation}}\qquad\underbrace{q(s_t\mid s_{t-1},a_{t-1})}_{\text{transition}}\qquad\underbrace{q(r_t\mid s_t)}_{\text{reward}}
```

**Source:** Sec. 2, Eq. 1.

## 3. The loss, term by term

> The model has to do three things at once. Draw the image from the state: so the state has to contain what you can see. Say the reward: so it has to contain what counts. And don't let the two bells drift apart.
>
> The third one has two effects, that pull in opposite directions. It makes the prediction better. But it also holds back the seeing: every piece of information in the image that nobody could have foreseen costs something.
>
> If this is too strong, the model takes the easy way. It simply stops looking. Then both bells are the same, and the KL is zero. A perfect prediction of nothing at all.
>
> So there's an allowance. Up to three nats, the difference costs nothing. That's how much news each image may bring for free. Only beyond that does it become expensive. They're called free nats, and you'll find them in every implementation. If you leave them out, you'll wonder why your model has gone blind.

**On screen:** three weights on a scale: image, reward, KL. Then the KL curve with a flat floor up to 3. An image with "news": a ball suddenly appears.

```math
\mathcal J=\mathbb E\Big[\sum_t\ln q(o_t|s_t)+\ln q(r_t|s_t)-\beta\,\max\!\big(3,\ D_{KL}[\,p(s_t|s_{t-1},a_{t-1},o_t)\,\|\,q(s_t|s_{t-1},a_{t-1})]\big)\Big]
```

**Source:** Sec. 4, Eqs. 9–10, App. A (β = 1, 3 free nats).

## 4. The policy inside the dream

> Now the actor. It sees a dream state, and outputs a distribution over actions. A Gaussian, squashed with a hyperbolic tangent, as in soft actor-critic. And it uses the same trick. Don't roll the dice and forget how. Instead: mean plus spread times fixed noise.
>
> So the action is a formula. The next state is a formula, as well: again, mean plus spread times noise. The reward is a formula. The chain has no gap.
>
> Compare the two ways that we have by now. The policy gradient from the foundations: try it, and make it more likely if it was good. It needs the log probability, and no derivative of the world. And the way here: hold on to the noise, and differentiate through everything. It needs the derivative of the world, and no log probability.
>
> In the real world, only the first is possible. In a dream that you've made yourself, you can use the second. It delivers a direction for each dimension of the action, instead of one number for all of them.

**On screen:** two columns: "score function": a thumb up or down. "Pathwise": an arrow in the space of actions. The dream chain, on which the second lights up from end to end.

```math
a_\tau=\tanh\big(\mu_\phi(s_\tau)+\sigma_\phi(s_\tau)\,\epsilon\big),\ \epsilon\sim\mathcal N(0,I);\qquad \frac{\partial V}{\partial\phi}=\sum_\tau\frac{\partial V}{\partial s_{\tau+1}}\frac{\partial s_{\tau+1}}{\partial a_\tau}\frac{\partial a_\tau}{\partial\phi}+\dots
```

**Source:** Sec. 3, Eq. 3. The comparison links to [policy maths](../../foundations/policy-math.md).

## 5. Beyond the horizon

> How far do you dream? Fifteen steps. Any further, and the errors add up, and the gradient gets long and shaky.
>
> But fifteen steps is less than a second. An agent that only counts the rewards within this second is short-sighted. If the target is twenty steps away, nothing that it does brings anything. It stays put.
>
> So a second network. It estimates, at the end of the dream, what's still to come. The critic. It's trained on dreams as well, and never sees a real reward directly.
>
> The authors check this precisely. Dream horizon ten, twenty, thirty, forty. Without a critic, the result depends strongly on the length. With a critic, it hardly matters. That's the central figure in the paper, for me. The critic makes the short dream long.

**On screen:** a landscape with a target behind the horizon. Without a critic: everything is flat up to the edge. With one: a slope appears at the edge, which leads towards the target. Then the figure with two curves over the horizon.

**Source:** Sec. 3, Fig. 4.

## 6. Three ways of adding up

> How exactly are dreamed rewards and the critic combined? There are three versions in the paper.
>
> The first: only the rewards up to the horizon. That's the short-sighted one. The second: rewards for k steps, then the critic. The third: a mixture of all k's, with weights that fall off with lambda.
>
> We've calculated the third one already, in the video about the robot dog. Three states, one reward at the end, and from back to front: one point seven six, one point six two, one point four eight. It's the same formula.
>
> The actor wants to make this number large. The critic wants to predict it. Two losses, one number. With one important difference: for the critic, the number is held fixed. It should move towards the target. The target shouldn't come towards it.

**On screen:** the three formulas as three staircase pictures. The third as a weighted overlay. Then two arrows on the same number: "actor: up", "critic: get closer", with a padlock on the target.

```math
V_\lambda(s_\tau)=(1-\lambda)\sum_{n=1}^{H-1}\lambda^{n-1}V_N^n(s_\tau)+\lambda^{H-1}V_N^H(s_\tau);\qquad \max_\phi\mathbb E\sum_\tau V_\lambda,\quad \min_\psi\mathbb E\sum_\tau\tfrac12\|v_\psi(s_\tau)-\text{sg}(V_\lambda)\|^2
```

**Source:** Sec. 3, Eqs. 4–8. Recursion and numbers as in [DayDreamer](../../robot-rl/real-world-rl/daydreamer.md).

## 7. The loop

> And now everything in a circle. Drive for one episode in the real world, with the current policy, plus a bit of noise. Store everything. Then a hundred training steps. Each one: take fifty snippets of real memory, each fifty steps long. Improve the model. Start a dream at each of the two and a half thousand states. Improve the actor and the critic. Then the next real episode.
>
> Two and a half thousand states, each with fifteen steps: thirty-seven thousand dreamed steps for a single update.
>
> And watch who's allowed to learn from whom. The gradient of the actor flows through the model, but it doesn't change it. Otherwise, the model would learn to dream of nice worlds. It'd invent rewards. The model only answers to reality.
>
> That's an important separation. The dreamer mustn't write the dream.

**On screen:** the circle with three stations. Then the prohibition sign on the arrow from the actor's loss to the weights of the model: the arrow passes through, but the weights are frozen.

```math
50\times50=2{,}500\ \text{start states},\qquad 2{,}500\times15=37{,}500\ \text{imagined steps per update}
```

**Source:** Algorithm 1, App. A. The product is ours.

## 8. What it achieves

> Twenty control tasks from images. Walkers, swings, a cheetah. After five million steps, Dreamer averages eight hundred and twenty-three points out of a thousand. PlaNet, the predecessor, which plans anew at each step in the same kind of model, has three hundred and thirty-three.
>
> The best method without a model needs a hundred million steps for seven hundred and eighty-six. So twenty times as many.
>
> And in computing time, it's faster as well. PlaNet has to try out thousands of action sequences for each decision. Dreamer has a policy. One pass, done. Whoever has practised no longer has to think.
>
> Then the question of the representation. Drawing images works best. Instead, you can also learn to tell images apart, without drawing. That works for about half of the tasks. And only from the reward: hardly at all. The reward alone says too little about the world.

**On screen:** bars 823, 333, 786 with the steps 5 M, 5 M, 100 M. Then the three kinds of representation, with their curves.

**Source:** Fig. 6, App. G, Fig. 8. Training time: about 3 hours per million steps against 11 for PlaNet.

## 9. What follows

> For games with discrete actions, it wasn't yet competitive. You can't differentiate through a choice between left and right. And for each new kind of task, the settings had to be adjusted. How large is the reward? How strong is the allowance?
>
> The third version clears that away. One setting for a hundred and fifty tasks. And in the end, it digs for diamonds in Minecraft, without anybody ever having shown it how.
>
> Keep this picture: the chain in which every link is a formula. As long as nothing in it is torn, you can tell every action what it'll lead to.

**On screen:** the chain with a broken link at "discrete action". It's mended with an old acquaintance: REINFORCE.

**Source:** App. C; see [DreamerV3](dreamerv3.md).

## Maths sheet

**M1. ELBO.** ln p(o, r | a) ≥ E Σ[ln q(o|s) + ln q(r|s) − KL(p ‖ q)].

**M2. KL of diagonal Gaussians.** Σ[ln(σ_q/σ_p) + (σ_p² + (μ_p − μ_q)²)/(2σ_q²) − ½].

**M3. RSSM.** The state is split into a deterministic part h_t = GRU(h_{t−1}, s_{t−1}, a_{t−1}), and a stochastic part s_t (30-dimensional). Without h, it forgets. Without s, it can't express uncertainty.

**M4. λ-return, recursively.** V_t = r_t + γ[(1 − λ)v(s_{t+1}) + λV_{t+1}]. The index of r depends on the convention of the code.

**M5. Gradient variance.** Pathwise gradients pass through products of Jacobians: they grow or shrink exponentially with H. That's why H is short, and the gradient is clipped to 100.

**M6. Policy.** Tanh-Gaussian; log π available, but not needed for learning.

## Build sheet

| Setting | Value | From |
|---|---|---|
| State | 30-D Gaussian plus a recurrent part | App. A |
| Networks | 3 × 300, ELU | App. A |
| Batch | 50 sequences of length 50 | App. A |
| Learning rates | 6e-4 (model), 8e-5 (actor), 8e-5 (critic), clip 100 | App. A |
| H, γ, λ | 15, 0.99, 0.95 | App. A |
| KL | β = 1, 3 free nats | App. A |
| Actor | mean 5·tanh(·/5), spread by softplus | App. A |
| Exploration | N(0, 0.3), 5 random episodes at the start | App. A |
| Action repeat | 2 | App. A |
| Training | 100 steps per episode | App. A |
| Size of the recurrent part | **not in our extraction** (200 in the published code; check) | n/a |

```python
for _ in range(100):
    o, a, r = replay.sample(50, 50)
    post, prior = rssm.observe(enc(o), a)
    L = -logp(dec(post), o) - logp(rew(post), r) + clamp(kl(post, prior), min=3.0).mean()
    model_opt.step(L)

    s = flatten(post).detach()
    traj = [s]
    with frozen(rssm, rew, critic):
        for _ in range(15): s = rssm.imagine(s, actor.rsample(s)); traj.append(s)
        V = lambda_return(rew(traj), critic(traj), 0.99, 0.95)
    actor_opt.step(-V.mean())
    critic_opt.step(0.5 * (critic(sg(traj)) - sg(V)).pow(2).mean())
```

**Tests for the future code**
1. λ = 0, 1 and the example 1.76/1.617/1.483 with γ = λ = 0.95.
2. After the actor step, the weights of the model are unchanged.
3. The KL stays above 0. If it falls to 0 and the images become blurred, the model has gone blind.
4. "Eyes closed" for 15 steps, then draw: still recognisable.
5. Compare pathwise and REINFORCE gradients on a linear model with a known solution: same mean, much less spread.

**Start small.** Pendulum with a state instead of images. The model is a small MLP. First check test 5.

## Check yourself
1. What would happen if the gradient of the actor were allowed to change the reward network?
2. Why does the model need a random part, if the simulator is deterministic?
3. How would you tell from the curves whether H is too long or the critic is bad?
