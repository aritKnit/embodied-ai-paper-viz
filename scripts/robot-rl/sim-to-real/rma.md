# RMA: feeling the ground through your own mistakes

**Paper:** Kumar, Fu, Pathak, Malik, RSS 2021, [arXiv:2107.04034](https://arxiv.org/abs/2107.04034)
**The question:** a robot can't measure friction or payload. How can it adapt to them in under a second?
**By the end you can:** explain why estimating the true physics is the wrong target, and trace information through the two-rate loop.
**Assumed:** state estimation, PD control, neural networks. **Built here:** privileged training, extrinsics, on-policy regression.

Lines starting with `>` are narration, spoken word for word.

## 1. Same command, different world

> A small quadruped is walking. The controller sends a target angle to a knee joint. The knee moves. All is well.
>
> Now put a heavy bag on its back. Or pour oil on the floor. The controller sends the same command, and something different happens. The leg sags, or the foot slides.
>
> The robot in this paper is a Unitree A1. It has joint encoders, a body orientation estimate, and contact switches in the feet. It has no camera in the loop, no friction sensor, and no scale. The thing that changed is precisely the thing it can't measure.
>
> If you've worked on state estimation, this is familiar. There's a hidden variable, and we only see its consequences. What would you try first?

**On screen:** two copies of the robot get the same joint command. On the left, normal ground. On the right, oil. The trajectories start together and separate. The visible sensors are listed, with friction and payload greyed out as "not measured".

**Source:** Sec. IV-A.

## 2. First attempt: be ready for everything

> Attempt one. Train a single policy in simulation across many worlds, with random friction, payload, and motor strength. Don't tell the policy which world it's in. It must find behaviour that survives all of them.
>
> This is domain randomisation, and it does work, up to a point. But think about what we've asked for. One reaction, for ice and for rubber. The policy has to compromise. It tends to become cautious everywhere, because somewhere, caution was needed.
>
> In the paper's simulated tests, this robust policy succeeds sixty-two point four percent of the time. So hiding the world from the policy costs something. The policy should know where it is.

**On screen:** gait bars for ice and rubber, each with its own optimum. A single slider is forced to sit between them, good for neither.

**Source:** Table II, "Robust" row.

## 3. Second attempt: identify the physics

> Attempt two. Estimate the physics. Watch the recent motion, regress the friction, the mass and the motor strength, and give those numbers to the policy. This is system identification, and it sounds clearly right.
>
> It scores fifty-six point five. Worse than not knowing.
>
> The paper says that estimating these numbers explicitly is difficult, and also unnecessary. Here's a toy version that shows how both can be true. One mass, pushed by one motor. The acceleration is the motor strength, times the command, divided by the mass. Now double the strength and double the mass. The acceleration is identical. Every trajectory is identical. No estimator, however clever, can separate those two worlds from motion alone.
>
> But look closer. Does the controller need to separate them? If the two worlds respond identically to every command, then the right command is identical as well. All we need is the ratio.
>
> So we were asking a question that is both unanswerable and unnecessary. Don't estimate the physics. Estimate what the physics does to your control.

**On screen:** a = k·u/m. Two blocks, (k, m) = (1, 1) and (2, 2), slide in perfect lockstep under the same input. In the (m, k) plane, the line of constant k/m glows: every point on it is the same world to the controller.

**Source:** Table II, "SysID" row; motivation Sec. III. The one-mass example is ours.

## 4. Phase one: cheat in simulation

> How do we find that useful quantity without designing it by hand? Let the policy learn it.
>
> In simulation, we know everything. Collect the hidden facts into a vector, e: payload and where it sits, the strength of twelve motors, friction, local terrain height. Seventeen numbers. Pass it through a small encoder that squeezes it to eight. The paper calls these eight numbers the extrinsics, z.
>
> The policy receives z, along with its own state and its previous action, and outputs twelve target joint positions. Encoder and policy are trained together, by reinforcement learning. Nobody tells z what to mean. It keeps whatever helps the robot earn reward, and it's free to merge anything that doesn't need to be separate, like our mass and motor strength.
>
> The reward asks for forward speed, capped at zero point three five metres per second, and subtracts penalties for energy, impact, slipping, and jerky motion. There's a trap here. With the full penalties from the start, the robot learns that the cheapest thing to do is stand still. So the penalties begin small, and grow on a schedule.
>
> Training takes one point two billion simulated steps, about a day on one desktop GPU. If each step is one tick of a hundred-hertz policy, that's roughly a hundred and thirty-nine days of walking.
>
> There's one problem. On the real robot, nobody can give us e. So we have no z.

**On screen:** 17 sliders feed the encoder μ and come out as 8 bars. The bars feed policy π, which drives the legs. Then the simulator is unplugged: the 17 sliders go dark, the 8 bars vanish, and the robot stumbles.

**Source:** Secs. III-A, IV-A, IV-B; curriculum Sec. III-A and Supp. S1. The 139-day conversion is ours: the paper gives a 100 Hz policy but also a 0.025 s simulation step, so treat it as an order of magnitude.

## 5. Phase two: read the world from your own errors

> What does the robot have? Its own recent history: what it commanded, and what actually happened.
>
> Think about how a joint is driven. The torque is a gain times the position error, minus a damping term. On the hardware, the gain is fifty-five. So if a knee is a tenth of a radian from its target, that's five and a half newton-metres before damping. If the leg now moves less than usual, something is resisting. If it moves more, something gave way.
>
> The gap between expected and actual motion is a measurement of the world. The robot is its own probe.
>
> So train a second network, the adaptation module. It takes the last fifty steps of states and actions, half a second of experience, and predicts z. In simulation we know the true z, so this is plain regression with squared error. No reward, and no exploration.
>
> If you like filters, think of it as a learned observer over a sliding window. A Kalman filter would need a model of how friction affects motion. Here, the simulator supplies examples instead.

**On screen:** a 50-column strip of commanded against actual joint angles, with the gap shaded. The strip slides through a 1-D convolution and becomes 8 bars, which settle onto the true z bars drawn as outlines.

**Source:** Secs. III-B, IV-A, IV-B.

## 6. The data has to include the stumbles

> Where should the training histories come from? The natural choice is to let the good policy walk with the true z, and record it.
>
> That would fail. Those recordings contain only good walking. But early on, the adaptation module's guesses are poor, so the robot will wobble, and enter states no expert recording contains. The module would be least reliable exactly when it's needed most.
>
> So they let the module drive. Use its own imperfect estimate, collect whatever happens, label it with the true z from the simulator, and train on that. Then repeat. Its mistakes generate the very data needed to correct them. If you've met the DAgger algorithm, this is the same idea.

**On screen:** a narrow tube of expert states. The learner's path drifts out of it into unlabelled space. Then new labelled points appear along the drifted path, and the tube widens to contain it.

**Source:** Sec. III-B.

## 7. Two clocks

> Now deployment, and this part is worth stealing for other systems.
>
> The policy runs at a hundred hertz. The adaptation module is heavier, and runs at ten. They're not synchronised. The policy simply reads the most recent z available, and never waits.
>
> Is it safe to use an old estimate? Count it. A new z arrives every hundred milliseconds, so the policy may reuse the same one for ten steps. But it still receives fresh joint states at every one of those steps. Fast feedback handles balance. The slow estimate describes the surface and the load, which usually don't change every ten milliseconds.
>
> So put the latency where the signal is slow. You'll recognise this split if you've ever run a heavy estimator next to a fast controller. And everything here runs on the robot's own computer.

**On screen:** two timelines. π ticks every 10 ms, φ every 100 ms. Each φ tick releases a z value that is held flat across ten π ticks. A slip event lands between φ ticks, and its effect on ẑ appears only at later ones.

**Source:** Sec. III-C, Fig. 2.

## 8. Does it work?

> In simulation, the adaptive policy succeeds seventy-three point five percent of the time. The expert, which is handed the true z, gets seventy-six point two. So estimating z from history costs less than three points. The robust policy was at sixty-two point four. Remove the adaptation module, and it falls to fifty-two point one.
>
> On the real robot, my favourite test is the oil. They pour it on a plastic sheet, and wrap the feet in plastic. As the robot starts to slip, two components of the estimated z shift. The gait is disturbed, then recovers its rhythm. It succeeds in ninety percent of trials.
>
> It also carried twelve kilograms, about its own weight, although training stopped at six. Outdoors, it walked through sand, mud and tall vegetation without a failure. On stairs, going down a hiking trail, it managed seventy percent. It had never seen stairs in simulation.

**On screen:** bars: 52.1, 56.5, 62.4, 73.5, 76.2. Then the oil test, with foot slip above and two ẑ traces below on a shared time axis.

**Source:** Table II, Secs. V-A, V-B, V-D, Fig. 4. The hardware comparisons use only 2–5 trials per method, so read them as strong demonstrations rather than tight statistics. The ẑ traces must be redrawn as a labelled sketch, since we don't have the raw data.

## 9. The limit of feeling

> The method has a clear boundary. The robot learns about the ground by stepping on it. The evidence arrives after the contact. For a slippery floor, that's fine: slip a little, then adapt. For a missing stair, the first piece of evidence may be the fall.
>
> The authors say it plainly. Reliable walking will also need vision, so that the robot can know before it steps.
>
> Two ideas are worth carrying away. Train with information you won't have later, then learn to reconstruct it from what you will have. And when a quantity can't be identified, check whether you needed it, or only its effect.

**On screen:** the footstep timeline: contact, then evidence, then adaptation. A camera cone reaches ahead of the foot as the closing image.

**Source:** Sec. VI.

## Check yourself
1. In the one-mass example, add viscous friction: m·a = k·u − c·v. Which combinations of (k, m, c) can motion reveal?
2. You double the history from 50 to 100 steps. What improves, and what gets worse just after the robot steps onto ice?
3. Where would a two-rate split like this fit in a visual SLAM and control stack? Which quantity plays the role of z?
