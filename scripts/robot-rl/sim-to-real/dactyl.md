# Dactyl: a hand that learned a hundred years of juggling

**Paper:** OpenAI (Andrychowicz et al.), 2018, [arXiv:1808.00177](https://arxiv.org/abs/1808.00177)
**The question:** can a controller for 24 joints and dozens of changing contacts be learned in simulation, when that simulation is certainly wrong?
**By the end you can:** design an asymmetric actor-critic, randomise dynamics instead of pictures, and explain why the policy needs memory.
**Assumed:** PPO, LSTMs, PD control. **Built here:** dynamics randomisation, asymmetric information, memory as system identification. Watch [Domain randomisation](domain-randomization.md) and [PPO](../rl-algorithms/ppo.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Try to turn a cube

> Take a die in one hand, and turn it so that the six faces up. Don't use the other hand. Watch what your fingers do. One pushes, two hold, one lets go and reaches around. The contacts change several times a second.
>
> For a robot hand, that's one of the worst problems in control. Twenty-four joints, moved by twenty tendon actuators. If you plan with a model, you must decide at each moment which finger touches where. The number of combinations explodes. And the model must know the friction, which nobody can measure at a fingertip.
>
> So learn it. But a real hand breaks after a few hours, and learning needs years. So learn it in simulation. And there, friction, tendons and soft fingertips are simulated badly.
>
> That's our starting position. The simulator is wrong, we know it, and we have no other choice.

**On screen:** a hand with a cube. The contact graph beside it flickers between configurations. A counter: 24 joints, 20 actuators.

**Source:** Secs. 1–2. The hand is a Shadow Dexterous Hand.

## 2. Calibrate, and it still fails

> The first idea is to make the simulator right. They do that as far as it goes. They record a few minutes of movement, and tune two hundred and sixty-four parameters, until the simulated hand follows the real one.
>
> Then train a policy in this one, carefully calibrated simulator. In there, it's excellent. On the real hand, on average, it manages about one rotation before it drops the cube. The median is zero.
>
> What has gone wrong? The policy is an optimiser. It finds the best behaviour for this simulator, down to the last detail. If the simulated friction is slightly too high, it'll hold the cube a little too loosely, because in there, that's enough. It balances on the edge of the model. And reality is on the other side of that edge.
>
> We've seen this in pictures. A network takes whatever predicts best, even if it's an accident of the simulator. Here the accident is a physical one.

**On screen:** the true friction and the calibrated friction as two close marks. The policy's grip force sits exactly at the limit for the second. On the real hand, the cube slides.

**Source:** App. C.3 for calibration; Table 4, "no randomizations": 1.1 ± 1.9, median 0 (10 trials).

## 3. A new physics for every episode

> So the same medicine. Before each episode, roll the dice, and build another world. The cube is up to five percent larger or smaller. Masses vary by half. Friction by thirty percent. Joint damping by a factor of three, up or down. Even gravity gets a push.
>
> Then the things that the simulator can't do at all. The real motors have play in their gears: so they build a crude model of it. The real position sensors lose a marker now and then: so freeze it for a second. Actions sometimes arrive one step late. And random little forces tug at the cube, for everything they've forgotten.
>
> None of these is accurate. They don't have to be. The policy must learn to live with not knowing.
>
> Which of them matter? Leave out the physical variation: on the real hand, three and a half rotations instead of nineteen. Leave out the unmodelled effects: also three and a half. Without observation noise, fifteen. So in this case, the forces matter more than the sensors.

**On screen:** a row of dice, one for each parameter, rolled at the start of every episode. Then bars for the ablation on the real hand: 1.1, 3.5, 3.5, 15.1, 18.8.

**Source:** Table 1, App. C.2, Table 4 (means of 10 trials each, with large spread: 18.8 ± 17.1).

## 4. What the policy sees, and what its teacher sees

> On the real hand we can track the fingertips and the cube. The joint angles are measured too, but those sensors are noisy, and hard to simulate faithfully. So the policy doesn't use them. It sees five fingertip positions, the position of the cube, and the rotation that's still missing.
>
> But during training we're in a simulator, and we know everything. Velocities, all joint angles, all exactly. Not to use this would be a waste. But if the policy used it, it couldn't run on the real hand.
>
> Now remember who needs what. In actor-critic learning, there are two networks. The actor chooses the action. The critic only says how good the situation is, and it exists only during training. So give the critic everything. It becomes a better judge, its advantages become less noisy, and the actor never sees a number that it won't have later.
>
> This is called asymmetric actor-critic. It costs nothing, and you should use it whenever you train in simulation.

**On screen:** two columns: actor (fingertips 15, cube 3, relative rotation 4) and critic (all of these plus joint angles, velocities, true orientation). On deployment, the critic's column falls away.

```math
\nabla_\theta J=\mathbb E\big[\nabla_\theta\log\pi_\theta(a_t\mid o_{\le t})\,\hat A_t\big],\qquad \hat A_t\ \text{computed with}\ V_\psi(s_t^{\text{full}},\,h^V_t)
```

**Source:** Sec. 4.1, Table 2.

## 5. The policy itself

> Let's build the policy. The inputs go through one layer of a thousand and twenty-four units, and then an LSTM with five hundred and twelve. The output: a target angle for each of the twenty actuators, relative to the current one.
>
> Not a Gaussian this time. Each coordinate is cut into eleven bins, and the network outputs a probability for each bin. So there are twenty small lotteries, with eleven tickets each. Two hundred and twenty numbers. If you wanted one lottery over all combinations, you'd need eleven to the twenty. The price of the shortcut: given the state, the joints are drawn independently.
>
> Why bins? A Gaussian has one peak. Bins can have two: push left or push right, but nothing in between. We know that problem. The authors report that bins were easier to train.
>
> The log probability is simply the sum of twenty logarithms. That's all PPO needs. The clip is zero point two, as always.

**On screen:** the network, then 20 histograms with 11 bars each. One bar per histogram lights up as the sample. Below: 20 × 11 = 220 against 11²⁰ ≈ 6.7 × 10²⁰.

```math
\pi(a\mid o_{\le t})=\prod_{j=1}^{20}\text{Cat}\big(a_j;\,p_j(h_t)\big),\qquad \log\pi=\sum_{j=1}^{20}\log p_{j,a_j}
```

**Source:** Sec. 4.2, App. C.1, D.1. ε = 0.2, γ = 0.998, λ = 0.95, entropy coefficient 0.01 (Table 10).

## 6. The reward adds up

> The reward is short. At each step: the angle to the goal before, minus the angle to the goal after. So turning towards it pays, and turning away costs the same amount. Five points extra when a goal is reached. Minus twenty for dropping the cube.
>
> Why the difference, and not simply the angle itself? Add up the differences over a whole movement. Everything in the middle cancels. What remains is the angle at the start, minus the angle at the end. So however the hand wobbles on its way, it can't collect more than the distance it really covered. You can't earn points by turning back and forth.
>
> When a goal is reached, a new one appears, up to fifty times. So dropping doesn't only cost twenty. It costs all the goals that were still to come. With a discount of zero point nine nine eight, and steps of eighty milliseconds, the hand looks about forty seconds ahead. So it learns to hold on.

**On screen:** the angle over time, with green and red steps. The sum telescopes to one arrow. Then the goal counter with +5 each, and the fall at −20.

```math
\sum_{t=0}^{T-1}(d_t-d_{t+1})=d_0-d_T,\qquad \frac{1}{1-\gamma}\cdot 0.08\,\text{s}=40\,\text{s}
```

**Source:** Sec. 4.2, App. C.1. The horizon estimate is ours.

## 7. Why it needs memory

> Now the most interesting experiment. Replace the LSTM by an ordinary network, with no memory. The real hand goes from about nineteen successes to fewer than five.
>
> Why does it need the past? The position of the fingers and the cube should be enough to choose a movement. In one fixed world, it would be. But in training, each episode has a different one. Is this cube heavy, or light? Is it slippery? You can't see that in one frame. You can see it in how the cube reacted to the last push.
>
> So the network has a reason to remember: it identifies the system, while acting. The authors checked. After five seconds, they read the internal state of the memory, and asked: is this cube larger or smaller than average? In eighty percent of the cases, the answer was in there.
>
> Nobody asked for that. If you randomise the world, and give the policy a memory, adaptation emerges. R M A later built the same thing on purpose, with a separate module.

**On screen:** the hidden state as a coloured strip over 5 seconds. A small probe reads "bigger than average", and its confidence climbs. Then bars: LSTM 18.8, without memory 4.7.

**Source:** Sec. 6.4, Table 5 (real hand).

## 8. A hundred years

> All of this randomisation has a price, and here it is in hours. In one fixed world, the policy needs about three years of simulated experience. With everything randomised, about a hundred years. Thirty times more.
>
> They get through it in fifty hours. More than six thousand processor cores simulate, and eight graphics cards learn. That's two years of experience in every hour.
>
> With the vision version, there's one more network. Three cameras look at the hand, and it estimates the position and rotation of the cube. It's trained on a million rendered images, randomised as in the last video. On real images it's off by about five degrees and nine millimetres. Good enough: fifteen successes on average, against nineteen with the expensive motion tracking.
>
> Then the policy runs on the real hand, twelve times a second. No fine-tuning.

**On screen:** two clocks: simulated years and wall-clock hours, 3 y / 1.5 h and 100 y / 50 h. Then the farm: cores → GPUs → weights. Then the three cameras.

**Source:** Secs. 4.3, 6.3 (Fig. 8), Table 6, Table 3.

## 9. What came out, and what it cost

> The movements look familiar. The hand uses a tip pinch, a tripod grip, it walks its fingers around the cube, and it lets gravity do some of the work. There are names for all of these in the literature on human hands. No human ever demonstrated them. It also prefers the little finger for fine work, probably because that one has an extra joint in this robot.
>
> And the numbers, soberly. In simulation, the median is fifty successes, and that's the cap. On the real hand it's thirteen. The mean is nineteen, with a spread just as large. So some trials were brilliant, and others ended at once. An eight-sided prism managed only five.
>
> The gap is still there. It got smaller, from zero to thirteen.
>
> What to take with you: if you can't make the model right, make it uncertain. Give the critic everything, and the actor only what's real. And give the policy a memory, so that it can find out which world it has landed in.

**On screen:** six grasp types with their names. Then two distributions of successes: simulation piled up at 50, reality spread from 0 to 50 with the median at 13.

**Source:** Sec. 6.1, Fig. 7, Table 3 (state-based block; octagonal prism median 5).

## Maths sheet

**M1. Factorised categorical policy.** log π = Σ_j log p_{j,a_j}; entropy = Σ_j H(p_j). The bin centre for index k in 0..10 is −1 + 0.2k.

**M2. The optimal policy under randomisation.** With ξ hidden and fixed per episode, the problem is a POMDP. The optimal policy depends on the belief p(ξ | history). An LSTM is a learned approximation of that belief.

**M3. Asymmetric critic.** ∇J stays unbiased for any baseline that doesn't depend on a_t. Subtracting V(s_full) is therefore valid, even though the actor doesn't see s_full. (With GAE and λ < 1 there's a bias from the critic's errors, as always.)

**M4. Telescoping reward.** Σ(d_t − d_{t+1}) = d₀ − d_T for γ = 1. With γ < 1 it's only approximately so.

**M5. Rotation distance.** d = 2·arccos(|⟨q₁, q₂⟩|), and the absolute value is needed because q and −q are the same rotation.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Actor input | fingertips (15), object position (3), relative target orientation (4) | Table 2 |
| Networks | dense 1024 ReLU → LSTM 512; same shape for the critic, separate weights | App. D.1 |
| Action | 20 joints × 11 bins, relative targets, smoothed with coefficient 0.3 | App. C.1 |
| Step | 80 ms (10 MuJoCo steps of 8 ms) | App. C.1 |
| PPO | ε 0.2, γ 0.998, λ 0.95, entropy 0.01, Adam 3e-4, minibatch 25.6k | Table 10 |
| Reward | d_t − d_{t+1}, +5 per goal (within 0.4 rad), −20 for a drop | Sec. 4.2 |
| Object size | × U[0.95, 1.05] | Table 1 |
| Masses | × U[0.5, 1.5] | Table 1 |
| Friction | × U[0.7, 1.3] | Table 1 |
| Damping | × logU[0.3, 3] | Table 1 |
| P-gain | × logU[0.75, 1.5] | Table 1 |
| Gravity | + N(0, 0.4) m/s² per axis | Table 1 |
| Delay | one step with p = 0.5 per actuator | App. C.2 |
| Goal timeout | 80 s in Sec. 6.2, 8 s in App. C.1: **the paper contradicts itself** | n/a |

```python
def reset(env, rng):
    xi = dict(size=rng.uniform(.95, 1.05), mass=rng.uniform(.5, 1.5, n_bodies),
              fric=rng.uniform(.7, 1.3), damp=exp(rng.uniform(log(.3), log(3), n_joints)))
    env.set_physics(xi)                                # fixed for the whole episode
    return env.obs(), zeros_lstm_state()

logits = actor(lstm(ffn(norm(obs_real))))              # [B, T, 20, 11]
dist   = Categorical(logits=logits)
logp   = dist.log_prob(bins).sum(-1)
value  = critic(lstm_v(ffn_v(norm_v(obs_full))))
# recurrent PPO: train on short sequences, start each from the LSTM state stored at collection
```

**Tests for the future code**
1. Σ rewards without bonuses equals d₀ − d_T.
2. d(q, −q) = 0.
3. The policy's output has 220 logits. The entropy of a fresh policy is about 20·ln 11 = 47.96.
4. No critic-only input reaches the actor: change the object's velocity and the action distribution must not move.
5. Memory probe: on a toy with hidden mass, a linear probe on the LSTM state should predict the mass better after 5 s than after 0.5 s.

**Start small.** A cart with hidden mass and friction, moved to a target. Compare an MLP and an LSTM policy, with and without randomisation. The four cases show the paper's Tables 4 and 5 in miniature.

## Check yourself
1. Why is it fine for the critic to see the friction coefficient, but not for the actor?
2. What would the reward d_t (negative angle at each step) encourage differently from d_t − d_{t+1}?
3. Suppose friction were resampled at every step instead of once per episode. Would memory still help?
