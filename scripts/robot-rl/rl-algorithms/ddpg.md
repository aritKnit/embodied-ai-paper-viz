# DDPG: ask the critic which way to move

**Paper:** Lillicrap, Hunt, Pritzel, Heess, Erez, Tassa, Silver, Wierstra, ICLR 2016, [arXiv:1509.02971](https://arxiv.org/abs/1509.02971)
**The question:** Q-learning needs the best action. With continuous torques, how do you find a maximum over infinitely many?
**By the end you can:** derive the deterministic policy gradient, explain what replay and target networks each fix, and spot the failure this method is famous for.
**Assumed:** the chain rule, regression, basic feedback control. **Built here:** Q-functions, off-policy learning, actor-critic with a deterministic policy. [Policies and the one gradient](../../foundations/policy-math.md) helps.

Lines starting with `>` are narration, spoken word for word.

## 1. Throwing away good data

> The policy gradient has an expensive habit. It learns from a batch, and discards it. The data belonged to the old policy.
>
> But think about what a single step of robot data says. In this state, I applied this torque, I got this reward, and I landed there. That's a fact about the world. It stays true, whoever chose the torque. A fact like that should be usable for years.
>
> So let's look for a method that learns from facts, and not from one policy's behaviour. There is one. It's been known since the eighties, and in 2015 it had just learned to play Atari. It's called Q-learning. And it doesn't work on robots, for a very concrete reason.

**On screen:** a transition card (s, a, r, s′) drops into a growing library. An on-policy learner next to it burns its cards after each use.

**Source:** motivation in Sec. 1. The framing is ours.

## 2. Q-learning in one minute

> Suppose somebody gives you a function, Q. You give it a state and an action, and it returns the total future reward, if you take that action now, and behave well afterwards. With that function, control is easy. Try each action in Q, and take the best.
>
> How do we get it? From consistency. The value of what I do now must equal the reward I receive, plus the discounted value of the best thing I can do next. If the two sides disagree, move the left side towards the right.
>
> Each transition in the library gives one such equation, and it doesn't matter who collected it. That's what we were looking for. It's called off-policy learning.
>
> But look at the right-hand side. The best thing I can do next. There's a maximum over actions in there. In Atari there are up to eighteen buttons, so you just check them all.

**On screen:** a transition card feeds the equation. The left side slides toward the right. Then a zoom on "max", with 18 joystick icons being checked in turn.

```math
Q(s_t,a_t)\ \leftarrow\ r_t+\gamma\max_{a'}Q(s_{t+1},a')
```

**Source:** Sec. 2, standard Q-learning. The paper contrasts itself with DQN.

## 3. The maximum we can't take

> Now a robot arm with seven joints. Let's discretise as crudely as possible. Three choices per joint: push one way, push the other way, or nothing. Three to the power seven is two thousand, one hundred and eighty-seven combinations.
>
> That's for every state, at every time step, both to act and to learn. And with only three choices per joint, you can't do anything delicate. Finer bins make it explode.
>
> You could run an optimiser instead. Climb the Q surface at each step until you find its top. The authors point out that this is too slow to be practical, with large networks and an optimisation at every time step.
>
> So here's the question. Can we avoid solving that maximisation again and again, for states that look nearly the same?

**On screen:** a 7-joint arm. The count grows: 3, 9, 27 … 2187. Then the Q surface over two joint torques, with a climber that has to restart in every new frame.

**Source:** Sec. 1 (the 3⁷ = 2187 example is the paper's), Sec. 3.

## 4. Learn the maximiser

> Learn it. Train a second network, mu, whose job is to output the action that maximises Q. State in, one action out. It remembers the answers for states like this one.
>
> How do we train it? There's no label for the best action. But we have something better. Q is a neural network, so it's differentiable with respect to its action input. We can ask the critic: if I had pushed slightly harder, would you have liked it more?
>
> That's a slope in action space. It points towards better actions. Then the chain rule carries it into the actor's weights. Two factors. How Q changes with the action, times how the action changes with the weights.
>
> Compare this with the ordinary policy gradient. That one knows only a score for each action it tried. It has to infer the direction by comparing samples. Here the critic hands us the direction. One vector, with one number per joint. Notice, too, that this policy is not a distribution. There's no log probability anywhere. It's just a function.

**On screen:** Q as a hill over one action, in a fixed state. The actor's output is a dot on the slope; an arrow ∂Q/∂a pushes it uphill, and the arrow travels back through the actor network's weights.

```math
\nabla_{\theta^\mu}J\approx\mathbb E_{s\sim\mathcal R}\Big[\nabla_a Q(s,a)\big|_{a=\mu(s)}\;\nabla_{\theta^\mu}\mu(s)\Big]
```

**Source:** Eq. 6. The deterministic policy gradient theorem is from Silver et al. (2014).

## 5. By hand, once

> Let's do one by hand. Say the critic has learned this: the value is minus the square of the action minus two times the state. So the best action is twice the state. The actor is a single gain, theta, times the state. It starts at zero point five.
>
> Take state one. The actor says zero point five. The slope of Q there is three. Positive: push harder. The action changes by one for each unit of theta. So the gradient is three. With a learning rate of zero point one, theta becomes zero point eight. Then one point zero four. Then one point two three. It climbs towards two, which is right.
>
> If you do control, you've seen this before. The actor is a feedback gain, and we're tuning it by gradient, against a learned cost-to-go. For a linear system with quadratic cost, the answer would be the L Q R gain.

**On screen:** parabola Q(1, a) with its peak at 2. The dot steps 0.5 → 0.8 → 1.04 → 1.23 → 1.39. The gain θ on a line below moves in step.

```math
Q=-(a-2s)^2,\ \mu=\theta s:\qquad \frac{\partial J}{\partial\theta}=-2(\theta s-2s)\cdot s\ \xrightarrow{s=1,\ \theta=0.5}\ 3
```

**Source:** our example.

## 6. Two reasons it explodes

> Now put it in code: two networks, trained on a stream of robot data. It blows up. For two separate reasons.
>
> First, the data. Consecutive samples from a robot are almost copies of each other. A network trained on them forgets everything else. The repair is the library. Store a million transitions, and train on random draws. The paper calls it a replay buffer, and it only works because we're off-policy.
>
> Second, and more interesting: the target. We move Q towards the reward plus gamma times Q. The thing we chase is made from the thing we change.
>
> Here's the smallest example I know. Two states. Their values are w and two w, sharing one weight. All rewards are zero, so the right answer is w equals zero. Start at one. The first state looks at the second, and is told it should be worth nearly two. So w goes up. But that raises the second as well. So the target goes up again. After a hundred updates, w isn't zero. It's eleven thousand.

**On screen:** two bars, w and 2w. Each update raises the first toward 0.99 × the second, and both jump. The counter runs from 1 to 11,488.

```math
w\leftarrow w+0.1\,\big(\underbrace{0.99\cdot 2w}_{\text{target}}-w\big)\ \Rightarrow\ w_{100}\approx 1.1\times10^{4}
```

**Source:** replay in Sec. 3. The two-weight example is a standard illustration (after Tsitsiklis and Van Roy), computed by us.

## 7. Chase a slow copy

> The repair is to chase something that moves slowly. Keep a second copy of each network, the target network. Compute the targets from the copy. And after every update, move the copy a tiny fraction towards the real one: one part in a thousand.
>
> How slow is that? It takes about seven hundred updates for the copy to move halfway. So for hundreds of updates, learning Q is nearly ordinary regression, with nearly fixed labels.
>
> Run the two-bar example again. After a hundred updates, w is about two, not eleven thousand. But be honest: it still isn't zero, and it's still rising. The slow copy buys stability in practice. It doesn't prove convergence. The authors say this too. With nonlinear networks, the guarantees are gone.
>
> In their ablations, this is the ingredient that matters most. Without target networks, learning is very poor in many environments.

**On screen:** the same two bars with a ghost pair behind them. The ghost creeps. Counter after 100 updates: 2.14. A faint line continues upward, labelled "slower, not solved".

```math
y=r+\gamma\,Q'\big(s',\mu'(s')\big),\qquad \theta'\leftarrow\tau\theta+(1-\tau)\theta',\quad \tau=0.001
```

**Source:** Secs. 3–4, Eqs. 4–5, Fig. 2, Sec. 6 on guarantees. The half-life of 693 updates is ours: ln 2 / τ.

## 8. A policy that never explores

> One problem is left. The policy is deterministic. In the same state, it always does the same thing. So it never finds out about anything else.
>
> With an off-policy method, the fix is allowed to be simple. Add noise to the action while collecting data. The critic doesn't mind. A transition is a fact, whoever chose the action.
>
> But independent noise at every step is a poor explorer for a physical system. Motors and masses average it out. Push left, push right, a hundred times a second, and the arm just trembles. So the paper uses noise with memory, an Ornstein-Uhlenbeck process. It drifts. It pushes one way for a while. After eight steps, about a quarter of the push is still there.
>
> It was a reasonable idea. Later work found that plain Gaussian noise often does just as well. But think about your own robot: what does noise at this rate actually do to the joint?

**On screen:** two noise traces and the position of a mass driven by each. White noise: the mass jitters in place. Correlated noise: it wanders.

```math
n_{t+1}=n_t-0.15\,n_t+0.2\,\varepsilon_t,\qquad \text{std}\approx0.38,\quad \text{corr}(n_t,n_{t+8})=0.85^8\approx0.27
```

**Source:** Eq. 7, Sec. 7 (θ = 0.15, σ = 0.2). The unit time step is our assumption. The remark on Gaussian noise refers to later work such as TD3.

## 9. The complete loop

> Put it together. Act, with noise. Store the transition. Draw sixty-four old ones at random. Compute targets with the slow copies. Fit the critic to them by squared error. Move the actor along the critic's slope. Move the slow copies by a thousandth. Repeat at every single time step.
>
> The critic's learning rate is ten times the actor's. That's sensible: the actor follows the critic, so the critic should settle first.
>
> There's one more tool. Joint angles, velocities and distances have very different scales. So they normalise each layer's inputs across the minibatch, and the same settings can then be used on every task.
>
> At run time, only the actor is needed. One forward pass of about a hundred thousand parameters. That's cheap enough for almost any controller. The expensive critic stays in the lab.

**On screen:** the full loop with four networks, two solid and two ghosted. Then deployment: everything fades except μ.

**Source:** Algorithm 1, Sec. 3 (batch normalisation), Sec. 7. The paper gives about 130,000 parameters for the low-dimensional networks.

## 10. The evidence, and the famous failure

> They test on more than twenty simulated tasks, with one set of hyperparameters, from joint readings and in many cases directly from pixels. Zero is a random policy. One is a planner that knows the true physics. On several tasks the learned policy does better than the planner. Most are solved within two and a half million steps, which they estimate is twenty times fewer than deep Q-learning needs for Atari.
>
> Now look at the critic itself. On simple tasks, its predictions match the returns it really gets. On harder ones, they're off.
>
> And here's why that's dangerous. The actor's whole job is to find actions the critic likes. If the critic is wrong somewhere, and too optimistic, that's exactly where the actor goes. It's an adversary, searching for errors. Then the target is computed at that same action, and the error feeds itself.
>
> This is called overestimation. In practice it makes this algorithm brittle: great on one seed, dead on the next. The fixes came three years later. Take two critics and believe the lower one. And let the policy stay random. That's soft actor-critic.

**On screen:** the true Q hill, and the learned one with a false spike. The actor's dot leaves the true peak and climbs the spike. A second critic without the spike appears, and the minimum of the two removes it.

**Source:** Sec. 4, Table 1, Fig. 3; training budget Sec. 4. The overestimation argument follows later work (Fujimoto et al., 2018). The paper itself only reports that estimates degrade on harder tasks.

## Maths sheet

**M1. Bellman equation for a deterministic policy.** Q^μ(s, a) = E[r + γ Q^μ(s′, μ(s′))]. There's no expectation over actions, so any transition is usable, whoever generated it (Eq. 3).

**M2. Critic loss.** L = mean (Q(s, a) − y)², y = r + γ(1 − terminal)·Q′(s′, μ′(s′)). No gradient through y (Eqs. 4–5).

**M3. Actor gradient.** ∇_{θ^μ} mean Q(s, μ(s)). In code: minimise −Q(s, μ(s)) with the critic's weights frozen (Eq. 6).

**M4. Link to the stochastic gradient.** For a Gaussian policy with σ → 0, the policy gradient tends to M3 (Silver et al., 2014).

**M5. Soft update half-life.** ln 2 / −ln(1 − τ) = 693 steps for τ = 0.001.

**M6. Why the max is biased.** If Q̂ = Q + noise, then E[max Q̂] ≥ max E[Q̂]. An actor trained to maximise Q̂ inherits this bias.

**M7. Is log π available?** No. The policy is a point mass. PPO's ratio and SAC's entropy don't exist here.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Hidden layers | 400, 300, ReLU; actor output tanh | Sec. 7 |
| Action enters Q | at the second hidden layer | Sec. 7 |
| Learning rates (Adam) | actor 1e-4, critic 1e-3 | Sec. 7 |
| Critic weight decay | 1e-2 | Sec. 7 |
| γ, τ | 0.99, 0.001 | Sec. 7 |
| Batch | 64 (low-dimensional), 16 (pixels) | Sec. 7 |
| Replay size | 1e6 | Sec. 7 |
| Output layer init | uniform ±3e-3 (low-dimensional) | Sec. 7. The interval printed for pixels looks like a typo in our copy, so check the PDF |
| Other layers init | uniform ±1/√fan-in | Sec. 7 |
| Noise | OU, θ = 0.15, σ = 0.2 | Sec. 7 |
| Pixels | 3 conv layers with 32 filters, no pooling, then 200, 200; 64×64 input; 3 frames stacked (9 channels) | Secs. 4, 7 |
| Batch norm | state input, all μ layers, Q layers before the action | Sec. 3 |
| Warm-up steps before learning | **not stated in the paper**. 1,000–10,000 random steps is common | our note |

```python
a = clip(mu(s) + ou.step(), -1, 1); s2, r, term, done = env.step(a)
buf.add(s, a, r, s2, term)                          # store term, not done: a time limit isn't terminal

S, A, R, S2, D = buf.sample(64)
with no_grad():
    y = R + gamma * (1 - D) * Q_t(S2, mu_t(S2))
critic_opt.step(mse(Q(S, A), y))
actor_opt.step(-Q(S, mu(S)).mean())                 # update only the actor's parameters
for p, pt in pairs: pt.lerp_(p, tau)
```

**Tests for the future code**
1. Quadratic critic from section 5: θ goes 0.5, 0.8, 1.04, 1.232, 1.3856 with learning rate 0.1.
2. The two-weight example gives 1.15e4 after 100 updates, and 2.14 with a target copy at τ = 0.001 (update the copy after each step).
3. After the actor step, no critic weight has changed.
4. The final tanh stays unsaturated at the start (|output| < 0.1), thanks to the ±3e-3 initialisation.
5. Log mean Q(s, μ(s)) next to the real discounted return. If the first climbs away from the second, you're seeing overestimation.

**Start small.** Pendulum swing-up. It has one action and trains on a CPU. Remove the target network, then the replay buffer, and compare.

## Check yourself
1. Why can this method use a transition collected by a joystick, while PPO can't?
2. The gradient ∇_a Q is evaluated at μ(s). In which regions of action space does the critic have to be accurate, and which data keeps it accurate there?
3. Would you store a transition that ended because of a time limit as terminal? What does the critic learn if you do?
