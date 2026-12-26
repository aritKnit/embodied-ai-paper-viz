# DayDreamer: learning to walk in an hour, mostly by imagining it

**Paper:** Wu, Escontrela, Hafner, Goldberg, Abbeel, CoRL 2022, [arXiv:2206.14176](https://arxiv.org/abs/2206.14176)
**The question:** no simulator, no demonstrations, no resets. Can a robot learn on the floor of a lab before the day is over?
**By the end you can:** describe learning inside a latent world model, compute a λ-return by hand, and separate acting from learning in software.
**Assumed:** VAEs, recurrent networks, actor-critic. **Built here:** world models on hardware, imagined rollouts, asynchronous learning. The [Dreamer](../../embodied-ai/world-models/dreamer.md) script has the model in more depth.

Lines starting with `>` are narration, spoken word for word.

## 1. On its back

> A robot dog lies on its back on the floor. Its legs are in the air. It has never moved before. There's no simulator, nobody shows it anything, and nobody helps it up.
>
> An hour later, it's walking.
>
> Compare that with what we've seen. The walking robots in simulation needed a hundred and forty-seven million steps. This one gets twenty steps per second. In an hour, that's seventy-two thousand. Two thousand times fewer.
>
> So either this robot is incredibly talented. Or it's practising somewhere we can't see.

**On screen:** the robot on its back, a clock running. Two bars on a log scale: 147,000,000 and 72,000 steps.

**Source:** Sec. 3.1 (20 Hz, about 1 hour). The simulation count is from the Legged Gym script; that task is harder, so it's a comparison of scale only.

## 2. Two ways to use a second

> What can you learn from one second on the robot? PPO takes a gradient from it, and throws it away. Soft actor-critic keeps it, and looks at it again and again. That's better. But it always asks the same question: how good was this action, that I really took?
>
> There's more in there. This second also shows how the world works. When I push this leg down, the body rises. That's true for many other plans as well, not only the one that I happened to try.
>
> So use the data to learn a model of the world. And then practise in the model. Try a thousand movements there, that you never carried out. You don't need the robot for that, just a graphics card.
>
> The idea is old. The danger is just as old. A model is never quite right. And a policy that practises inside it will find exactly the places where it's wrong.

**On screen:** one second of data goes to three places: a bin (PPO), a drawer that's opened repeatedly (SAC), and a small copy of the world in which many ghost robots try things.

**Source:** Secs. 1–2.

## 3. A model that doesn't draw

> What should the model predict? The obvious choice is the next camera image. But that's expensive, and most of it is irrelevant. The pattern on the wallpaper doesn't matter for walking. And if you feed predicted images back in, the errors pile up from step to step.
>
> So compress. An encoder turns the sensors into a small state. In this paper, it's a recurrent memory, plus thirty-two little dice with thirty-two faces each. The dynamics network predicts the next state from this state and the action. Not the picture. Only the code.
>
> A decoder is there as well, and it has to reconstruct the sensors from the code. That forces the code to contain what matters. But it's only needed for learning. When the robot imagines, nobody draws any pictures.
>
> And a reward network says how much reward there is in each state. Now you can run forward: state, action, next state, reward. All in a compact space, for thousands of sequences at the same time.

**On screen:** sensors → encoder → a small code, 32 dice → decoder. Then the decoder fades, and a chain of codes runs on alone, with a reward above each.

```math
\begin{aligned}\text{encoder: }&s_t\sim enc_\theta(s_t\mid s_{t-1},a_{t-1},x_t) &\text{decoder: }&x_t\approx dec_\theta(s_t)\\ \text{dynamics: }&s_t\sim dyn_\theta(s_t\mid s_{t-1},a_{t-1}) &\text{reward: }&r_t\approx rew_\theta(s_{t+1})\end{aligned}
```

**Source:** Sec. 2, Eq. 1, App. D (32 latents with 32 classes).

## 4. Practising in the head

> Now the policy practises. Take a real state from the memory. From there, let the policy act in the model, for fifteen steps. In parallel, from sixteen thousand starting points. That's two hundred and forty thousand imagined steps, for a single update. More than three hours of robot time.
>
> Why only fifteen steps? Because the model gets less exact, the further you go. At twenty steps per second, that's less than a second. How is the robot supposed to learn something long-term from that?
>
> With a critic, as always. It estimates what comes after the fifteen steps. The model covers the near future, and the critic covers the rest. Each does what it does well.
>
> And one more thing is different now. The model is a network. We can differentiate through it. In the foundations video, we said: you can't differentiate through the floor. But through an imagined floor, you can.

**On screen:** a sheaf of short curves growing out of points along the real path, each with a critic flag at its end. Then a gradient arrow runs backwards through the imagined chain, past the place where the wall used to be.

**Source:** Sec. 2 (batch 16K), App. D (H = 15; the main text says 16). For continuous actions, the actor's gradient flows through the model; for discrete ones they use REINFORCE.

## 5. The target, by hand

> How good is an imagined state? You can trust the critic immediately, after one step. Or sum up all the imagined rewards, and only ask the critic at the end. The first relies on the critic, the second on the model. As with the advantage in the foundations video, we mix the two.
>
> Do it once. Three steps. Reward zero, zero, one. The critic says for the next states: zero point five, zero point six, zero point eight. Both dials are at zero point nine five.
>
> From the back. The last step: one, plus zero point nine five times zero point eight. One point seven six. The middle one: a small part of the critic's zero point six, and a large part of the one point seven six. That gives one point six two. The first: one point four eight.
>
> So the first state is told: you're worth one and a half, although nothing happens there. The critic learns this number. And the policy is changed so that the number grows.

**On screen:** three imagined states, filled from right to left: 1.76, 1.617, 1.483. The mixing of critic and return as two bars of 5% and 95%.

```math
V^\lambda_t=r_t+\gamma\big((1-\lambda)\,v(s_{t+1})+\lambda V^\lambda_{t+1}\big),\quad V^\lambda_H=v(s_H);\qquad L_\pi=-\mathbb E\Big[\sum_t V_t^\lambda+\eta\,\mathcal H[\pi(\cdot|s_t)]\Big]
```

**Source:** Eqs. 3–4. The numbers are ours, with the paper's γ = λ = 0.95. The paper writes the policy loss with the choice of gradient estimator made explicit.

## 6. Two threads

> On a real robot, there's a problem that doesn't exist in simulation. The world doesn't wait. If the network computes for a second between two steps, the robot falls over.
>
> So they separate acting from learning. One thread lives on the robot. It reads the sensors, updates the state, and asks the policy. Twenty times a second, always on time. The other thread lives on the graphics card. It draws recordings from the memory, and improves the model, the critic and the policy, without a break. From time to time, the first one gets new weights.
>
> That has a side effect. In normal papers, there's a setting: how many learning steps per robot step? Here it disappears. The learner simply does as many as it can.
>
> This is an architecture that you can copy, whatever the algorithm. We'll see it in the next two papers, too.

**On screen:** two timelines. Above: regular ticks at 20 Hz. Below: gradient steps, dense and irregular. A dotted arrow with the weights now and then.

**Source:** Sec. 2, Fig. 2.

## 7. One hour

> Back to the dog. Its reward is built in stages. First: is your back up? Only when that's almost achieved do the hips count, then the shoulders, then the knees. And only at the end, the speed. That way, each stage prepares the next.
>
> After five minutes, it rolls over, and lands on its feet. After twenty, it stands. After an hour, it walks at the desired speed. The gait isn't beautiful, it's more of a hop. But it's its own.
>
> Then they push it with a pole. At first, it falls. Within ten minutes, it's learned to hold its ground, or to roll and get up quickly. It hasn't been switched over to some other mode. It simply goes on learning.
>
> Soft actor-critic, on the same robot, with the same time: it learns to roll over. It doesn't learn to stand up.

**On screen:** the timeline 0, 5, 20, 60 minutes with a sketch each. The five reward terms as lamps that come on one after the other. Then the pole.

**Source:** Sec. 3.1, Eq. 5 (each term is active only when the ones before reach 0.7), Fig. 4, Fig. 8.

## 8. Other bodies, same settings

> The same program, with the same settings, on three other robots. One arm sorts balls from one bin into another. Only a camera, and a reward that says: grasped, or dropped. After eight hours, two and a half objects a minute. That's close to a human with a joystick. The comparison methods that learn without a model get stuck: they pick the ball up, and drop it into the same bin again.
>
> Another arm moves a soft toy. Three point one per minute, as fast as the person. And a small ball-shaped robot finds its way to a point, just from the camera image. There, a model-free method does equally well. The world model isn't always necessary.
>
> One observation is nice. In the morning, the sun came up, and the light changed. The performance collapsed. After five hours of continued learning, it was better than before. It's reassuring, because it recovers. And it isn't, because a sunrise was enough.

**On screen:** three small panels with rates: 2.5/min, 3.1/min, distance 0.15. Then the curve with a dip labelled "sunrise".

**Source:** Secs. 3.2–3.4, App. A.

## 9. What it costs

> So what's the catch? The model has to be learned from scratch, for each robot and each task. And if it's wrong, the policy practises nonsense. That's why it's constantly compared with real data.
>
> And the first hour isn't gentle. The robot throws itself around. For an arm next to people, that isn't acceptable. The authors mention wear, and that somebody had to intervene now and then.
>
> The next two papers go in a different direction. They leave out the model, and let a person help instead. A few demonstrations, and now and then a corrective hand.
>
> The thought to keep: experience is expensive, imagination is cheap. As long as you check your imagination against reality, again and again.

**On screen:** the loop of model and reality, with the comparison highlighted. A signpost with two arms: "a better model" (Dreamer) and "a helping hand" (SERL).

**Source:** Sec. 5.

## Maths sheet

**M1. World-model loss.** Reconstruction of x_t and r_t, plus KL between encoder and dynamics, with KL balancing 0.8: the dynamics are pulled to the encoder more than the reverse. See the Dreamer script.

**M2. λ-return.** With r = (0, 0, 1), v(s₂..s₄) = (0.5, 0.6, 0.8), γ = λ = 0.95: V = (1.4830, 1.6169, 1.7600).

**M3. Pathwise gradient.** With a = μ + σε and differentiable dynamics, ∂V^λ/∂φ flows through s_{t+1} = dyn(s_t, a_t). For discrete latents, a straight-through estimator is used.

**M4. REINFORCE gradient** for discrete actions: ∇log π(a_t|s_t)·(V^λ_t − v(s_t)), with no gradient through V.

**M5. Horizon.** 1/(1 − γ) = 20 steps: 1 s for the quadruped at 20 Hz, but 10 s for an arm at 2 Hz.

**M6. Policy.** Gaussian (continuous) or categorical; log π available.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Replay | 1e6, first in first out; learning starts at 1e4 | App. D |
| Batch | 32 sequences of length 32 | App. D |
| MLPs | 4 × 512, LayerNorm, ELU | App. D |
| RSSM | 512; 32 latents × 32 classes | App. D |
| KL balancing | 0.8 | App. D |
| Imagination | H = 15 (16 in Sec. 2), γ 0.95, λ 0.95 | App. D |
| Target critic | updated every 100 steps | App. D |
| Adam | 1e-4, ε = 1e-6, gradient clip 100 | App. D |
| A1 | 20 Hz, 12 motor angles, Butterworth low-pass filter, PD on the hardware | Sec. 3.1 |
| Arms | UR5 at 2 Hz, XArm at about 0.5 Hz; discrete steps | Secs. 3.2–3.3 |
| Entropy weight η | **not in our extraction** | n/a |

```python
def actor_thread():
    s = None
    while True:
        x = robot.sense(); s = enc(s, a_prev, x)
        a_prev = pi.sample(s); robot.act(a_prev); replay.add(x, a_prev, reward(x))
        sleep_until_next_tick()

def learner_thread():
    while True:
        batch = replay.sample(32, 32)
        states = wm.update(batch)                     # [32*32] start states, detached
        traj = imagine(dyn, pi, states, H=15)
        R = lambda_return(traj.r, v_target(traj.s), 0.95, 0.95)
        critic.step(mse(v(traj.s), R.detach()));  pi_opt.step(-(R + eta*entropy).mean())
        if step % 100 == 0: publish(pi, enc)
```

**Tests for the future code**
1. `lambda_return` reproduces M2.
2. λ = 0 gives one-step targets, λ = 1 the full imagined sum.
3. Open-loop check: feed 5 real steps, then predict 15 from actions only. The decoded result must be better than "nothing changes".
4. The actor thread's period stays constant while the learner runs.
5. Weights that reach the actor are a consistent set: encoder and policy from the same step.

**Start small.** Pendulum with a delay of 50 ms per real step, two threads, and a tiny model without images.

## Check yourself
1. Why are the starting points for imagination taken from real data, and not from imagined states?
2. The learner is suddenly ten times slower. What gets worse, and what doesn't?
3. In which case would you prefer SAC to a world model on your robot?
