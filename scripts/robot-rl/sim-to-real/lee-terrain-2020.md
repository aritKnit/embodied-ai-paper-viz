# Blind over rubble: a teacher who can see, a student who can feel

**Paper:** Lee, Hwangbo, Wellhausen, Koltun, Hutter, Science Robotics 2020, [arXiv:2010.11251](https://arxiv.org/abs/2010.11251)
**The question:** can a robot without cameras cross mud, snow and rubble, having trained only on rigid simulated ground?
**By the end you can:** build a teacher–student pipeline, write its loss, and generate terrain that is exactly hard enough.
**Assumed:** the ANYmal setup, temporal convolutions, particle filters. **Built here:** privileged distillation, action residuals on a gait generator, adaptive terrain curriculum. Watch [ANYmal](anymal-hwangbo.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Eyes closed

> A forest path. Wet leaves, roots, loose stones, and somewhere under the snow a ditch. A robot with laser scanners sees a surface, but the surface lies. Grass looks like an obstacle, and snow looks like a floor.
>
> A person can walk there at night. You put your foot down, it's lower than expected, and you adapt. You feel the ground.
>
> This paper takes that seriously. ANYmal gets no camera and no laser. Only what the body feels: joint angles, joint speeds, the tilt. The question is how much ground can be crossed with that.
>
> And there's a second restriction. Mud and snow can't be simulated fast enough. So training only has hard, rigid ground. If it works in the snow later, it's because the robot learned something more general than snow.

**On screen:** the robot in snow. The laser scan draws a smooth surface; the foot goes thirty centimetres through it. Then the sensors: camera and laser crossed out, joints and IMU remain.

**Source:** introduction and Results, p. 3.

## 2. Direct training fails

> We have everything ready, you might think. Take the learning method from the last video. Give the policy two seconds of history from the joints, so that it can work out the terrain. Put it on difficult ground, and train.
>
> The authors did this. The policy fails to learn to walk.
>
> Think about what it has to do. It has to learn how to walk on stairs. And it has to learn to recognise from joint movements that these are stairs. Two hard problems at once, and only one signal: a number that says how well it went. If it stumbles, was the movement wrong, or the recognition? The reward doesn't say.
>
> So the learning signal is too thin. Can we separate the two problems?

**On screen:** one black box with two question marks inside, "what's the ground like?" and "how do I step?", and a single thin reward wire going in.

**Source:** ablation, Fig. 5E–G: a student network trained directly with reinforcement learning fails.

## 3. First cheat, then teach

> Yes. In simulation, we know the ground. So first train a teacher that's allowed to cheat. It gets the height of the terrain around each foot, the friction, the contact forces, and whoever is pushing. With that, recognition is solved, and only the walking remains. The reinforcement learning works, in about half a day.
>
> Then a student. It only gets what the real robot has: two seconds of its own joint history. But it doesn't learn from rewards. It learns from the teacher. In each situation, the teacher says: I would do this. That's no longer a single number at the end. It's sixteen numbers, at every step. Ordinary regression.
>
> You know this from R M A. That paper came a year later, and it's built on the same idea. There the student estimates a small code and keeps the policy. Here the whole policy is learned again.

**On screen:** the box from before splits in two. Teacher: terrain map in, action out, thin reward wire. Student: joint history in, action out, sixteen thick wires from the teacher.

**Source:** Methods, pp. 7–9. Teacher about 12 h, student about 4 h (Table S1).

## 4. The student's loss

> Let's write the loss. The student should choose the same action as the teacher. And it should think the same. The teacher compresses what it knows about the ground into a small vector. The student has to produce the same vector from its history. So: two squared errors, added.
>
> Why the second one? Because it says which information is worth looking for. Without it, the student only gets to know the action. The authors tried that: it's worse on steps.
>
> But remember what squared error does. The student can't always know. In the first moment after a step, the ground could be stairs, or a stone. The teacher knows, and the student only sees a stumble. The best answer in the sense of the loss is the average. For a small correction of the foot, an average is acceptable. It's a careful movement for an uncertain situation.
>
> And who drives while the data is collected? The student. The teacher sits next to it and comments. Otherwise the student would only ever see the teacher's neat footsteps, and never its own mistakes.

**On screen:** both networks one above the other, with springs between the latent vectors and between the actions. Then the driving-school car: student at the wheel, teacher in the passenger seat.

```math
\mathcal L=\|\bar a_t(o_t,x_t)-a_t(o_t,h_t)\|^2+\|\bar l_t(o_t,x_t)-l_t(h_t)\|^2
```

**Source:** Eq. 1; Eq. 20 and Sec. S9 for the variant without the latent term. Data collection follows DAgger.

## 5. Memory as a convolution

> How does the student read its history? A hundred snapshots, one every fiftieth of a second. Two seconds. That goes through a temporal convolution. Small filters slide along the time axis, and layer by layer they look further apart.
>
> Why not a recurrent network, like the hand had? The convolution was several times faster to train, with similar results. And it has a fixed window, so you know exactly how far it can remember. Two seconds. What lies further back is gone.
>
> How much history do you need? They vary it. With a single snapshot, the robot is clearly worse at steps. The longer the memory, the higher the step it manages. And if you push it with fifty newtons from the side, the one with two seconds of memory drifts a third less.
>
> One more look inside. When a foot gets caught on the edge of a step, the robot lifts it higher the next time: from thirteen centimetres on flat ground to over twenty. Nobody programmed that reflex.

**On screen:** the history as an image: 100 columns, one row for each signal. Filters of size 5 with dilations 1, 2, 4. Then the foot trajectory before and after a snag: 12.9 → 22.5 cm.

**Source:** Table S5, Table S6 (speed against a GRU), Fig. 5B–D, pp. 5 and 12.

## 6. What the policy controls

> The output isn't joint angles this time. There's a simple clockwork that already knows how to walk on the spot. Each leg has a phase, that goes round like the hand of a clock. On the first half, the foot is on the ground. On the second, it swings up by twenty centimetres.
>
> The policy adjusts this clockwork. For each leg, how fast the clock runs. And three numbers: how far the foot should deviate from the standard path. Four legs, four numbers: sixteen.
>
> So if the policy outputs zero, the robot marches on the spot. That's a wonderful starting point for learning. It doesn't have to invent stepping. It only has to correct it.
>
> The learning rule is our old friend. A Gaussian over sixteen numbers, T R P O with a limit on the KL, and an advantage. The student is pure regression. For it there's no log probability, and no reward.

**On screen:** four clocks, one per leg, and the standard foot path as an arch. The policy's correction bends the arch over a step.

```math
r_{f_i}=F(\phi_i)+\Delta r_{f_i},\qquad \phi_{i,t}=(\phi_{i,0}+(f_0+f_i)\,t)\bmod 2\pi,\qquad a=(f_1..f_4,\Delta r_{f_1}..\Delta r_{f_4})\in\mathbb R^{16}
```

**Source:** Methods, p. 7. f₀ = 1.25 Hz, h = 0.2 m.

## 7. Terrain that's just right

> Now the ground. Hills, steps and stairs, generated from a few numbers: roughness, step width, step height. Which numbers do you train on?
>
> We've learned the principle from the cube. Neither too easy, nor too hard. Here it's made precise. For each terrain, estimate how often the robot gets across, that is: how often it's faster than twenty centimetres per second. If it's between fifty and ninety percent of the time, then this terrain is worth training on.
>
> And how do you find such terrains, while the policy keeps changing? With something that you know from localisation: a particle filter. Each particle is one terrain. Its weight is how often it falls in the useful band. Draw again in proportion to the weights. Let the parameters wander a little. Repeat.
>
> The cloud of terrains then follows the ability of the robot. It climbs from low steps to high ones. The state being tracked isn't a position. It's the edge of what the robot can do.

**On screen:** the plane of step width and height. A cloud of ten particles starts at the bottom, and is resampled along the band "50–90%" as the band moves up.

```math
w(c_T)\propto \Pr\big(\text{Tr}(c_T,\pi)\in[0.5,\,0.9]\big),\qquad \text{Tr}(c_T,\pi)=\mathbb E[\nu],\quad \nu=\mathbb 1(v_{\text{cmd}}>0.2\ \text{m/s})
```

**Source:** Eqs. 2–7, Algorithm S1, Table S3 (10 particles per terrain type).

## 8. Out into the open

> Then outside. Moss, mud, snow, rubble, a stream. No adaptation. On moss, it's more than twice as fast as the previous controller: forty-five against twenty centimetres per second. In mud, thirty-four against twenty. And it uses less energy per metre.
>
> They load ten kilograms on its back, almost a quarter of its own weight. That was never in training. It still climbs steps of thirteen centimetres. The old controller doesn't climb any with that load.
>
> And then the hard test: a robotics competition in an unfinished power plant. Two robots, four missions of an hour each, in the dark, with rubble and stairs. The number of falls because of the locomotion: zero.
>
> All of this with a simulator that only knows hard ground. Mud isn't in there. But mud feels like a foot that sinks and slips, and there were many reasons for that in training.

**On screen:** four terrains with two speed bars each. Then the competition as a plan: four paths, 4 × 60 min, "0 failures".

**Source:** Table 1, pp. 5–6 (DARPA Subterranean Challenge, Urban Circuit).

## 9. The limit of feeling

> The robot can't see. It has to touch a step before it knows about it. For a step of fifteen centimetres, that's fine. For a cliff, it's not. The authors say so themselves: this controller doesn't recognise a drop. And it walks carefully everywhere, because it always has to reckon with surprises.
>
> The same group later joined the two: seeing where possible, and feeling when the eyes are lying.
>
> The lesson is about learning in general. If a problem is too hard for reinforcement learning, first ask what you could give away for free in training. Solve that easier problem. And then turn what you gave away into a lesson.

**On screen:** the robot in front of a cliff edge, with the question mark at its foot. The three-stage pattern as a closing diagram: give away → solve → distil.

**Source:** Discussion, p. 6.

## Maths sheet

**M1. Teacher.** a ~ N(π_T(o, l̄), Σ), l̄ = enc(x) for privileged x. Trained with TRPO, γ = 0.995.

**M2. Student optimum.** a* = E[ā | history], l* = E[l̄ | history]: conditional means over what the history can't distinguish.

**M3. Desirability.** T_d = Pr(0.5 ≤ Tr ≤ 0.9). Estimated from N_traj trajectories per particle.

**M4. Particle filter as a curriculum.** Weights from M3, resample, then a random walk on the parameter grid with probability p_transition = 0.8. Replay old terrains with p = 0.05 against forgetting.

**M5. Receptive field.** One causal filter of size 5 with dilation d sees 4d + 1 steps. Strides multiply this in later layers. Check in code that the output really depends on step t − 99.

**M6. Domain of zero.** With a = 0 the foot targets are F(φ_i): stepping on the spot.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Teacher's extra input | terrain heights at 9 points on a 10 cm circle around each foot, contact states and forces, friction, disturbances | Methods p. 8, Table S4 |
| Teacher training | TRPO, γ 0.995, batch 80,000, 10,000 iterations | Table S7 |
| Student | TCN over N = 100 steps of 0.02 s; filters of size 5, dilations 1, 2, 4, stride-2 layers between; output layers copied from the teacher | Table S5 |
| Action | 4 frequencies + 12 foot offsets; IK; joint PD | Methods p. 7 |
| Rates | foot targets 50 Hz, joint loop 400 Hz | Fig. 4C, Sec. S2 |
| Reward | 0.05 r_lv + 0.05 r_av + 0.04 r_b + 0.01 r_fc + 0.02 r_bc + 0.025 r_s + 2e-5 r_τ | Sec. S4 |
| Speed cap | 0.6 m/s along the command | Eq. 12 |
| Particle filter | 10 particles per type, p_transition 0.8, 6 trajectories, 10 evaluations, replay 0.05 | Table S3 |
| Steps | width 0.1–0.5 m, height 0.05–0.3 m | Table S2 |
| Stairs | width 0.1–0.5 m, height 0.02–0.2 m | Table S2 |
| Hills | roughness 0–0.05 m, amplitude 0.2–3 m, friction N(0.7, 0.2); slippery: N(0.3, 0.1) | Table S2 |
| Actuators | learned network, as in the ANYmal script | Sec. S2 |

```python
# student (DAgger)
for it in range(N):
    roll out the STUDENT on terrains from the curriculum; store (o, h, x)
    with no_grad(): l_bar = teacher.enc(x); a_bar = teacher.head(o, l_bar)
    l = tcn(h);  a = head(o, l)                   # head initialised from the teacher
    adam.step(mse(a, a_bar) + mse(l, l_bar))

# terrain curriculum
for C in terrain_types:
    w = [mean(0.5 <= traversability(c, k) <= 0.9 for k in recent) for c in particles[C]]
    particles[C] = resample(particles[C], w)
    particles[C] = [random_neighbour(c) if rng.random() < 0.8 else c for c in particles[C]]
```

**Tests for the future code**
1. Zero action gives four foot paths with a swing height of 0.2 m.
2. The TCN is causal: changing step t doesn't affect outputs before t.
3. With h replaced by the privileged x, the student's loss goes to about zero.
4. Curriculum on a fake robot that crosses steps below H with probability σ(20(H − h)): the particles gather around h with 50–90%, and follow when H rises.
5. If all weights are zero, resampling falls back to a uniform draw.

**Start small.** A 2-D hopper on steps. The teacher sees the next height, the student only 50 steps of joint data. Plot success against step height for both, and for a student trained directly with PPO.

## Check yourself
1. Compare with RMA: what's distilled in each, and what stays frozen?
2. When is the average of the teacher's actions dangerous? Construct an example with an obstacle.
3. Why does the band go from 50 to 90%, and not from 90 to 100?
