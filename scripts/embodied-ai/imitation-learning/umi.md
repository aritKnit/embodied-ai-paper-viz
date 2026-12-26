# UMI: teach robots without a robot

**Paper:** Chi, Xu, Pan, Cousineau, Burchfiel, Feng, Tedrake, Song, RSS 2024, [arXiv:2402.10329](https://arxiv.org/abs/2402.10329)
**The question:** can you collect robot data in a café, with something you hold in your hand, and run the policy on any arm?
**By the end you can:** express actions as relative trajectories in SE(3), align sensors and motors in time, and judge which interface details matter.
**Assumed:** visual-inertial SLAM, SE(3), Diffusion Policy. **Built here:** embodiment-independent interfaces, latency matching. Watch the [Diffusion Policy](diffusion-policy.md) film first.

Lines starting with `>` are narration, spoken word for word.

## 1. The robot is in the way

> If you want to teach a robot in many kitchens, you have to carry it into many kitchens. An arm, a control box, a computer, cables. That's why almost all robot data comes from laboratories, and all laboratories look the same.
>
> So leave the robot at home. What does the policy need in the end? What the gripper sees. And how the gripper moves. For that, you need a gripper and a camera. The arm behind it is irrelevant.
>
> That's UMI. A gripper from the 3D printer, with a trigger, and an action camera on top. You take it in your hand, and do the task. In a café, at a fountain, anywhere. The parts cost seventy-three dollars, plus about three hundred for the camera.
>
> Then you screw the same gripper with the same camera onto a robot arm. The view is the same. The question is whether the rest is the same, too.

**On screen:** a heavy robot trolley at a flight of steps. Next to it, a hand with the UMI gripper. Then the gripper switches from the hand to the arm, and the camera image doesn't change.

**Source:** Secs. I, III.A. The gripper weighs 780 g.

## 2. Three gaps

> People have tried this before. It mostly worked for simple, slow movements. The paper names three gaps through which the information escapes.
>
> The first: the view. A camera on the wrist sees little. The object disappears from the picture as soon as you get close.
>
> The second: the movement. It has to be read off from the video. With ordinary methods, it's scaled wrongly, and blurred when you move quickly.
>
> The third is the one that's most often overlooked: time. When you collect, image and movement are simultaneous. On the robot, the image arrives late, and the arm moves even later. For slow tasks, that doesn't matter. When throwing, it does.
>
> We'll now close them one after the other. It's an engineering paper, in the best sense. And you'll find that a lot of it consists of things you know from visual odometry.

**On screen:** the chain "hand → data → policy → arm" with three leaks: "sees too little", "movement imprecise", "too late".

**Source:** Secs. I, III.

## 3. A fisheye and two mirrors

> The view: a fisheye lens with a hundred and fifty-five degrees. It sees the object, the fingers, and at the edge, still the entire table. The image isn't rectified. If you flattened it, the edges would be stretched, and the centre would be tiny. The network can cope with the curvature.
>
> But a single camera has no depth. So there are two small mirrors on the left and on the right in the field of view. Each one shows the scene from a different angle, as if there were two more cameras. That's stereo, for the price of two mirrors.
>
> One trap: in a mirror, everything is reversed. If you feed that in as it is, it hurts. You first have to flip the image regions back digitally.
>
> They measure the effect. With an ordinary view: fifty-five percent. With a fisheye: ninety. With flipped mirrors: a hundred.

**On screen:** the fisheye image with two mirror regions. Virtual cameras appear behind the mirrors. The regions are flipped. Bars: 55, 90, 85 (mirrors not flipped), 100.

**Source:** Sec. III.A HD2–HD3, Sec. V-A (20 trials each).

## 4. How did the hand move?

> The movement comes from SLAM. The camera also has an inertial sensor, and records its data in the video. Together, that gives the pose of the gripper, with real scale, even if the picture is blurred for a moment. They use an ORB-SLAM3 variant for it.
>
> One thing's done cleverly here. First, you film the surroundings once in peace and quiet, and make a map. All the demonstrations are then located in this map. That saves the initialisation for each episode. And if two hands are working, both are in the same map. So you know the position of one gripper relative to the other.
>
> The accuracy: six millimetres, and three and a half degrees. Between the two grippers, ten millimetres.
>
> Is that good enough? For the absolute position in the room, no. If you plug something in, six millimetres are too much. But look at what we actually need. Not where the gripper is in the café. Only how it moves from here.

**On screen:** the map as a point cloud. Two camera frustums in it, with a relative transform between them. The numbers 6.1 mm, 3.5°, 10.1 mm.

**Source:** Sec. III.A HD4, Fig. 12, App. D.

## 5. Actions relative to now

> That brings us to the most important decision: in which coordinates do we state the actions?
>
> Absolute, in the room: go to forty-one centimetres. But in the café, there's no agreed origin. And if the robot's base is moved, everything's wrong.
>
> As steps: always relative to the previous one. That needs no origin. But the errors add up. Sixteen steps, each with two millimetres of noise: at the end, that's about eight.
>
> UMI does a third thing. The whole chunk is relative to the pose now. Step one, step two, step sixteen, all measured from the same starting point. No origin needed, and nothing adds up.
>
> The measurement: absolute, twenty-five percent. Steps, eighty. Relative trajectory, a hundred. The same policy, the same data. Only a different matrix in front of it.

**On screen:** the same path in three descriptions: arrows from the room's corner; a chain of small arrows with growing ellipses; a fan of arrows from the gripper.

```math
\tilde T_{t_0+i}=T_{t_0}^{-1}\,T_{t_0+i}\in SE(3),\quad i=1..16;\qquad \text{chain error}\approx2\sqrt{16}=8\ \text{mm}
```

**Source:** Sec. III.B PD2.1, Sec. V-A (5/20, 16/20, 20/20). The noise calculation is ours and assumes independent errors.

## 6. Time, measured with a clock

> Now the third gap. On the robot, everything is late. The camera delivers the image after a while. The arm carries out the command after about a tenth of a second. The gripper after a hundred and twenty milliseconds.
>
> The solution has two halves. On the input side: line everything up with the slowest sensor. If the image is from a moment ago, then look up where the arm was at that moment. Interpolate. So the policy sees a consistent moment, even if it's in the past.
>
> On the output side: the policy delivers sixteen steps, with time stamps. By the time the calculation is finished, the first ones have already passed. Throw them away. And send each command earlier, by exactly the time the arm needs.
>
> How do you measure such delays? With a clock on a screen, as a QR code. Film it. The difference between the filmed time and the current time is the latency of the camera. That's all it takes.

**On screen:** a time axis with four tracks: image, joint angles, policy, arm. First crooked. Then everything is pulled onto the image's time stamp. Expired actions are crossed out, the rest is sent earlier.

```math
t_{\text{send}}(a_i)=t_{\text{obs}}+i\,\Delta t-\ell_{\text{exec}},\qquad \text{discard } a_i \text{ if } t_{\text{send}}(a_i)<t_{\text{now}}
```

**Source:** Sec. III.B PD1.1–1.2, Fig. 5, App. A.

## 7. The policy is the known one

> What learns from this data? Diffusion Policy, almost unchanged. It gets the image, and its own recent movement, also relative. It takes noise, and shapes it into a chunk. Sixteen denoising steps.
>
> Why does it matter here that it can express several options? Because many different people do the demonstrating, in many places. Nobody agreed on doing it the same way. An averaging policy would fail with precisely this data.
>
> One addition for two arms. Each gripper is told where the other one is, relative to itself. That's possible thanks to the shared map. Without this information, folding a jumper succeeds in thirty percent of cases. With it, in seventy.
>
> As with every diffusion policy, there's no probability of an action that you could use for reinforcement learning. This is a data paper. The learning rule stays as it was: predict the noise, squared error.

**On screen:** the block diagram from the Diffusion Policy film, with a new input stage: "relative pose", "other gripper". Then the two bars 30 and 70.

**Source:** Sec. III.B PD2.2–2.3, Sec. V-C, App. E.

## 8. Throwing, folding, and a fountain

> Throwing is the test for time. Grasp an object, and throw it into the right bin, up to where the arm can't reach. With the correction of the latency: eighty-seven percent. Without: fifty-seven. The gripper then simply opens a tenth of a second too late.
>
> Washing up: seven steps in a row, turning on the tap, taking the plate, wiping with the sponge. Seventy percent.
>
> And then the real test. Three people collect fourteen hundred demonstrations in thirty places. Twelve hours of work. Then the robot is put in front of a café and at a fountain, places that it's never seen. Seventy-two percent. With cups it doesn't know, seventy-five.
>
> A policy with data from the laboratory only: zero. The same network. So it wasn't the model that couldn't generalise. It was the data that contained nothing to generalise from.

**On screen:** the throw with and without latency correction. A map with 30 points and two stars. The bars 0 and 71.7.

**Source:** Secs. V-B, V-D, VI (43/60; 15/20 unseen cups).

## 9. What the hand can't know

> There are limits. A person moves in ways that some arms can't. That only shows up afterwards, when you check the recordings against the robot's kinematics and throw some away. SLAM fails in front of white walls. And the hand feels forces that aren't recorded anywhere.
>
> And of course it's slower than a bare hand. About half as fast. But three times as fast as controlling a robot with a space mouse. And you can take it into any kitchen.
>
> The lesson I take away: the interface is part of the learning algorithm. Whether you write absolute or relative, whether a mirror is flipped, whether a tenth of a second is missing. Each of these decides more than another million parameters.

**On screen:** the ablations of the paper as one ranking: representation 25 → 100, view 55 → 100, latency 57.5 → 87.5, relation of the grippers 30 → 70.

**Source:** Secs. VII, VIII, Fig. 11.

## Maths sheet

**M1. Relative trajectory.** T̃_i = T_0⁻¹T_i. If the whole scene moves by a rigid G, then (GT_0)⁻¹(GT_i) = T̃_i. Invariant.

**M2. Execution.** T_target = T_now(robot)·T̃_i, with T_now at the time of the observation, not at the time of sending.

**M3. Rotations.** Store them as the first two columns of R (6 numbers), and restore with Gram–Schmidt. This representation is continuous.

**M4. Delta drift.** e_n = Σε_i: standard deviation σ√n for independent noise, but n·b for a bias b.

**M5. Mirror as a camera.** A mirror plane (n, d) maps the camera centre c to c − 2(nᵀc − d)n. The image is reversed, hence the flip.

**M6. Sync by interpolation.** Position linear, rotation with slerp, at t_obs = t_received − ℓ_camera.

**M7. Policy.** Diffusion, no tractable log π; see the Diffusion Policy script.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Image | 224 × 224, fisheye, not rectified, mirrors flipped | App. E |
| Encoder | CLIP ViT-B/16 (cup, dishes), ResNet-34 (throwing, folding), ViT-L/14 (many places) | Table A1 |
| Diffusion | 50 training steps, 16 DDIM steps | App. E |
| Learning rate | 3e-4; 3e-5 for the CLIP encoder | Table A1 |
| Policy rate | 10 Hz (20 Hz for throwing) | Table A1 |
| Observations | 2 steps (1 for many places) | Table A1 |
| Latencies | example: arm 100 ms, gripper 120 ms | Fig. 5 |
| Demonstrations | cup 305, throwing 280, folding 250, dishes 258, many places about 1,400 | Secs. V, VI |
| Chunk length and number of executed steps | **not in our extraction**. We use 16 here as an example | n/a |

```python
def make_sample(ep, t, H=16):
    T0 = ep.T[t]
    act = [inv(T0) @ ep.T[t+i] for i in range(1, H+1)]
    obs = dict(img=flip_mirrors(ep.img[t]), prev=inv(T0) @ ep.T[t-1], width=ep.w[t],
               other=inv(T0) @ ep.T_other[t])
    return obs, act

# on the robot
t_obs = cam.t_received - lat.camera
T0 = interp_pose(robot.log, t_obs)
chunk = policy(obs_at(t_obs))
for i, A in enumerate(chunk, 1):
    t_exec = t_obs + i*dt
    if t_exec - lat.arm > now(): schedule(robot, T0 @ A, at=t_exec - lat.arm)
```

**Tests for the future code**
1. Move all poses of an episode by a random G: the samples are identical.
2. Round trip T0 @ (inv(T0) @ T) = T to within 1e-6.
3. Simulated arm with a dead time of 100 ms: the peak of the cross-correlation between target and actual lies at 0 after compensation.
4. Flipping mirrors twice returns the original image.
5. Compare the drift of delta chain and relative trajectory with 2 mm of noise: about 8 mm against 2 mm at step 16.

**Start small.** Without hardware: take the Push-T data, express it in three ways (absolute, delta, relative), and evaluate with a shifted table.

## Check yourself
1. Why does relative proprioception also help when the robot's base is moved, and what information is lost with it?
2. The camera has 80 ms of latency and you ignore it. Which tasks notice?
3. Which data would you additionally record, to be able to teach plugging in a connector?
