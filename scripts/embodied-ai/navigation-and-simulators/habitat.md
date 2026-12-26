# Habitat: ten thousand glances per second

**Paper:** Savva et al. (Facebook AI Research and others), ICCV 2019, [arXiv:1904.01201](https://arxiv.org/abs/1904.01201)
**The question:** if a simulator is fast enough, does learning beat classical mapping at finding the way?
**By the end you can:** define PointGoal navigation and its score SPL, compute what speed buys, and read a comparison between learning and SLAM critically.
**Assumed:** visual SLAM, PPO. **Built here:** SPL, geodesic reward, throughput as a research variable. Watch [AI2-THOR](ai2-thor.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. An old argument

> How does a robot find its way through a flat it doesn't know? There are two schools.
>
> The first one builds a map. Track points from image to image, compute where the camera is, enter the walls. Then plan the path. That's SLAM, forty years of geometry. You know the parts.
>
> The second one builds nothing. A network sees the picture, and says "left". How it knows that is its own business. It's learned it, by trying.
>
> Whenever the two were compared, geometry won. Clearly. So is the matter closed? The authors look more closely, and notice something. The learning agents had been trained for five million steps. Not because that was enough. But because the simulators were so slow that nobody had the patience for more.
>
> So perhaps it wasn't a comparison between two ideas at all. Perhaps it was a comparison between an idea and somebody else's rendering speed.

**On screen:** left, a map that grows point by point. Right, a black box with arrows. A referee holds up a sign: "5 million steps". Behind them, a progress bar that stops at a fifteenth.

**Source:** Sec. 1 (earlier comparisons at about 5M steps; here 15 times as many).

## 2. A building made of photos

> The houses in the last video were built by artists. These here are real. Somebody walked through a real building with a special camera, and turned the shots into a surface with photos on it. Matterport and Gibson are two such collections.
>
> What do you gain? Real clutter, real light, real floor plans. What do you lose? Nothing in it moves. The fridge is a picture of a fridge. You can walk past it, but not open it.
>
> And that has a second effect. If nothing moves, then nothing has to be simulated. No physics, no states. A step means: move the camera, draw the picture. A graphics card can do that at a breathtaking speed.
>
> So here's the trade. AI2-THOR has things that react. Habitat has things that are real, and fast. Neither's better. They ask different questions.

**On screen:** a scan of a real flat, turning slowly. A hand tries to open the fridge, and touches wallpaper. A speedometer next to it jumps.

**Source:** Secs. 2, 3.

## 3. The arithmetic of patience

> How fast? A single process manages about four thousand images a second. Five processes on one graphics card: more than ten thousand.
>
> Let's work out what that means. Earlier simulators ran at about a hundred images per second. You want seventy-five million steps. At a hundred: eight and a half days, and that's only the images. At ten thousand: two hours.
>
> The difference isn't convenience. With eight days per attempt, you try out one idea a week. You choose the safe one. With two hours, you try ten in a day, and one of them may be stupid.
>
> But remember the last video. Rendering is only one part. Their whole training of a depth agent took four hundred and seventy-five hours on graphics cards. That's far more than two. Once the drawing's fast, the network is the slow one.

**On screen:** two calendars. On one, eight and a half days are crossed out, on the other, two hours. Then the bar of the whole training, with the rendering as a thin sliver.

```math
\frac{75\cdot10^6}{100\ /\text{s}}\approx8.7\ \text{days},\qquad \frac{75\cdot10^6}{10^4\ /\text{s}}\approx2.1\ \text{h}
```

**Source:** Table 1 (4,093 and 10,592 images per second, 128 × 128, colour only); GPU hours: Sec. 4. The two durations are our arithmetic.

## 4. A task that you can state in one line

> Now the task. It's called PointGoal. "Go to the point five metres ahead and three to the left." The agent starts somewhere in an unknown building. It has a camera, and it has something like a perfect compass with GPS: at every moment, it knows where the goal is, relative to itself.
>
> Four actions. Forward by twenty-five centimetres. Ten degrees left, ten degrees right. And stop.
>
> Stop is the hardest. The agent has to say itself: I'm here. Within twenty centimetres. If it doesn't say it, or says it in the wrong place, it's a failure. Otherwise it could wander around at random, and call it a success if it happened to pass by.
>
> With a perfect compass, you might think: then just walk straight there. They thought of that. Episodes in which the straight line is nearly the shortest path were sorted out. Between you and the goal, there's a wall. The compass says where. It doesn't say how.

**On screen:** a floor plan from above. An arrow points through the wall, the real way goes around it. Four buttons, the fourth one glows red: "stop".

**Source:** Sec. 4 (success within 0.2 m, at most 500 actions; rejection of episodes with a ratio of geodesic to Euclidean distance under 1.1).

## 5. A score that can't be fooled

> How do you grade that? The share of successes? Then an agent that searches the whole building first gets full marks. The length of the path? Then the one that stops immediately wins.
>
> So multiply. Success, one or zero. Times the shortest possible path, divided by the one that was taken. The name is S P L: success weighted by path length.
>
> An example. The shortest path is ten metres. You needed twelve and a half, and arrived: zero point eight. You needed twenty: zero point five. You needed ten, and stopped a metre too early: zero.
>
> A useful feature: you can never get more than one, and you can only reach it by being perfect. And a snag: average S P L of zero point five can mean two things. Always arrived, with twice the path. Or arrived perfectly every other time. So always look at both numbers, success and S P L.

**On screen:** three paths in the same floor plan with the values 0.8, 0.5 and 0. Then two agents with the same average, and completely different behaviour.

```math
\text{SPL}=\frac1N\sum_{i=1}^{N}S_i\,\frac{\ell_i}{\max(p_i,\ell_i)}:\qquad \tfrac{10}{12.5}=0.8,\quad \tfrac{10}{20}=0.5,\quad 0
```

**Source:** Sec. 4 (definition after Anderson et al. 2018). The example paths are ours.

## 6. The policy and its reward

> The learner is what we sketched last time. A small network with three convolutions looks at the image. A recurrent layer, a G R U, remembers. At the end, four probabilities, one per action. Trained with P P O, exactly as in the first cluster.
>
> The reward's worth a look. Ten points at the end for arriving. On the way, every step gives you as many points as you've come closer. Not as the crow flies, but along the path that you could actually walk. And a hundredth of a point off for each step, so that it doesn't dawdle.
>
> Why does this shaping not harm? Add up the distances. Ten minus nine, nine minus eight, everything in between cancels out. What's left is the start minus the end. So it doesn't matter how you wander, detours give nothing. That's potential-based shaping. It points the way without moving the goal.

**On screen:** the block diagram image → convolutions → memory → four bars. Then the sum of the distances as a telescope that folds up.

```math
r_t=\begin{cases}s+d_{t-1}-d_t+\lambda&\text{goal reached}\\ d_{t-1}-d_t+\lambda&\text{otherwise}\end{cases},\qquad s=10,\ \lambda=-0.01,\qquad \sum_t(d_{t-1}-d_t)=d_0-d_T
```

**Source:** Sec. 4 (values), App. E (PPO: learning rate 2.5e-4, clip 0.1, 128 steps). For γ < 1, the telescope only holds approximately.

## 7. Who wins?

> Seventy-five million steps later. The buildings in the test are ones that nobody's ever seen.
>
> The classical map builder reaches an S P L of zero point five one. The learner with a colour camera: zero point four six. A bit less. The learner with a depth camera: zero point seven nine. Clearly more.
>
> And now the curve. At ten million steps, depth and map were level. At five million, where the earlier papers stopped, the map was still ahead. Both sides had been right, about different points on the same curve.
>
> Two surprises on top. Colour and depth together are worse than depth alone. More information, worse result. Colour invites you to learn the wallpaper by heart. And a blind agent, that sees nothing at all and only has its compass, manages zero point four two. It feels its way along the walls. That ought to make you suspicious of the zero point four six for the camera.

**On screen:** the learning curves, with the flat line of the map builder. Crossing at 10 million. A cursor at 5 million shows the old conclusion. Then the bars with the blind one next to the colour camera.

**Source:** Table 2 (Gibson test: SLAM 0.51, RGB 0.46, depth 0.79, RGBD 0.70, blind 0.42), Fig. 3.

## 8. Read the small print

> Before you throw away your map, read the conditions. The movement is perfect. Twenty-five centimetres are always twenty-five centimetres. The compass is perfect. The depth camera has no noise, and sees through no window pane by mistake.
>
> They try it with noise in the depth, without retraining. The learner loses zero point one three. The map builder only zero point zero two. So the old school is more robust against what it wasn't told about.
>
> And the map builder is one particular construction, put together from standard parts, not tuned for months. "Learning beats SLAM" would be too much. "This learner, with this much experience and perfect sensors, beats this SLAM pipeline", that's what's been shown.
>
> There's one more trick in this world. If the agent runs into a wall at an angle, it slides along it. A real robot doesn't slide. It gets stuck.

**On screen:** a checklist: movement perfect ✓, compass perfect ✓, depth perfect ✓, sliding along walls ✓. Next to each one, the real counterpart: wheel slip, drift, glass, a bumper.

**Source:** Sec. 4 (noise-free, sliding), App. C.2 (noise in inverse depth, σ = 0.4), Sec. 6. The judgement in the third paragraph is ours.

## 9. What speed changes

> What stays of this paper? Not the zero point seven nine. It was beaten within months.
>
> What stays is the thought that the speed of a tool is a scientific variable. Conclusions about ideas were in truth conclusions about computing time. We'll meet that again at the other end of this charter, with tiny chips. There, too, the tool decides what you can find out.
>
> And a question remains. The curve for depth was still rising at seventy-five million. What happens if you don't stop? Not at a hundred million. At two and a half billion. For that, one machine isn't enough. You need sixty-four, and a clever way of keeping them in step.

**On screen:** the learning curve runs out of the picture on the right. The camera zooms out, and out, until 75 million is only a small mark at the left edge.

**Source:** Sec. 7; see [DD-PPO](dd-ppo.md).

## Maths sheet

**M1. SPL.** Section 5. Σ over episodes; ℓ geodesic, not Euclidean.

**M2. Potential shaping.** F = γΦ(s′) − Φ(s) with Φ = −d leaves the optimal policy unchanged (Ng et al. 1999). Here, γ is left out: a small deviation.

**M3. Return of a perfect episode.** d₀ = 10 m, 40 steps forward plus 10 turns: 10 + 10 − 0.5 = 19.5 (without discounting).

**M4. Throughput.** t = 1/(1/f_sim + 1/f_net): with f_sim = 10,000 and f_net = 100: 99 per second.

**M5. Uncertainty.** SPL over 1,000 episodes with a spread of 0.4: standard error 0.013. In addition, there are the seeds: ±0.055 for RGB.

**M6. Policy.** Categorical over four actions, log π exact.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Image | 256 × 256, 90° field of view, camera at 1.5 m | Sec. 4 |
| Body | cylinder, 0.2 m wide, 1.5 m high | Sec. 4 |
| Actions | 0.25 m, ±10°, stop | Sec. 4 |
| Episode | at most 500 steps, goal radius 0.2 m | Sec. 4 |
| Network | Conv 8×8, 4×4, 3×3, linear; GRU; linear critic | Sec. 4 |
| PPO | learning rate 2.5e-4, clip 0.1 (both falling linearly), 128 steps, 4 mini-batches | App. E |
| Data | Gibson 72/16/10 buildings; Matterport 58/11/18 | Table 4 |
| Discount γ, hidden size | **not in our extraction** | n/a |

```python
def spl(success, shortest, taken): return success * shortest / max(taken, shortest)

def reward(d_prev, d, done_ok): return (d_prev - d) - 0.01 + (10.0 if done_ok else 0.0)

class NavPolicy(nn.Module):
    def forward(self, img, goal_polar, h):
        x = cat([self.cnn(img), self.goal(goal_polar)], -1)
        h = self.gru(x, h)
        return Categorical(logits=self.actor(h)), self.critic(h), h
```

**Tests for the future code**
1. spl(1, 10, 12.5) = 0.8; spl(1, 10, 8) = 1 (measurement errors must not give more than 1); spl(0, …) = 0.
2. The sum of rewards along any path from A to B without the time penalty is d(A) − d(B).
3. An agent that only walks towards the goal must fail most episodes. If it doesn't, they're too easy (paper: SPL 0.23).
4. Train a blind agent. It's your real lower limit.
5. Switch off sliding along the walls, and measure again.

**Start small.** A 2-D grid with random walls, a 7 × 7 view and a compass. PPO needs a few minutes there. Compare with A* on a map that's built along the way.

## Check yourself
1. Two agents have an SPL of 0.5. Agent A has 100% success, agent B 50%. Which one do you want in your flat?
2. Why can adding colour to depth make the result worse?
3. Which of the four idealisations in section 8 would you remove first, and how would you simulate it?
