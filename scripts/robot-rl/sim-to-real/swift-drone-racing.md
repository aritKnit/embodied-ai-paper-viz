# Swift: beating the champions by measuring what's left over

**Paper:** Kaufmann, Bauersfeld, Loquercio, Müller, Koltun, Scaramuzza, Nature 620, 2023, [doi:10.1038/s41586-023-06419-4](https://doi.org/10.1038/s41586-023-06419-4)
**The question:** at the limit of physics there's no margin for caution. How do you close the last bit of the reality gap?
**By the end you can:** combine a first-principles simulator with residuals learned from 50 seconds of flight, and derive the progress reward.
**Assumed:** quadrotor dynamics, visual-inertial odometry, Kalman filters, PPO. **Built here:** residual models, perception-aware rewards. Watch [ANYmal](anymal-hwangbo.md) and [PPO](../rl-algorithms/ppo.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Seven gates

> A hall, thirty metres on each side. Seven square gates. The drone has to fly through them in order, for three laps, as fast as possible. A race takes place next to it at the same time: another drone, flown by a human world champion with video goggles.
>
> The pilots are extraordinary. They've been training for years. They feel the limit of the motors, and they fly with only a few centimetres to spare.
>
> The machine has its own camera, and a computer of the size of a credit card. Everything runs on board. No external tracking system that tells it where it is.
>
> And that's the hard version of the problem. Drones that fly perfectly with external cameras have existed for a long time. When the drone has to see for itself, at the limit, it all becomes uncertain. The image blurs, and the position estimate drifts.

**On screen:** the track from above, 75 m a lap. Two trajectories, one blue (human) and one green. Inset: what the on-board camera sees.

**Source:** Results; Fig. 1. The volume is 30 × 30 × 8 m.

## 2. The classical plan, and why it breaks

> The classical approach has two parts. First, compute the fastest trajectory that the physics allows. That's an optimisation, you do it in advance. Then a controller follows this trajectory as precisely as possible.
>
> On paper, that's optimal. And that's the trouble. The fastest trajectory uses the full thrust, everywhere. So there's nothing left for corrections. If a gust pushes the drone off, it would have to accelerate harder to get back. It's already at the maximum.
>
> In the paper's simulations, that method is excellent as long as the model is right. Add realistic aerodynamics, or a noisy position estimate, and it doesn't complete a single lap.
>
> A path is an answer to the question: what do I do if everything goes to plan? In a race, nothing does. We need an answer for each state. A policy.

**On screen:** the time-optimal line with a thrust gauge stuck at 100%. A disturbance; the gauge can't go further; the drone hits the gate. Next to it: a field of arrows that lead to the gate from everywhere.

**Source:** Methods, "Simulation results"; Extended Data Table 1. The baselines are a time-optimal trajectory with MPC, zero-shot, and domain randomisation.

## 3. The policy and its reward

> So learn a policy, in simulation. Its input is thirty-one numbers. Position, velocity and orientation: fifteen. Where are the four corners of the next gate, relative to me: twelve. And the last command: four.
>
> The output is four numbers. Total thrust, and three turning rates. The same that a human pilot controls with two sticks. A fast inner loop on the flight controller does the rest.
>
> The network is tiny. Two layers of a hundred and twenty-eight units. It answers in eight milliseconds.
>
> The reward: the distance to the next gate before, minus the distance after. We know this pattern from the hand. The sum telescopes: you get paid for the distance covered, and only once. And because later rewards are discounted, sooner is better. So nobody has to write down "fast". Speed follows from the discount.

**On screen:** the 31 inputs in three groups, the 4 outputs as two joysticks. Then the shrinking distance to the gate, step by step, and the sum.

```math
r^{\text{prog}}_t=\lambda_1\big(d^{\text{gate}}_{t-1}-d^{\text{gate}}_t\big),\qquad r_t=r^{\text{prog}}_t+r^{\text{perc}}_t+r^{\text{cmd}}_t-r^{\text{crash}}_t
```

**Source:** Methods, Eqs. 7–8. The remark on discounting is ours.

## 4. Looking where it matters

> There's a second term in the reward, and it's the clever one. It pays for keeping the next gate in the centre of the image.
>
> Why? The camera is fixed to the drone. If you turn away to fly a tighter curve, you no longer see the gate. But the gate is what the drone uses to correct its position. The flight itself decides how well you know where you are.
>
> In estimation theory, you'd call this active perception. The controller influences the information that it gets. Usually, state estimation and control are separate boxes. Here, one term in the reward connects them.
>
> The formula is flat in the middle. An angle error of a few degrees costs practically nothing. With the fourth power, it drops steeply only near the edge of the image. So: look roughly over there, but fly as you like.

**On screen:** the camera cone with the gate inside it. The curve exp(λ₃δ⁴) with a negative λ₃: flat, then falling. Two flights: one looks away and drifts, the other keeps the gate in view.

```math
r^{\text{perc}}_t=\lambda_2\exp\big(\lambda_3\,\delta_{\text{cam}}^4\big),\qquad \delta_{\text{cam}}=\angle(\text{camera axis},\ \text{gate centre})
```

**Source:** Eq. 8. The values of λ are in Extended Data Table 1a, which wasn't in the copy we could read.

## 5. How the drone knows where it is

> On the drone itself, two sources come together. A tracking camera delivers position and velocity, a hundred times a second. It's smooth, but it drifts. After a few laps, it's off.
>
> Next to it, a small neural network looks for the corners of the gates in the image. It takes forty milliseconds. You know where the gates are on the map. So four corners in the image give you your own position. That's noisy, but it doesn't drift.
>
> A Kalman filter puts the two together. Its state isn't the drone's position, it's the drift. The error of the first source. That changes slowly, so the filter can average over many gate sightings.
>
> If you've worked with visual odometry, you'll recognise it. It's a loop closure with a very small map. Seven gates.

**On screen:** the VIO path that slowly bends away from the truth; gate sightings as spots with ellipses; the filtered drift as a slow curve that's subtracted.

```math
x=[p_d,\,v_d]\in\mathbb R^6,\qquad \hat p=p_{\text{VIO}}-p_d
```

**Source:** Methods, "Gate detection", "VIO drift estimation", Eqs. 12–14. The sign convention is ours. The loop-closure comparison is ours too.

## 6. Fifty seconds of truth

> Now the actual contribution. The policy, trained in simulation, flies in reality, but not at the limit. The air behaves differently at high speed, and the position estimate has its own peculiar errors.
>
> Domain randomisation would be the obvious answer. Make everything uncertain. But we know its price: caution. A careful drone loses.
>
> So they do what the ANYmal team did with the motors. They measure. Fly three times in the real hall, about fifty seconds in total, while a precise external system records the truth. Then compare: what did the simulator predict, and what happened? They don't learn the whole physics. They only learn the difference.
>
> For the forces, they use nearest neighbours. In this state, with this command, the acceleration was off by so much in the five most similar cases. Take the average. For the position estimate, they use Gaussian processes. That gives not only a mean error, but also a spread, and you can draw different plausible errors from it.

**On screen:** predicted and true trajectory, and the difference as small arrows. Then two boxes: k-NN with five neighbours lighting up, and a GP with its uncertainty band and three samples.

```math
\dot v=\underbrace{f_{\text{sim}}(s,c)}_{\text{known}}+\underbrace{\tfrac15\sum_{i\in NN_5(s,c)}a^{\text{res}}_i}_{\text{measured}},\qquad o=o_{\text{true}}+\varepsilon,\ \ \varepsilon\sim GP
```

**Source:** Methods, "Residual model identification", Eqs. 10–11: 800–1,000 samples, k = 5, nine one-dimensional GPs.

## 7. Then fine-tune

> The residuals go into the simulator. Then the policy trains on, for a fifth of the original time. Only the weights of the policy change, and the simulator is now a bit more like this hall, with this drone.
>
> The entire training is modest. PPO, with a hundred drones in parallel, a hundred million steps, fifty minutes on one good desktop computer. The policy is a Gaussian over four numbers, and during the race it flies the mean.
>
> How often do you have to repeat it? They tried a second round: fly, measure, fine-tune. The lap time changed by two hundredths of a second. So once is enough.
>
> That says something about where the reality gap lies. It isn't infinitely complicated. With fifty seconds of data, you can measure most of it, if you already have the rest of the physics.

**On screen:** the loop: train (1e8) → fly 50 s → fit residuals → fine-tune (2e7) → race. A dashed second loop, with "±0.02 s".

**Source:** Methods, "Training details", Extended Data Fig. 2.

## 8. The race

> Three champions, a week of training each on this track. Then head-to-head races. Five out of nine against the first, four of seven against the second, six of nine against the third. Fifteen wins out of twenty-five. And the fastest race of all was flown by the machine, by half a second.
>
> Where does it win? Partly at the start. It reacts about a hundred and twenty milliseconds earlier. And in general: from the image to the command, it takes forty milliseconds, and a human two hundred and twenty. At fifteen metres per second, that's sixty centimetres against more than three metres of flight.
>
> But it's a close result. The ten defeats: four times a collision with the opponent, four times with a gate, and twice it was simply slower. The drone doesn't see the other one. It doesn't know that it's in a race at all.

**On screen:** the scoreboard 5:4, 4:3, 6:3. Two reaction distances on the track: 0.6 m and 3.3 m. Then the ten defeats as a small bar chart: 4, 4, 2.

**Source:** Fig. 3, Results, Discussion. The distances assume 15 m/s, our round number for a 75 m lap.

## 9. What wasn't solved

> What it can't do says a lot as well. The pilots crash, and fly on, if the drone still holds together. Swift was never trained for that. If somebody switches on a bright light in the hall, the gate detector fails, because it knows only this appearance. For another track, you'd have to train again. A human flies it a few times.
>
> So it's superhuman in a very narrow sense. In one hall, with known gates, in the same light.
>
> The method is what stays. Look at the row of solutions in this cluster. Randomise if you don't know. Learn a component if you know which one is wrong. And if almost everything is right, measure what's left over, and add it.

**On screen:** three columns as a summary: randomise (hand), replace a component (ANYmal), learn the remainder (Swift), sorted by "how good is my model already?".

**Source:** Discussion. The three-way summary is ours.

## Maths sheet

**M1. Progress reward.** Σ(d_{t−1} − d_t) = d₀ − d_T within one gate segment. When the gate is passed, d jumps to the next gate: reset d_{t−1} there, or you get a large false penalty.

**M2. Rotation input.** The attitude as a 3 × 3 matrix (9 numbers), without the jumps of Euler angles or the double cover of quaternions. 3 + 3 + 9 = 15.

**M3. Drift filter.** Constant-velocity model: p_d ← p_d + v_d·dt, with noise σ_pos = 0.05, σ_vel = 0.1. Measurement: p_VIO − p_gate, with covariance from 20 perturbed corner samples.

**M4. k-NN residual.** a_res = mean of the five nearest neighbours in (state, command). Standardise the features before computing distances.

**M5. GP residual.** One GP per observation dimension, with a mixture of RBF kernels, fitted by marginal likelihood. Draw a complete function at the start of an episode, not independent noise at each step, because the real errors are correlated in time.

**M6. Policy.** Gaussian over (thrust, 3 body rates), PPO, log π exact.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Drone | 870 g, about 35 N, thrust-to-weight 4.1 | Methods |
| Computer | Jetson TX2; VIO from a RealSense T265 at 100 Hz | Methods |
| Gate detector | 6-level U-Net, input 384 × 384, 40 ms | Methods |
| Policy, value | MLP 128, 128, LeakyReLU 0.2; 8 ms per inference | Methods |
| Observation | 15 state + 12 gate corners + 4 last action = 31; the value network gets extra information | Methods |
| Training | PPO, 100 agents, 1,500 steps per episode, 1e8 steps, Adam 3e-4 | Methods |
| Fine-tuning | 2e7 steps | Methods |
| Crash | −5 and end of the episode | Methods |
| Residual data | 3 flights, about 50 s, 800–1,000 samples | Methods |
| λ₁–λ₅, γ, clip | in Extended Data Table 1a, **not in our copy** | check before coding |

```python
# simulator step with residuals
a = f_sim(s, c) + knn(standardise(cat(s, c)), k=5)
s = integrate(s, a, dt)
o = s_true_obs(s) + gp_draw(t)                    # one function drawn per episode

r = l1*(d_prev - d) + l2*exp(l3*delta_cam**4) + l4*norm(omega_cmd) + l5*norm(c - c_prev)**2 \
    - 5.0*crashed                                  # l3, l4, l5 negative
```

**Tests for the future code**
1. Hover: with thrust = g and zero rates, the simulated position stays constant without residuals.
2. Residual fit on simulator data with a known added drag: k-NN must recover it to within 10% inside the data.
3. Outside the data, look at the k-NN's distance to the nearest neighbour. Large values mean that you're extrapolating.
4. No reward jump when a gate is passed.
5. Drift filter with a synthetic constant drift of 0.5 m: it converges, and the covariance shrinks.

**Start small.** A planar quadrotor and two gates. "Reality" is the same simulator with quadratic drag. Compare: no adaptation, randomised drag, learned residual. Record the lap times.

## Check yourself
1. Why learn the difference to the simulator, and not the full acceleration, with 1,000 samples?
2. What would happen if you added independent white noise instead of a GP draw to the observation?
3. How would you give the policy the opponent, and which part of the pipeline would become the bottleneck?
