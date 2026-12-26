# Domain randomisation: make reality look like one more simulation

**Paper:** Tobin, Fong, Ray, Schneider, Zaremba, Abbeel, IROS 2017, [arXiv:1703.06907](https://arxiv.org/abs/1703.06907)
**The question:** simulated images look fake. Can a detector trained only on fake images work on a real camera?
**By the end you can:** explain with one regression why randomising a feature removes it, and choose what to randomise for your own task.
**Assumed:** CNNs, least squares, camera geometry. **Built here:** the reality gap, domain randomisation as invariance. This paper has no policy: it's supervised perception.

Lines starting with `>` are narration, spoken word for word.

## 1. Perfect labels, wrong pictures

> You want a robot to find a cube on a table. From one colour image, in centimetres.
>
> Real training data is painful. Place the cube, measure it with a ruler, take a picture. Repeat fifty thousand times.
>
> A simulator does it in an afternoon, and the labels are exact, because you put the cube there yourself. So you render the pictures, train a network, and it's accurate to a few millimetres. On rendered pictures. Then you point it at a real camera, and it fails.
>
> That difference has a name: the reality gap. It isn't that the network is bad. It learned something true about the simulator, that isn't true about the world. What exactly did it learn?

**On screen:** two streams, rendered and real, into one network. A sub-centimetre error for the first, and a prediction jumping around for the second.

**Source:** Sec. I. In the paper, simulated test error was 0.3–0.5 cm.

## 2. Two ways to close the gap

> The obvious way: better simulation. Measure the lamp. Scan the wood of the table. Model the lens. Every detail brings the picture closer to the photograph.
>
> It works a little, and it never ends. The next table has different wood. Tomorrow the sun is out. You're chasing one particular reality.
>
> The second way: collect some real pictures after all, and adapt. That can work too. But then we're back at the ruler, for every new scene.
>
> This paper goes the opposite way. Make the simulation less realistic. Give the table a green checkerboard. Make the floor purple. Move the lights, move the camera, throw in random objects. Every picture is absurd, and no two are alike. If the network can find the cube in all of those, then a real photograph is just one more strange picture.

**On screen:** left: a slider "realism", creeping toward a photo it never reaches. Right: an explosion of absurd renders around it. The photo sits somewhere in the middle of the cloud.

**Source:** Secs. I–II. "Another variation" is the paper's own central image.

## 3. Why it works, in one regression

> Let's see the mechanism, in the smallest example. We want to predict y from two inputs.
>
> The first is an honest cue. The cube's outline, say. It's y plus some noise, with a standard deviation of zero point three. The second is an accident of the simulator. The shadow is always painted in the same way, so it gives away y perfectly.
>
> Least squares doesn't care about honesty. It takes the best predictor. All the weight goes to the shadow, and none to the outline. Zero error in simulation. In the real world, the shadow has nothing to do with y, and the error is one point four. Worse than always guessing the average.
>
> Now randomise the shadow during training. It carries no information any more. So its weight goes to zero, and the outline gets it. The error is now zero point two nine, in simulation and in reality.
>
> We haven't taught the network what's real. We've taken away what it could cheat with.

**On screen:** two sliders, w₁ (outline) and w₂ (shadow). Without randomisation they settle at (0, 1). With it, at (0.92, 0). Error meters for "sim" and "real" beneath: 0 / 1.41, then 0.29 / 0.29.

```math
x_1=y+0.3\,n,\quad x_2=\begin{cases}y&\text{simulator}\\ \text{independent}&\text{reality}\end{cases}\quad\Rightarrow\quad w_{\text{sim}}=(0,1),\ \ w_{\text{rand}}=\Big(\tfrac1{1.09},\,0\Big)
```

**Source:** our example, with y, n and the real x₂ standard normal.

## 4. The objective behind it

> Write it down. There's a vector of simulator settings, call it xi: textures, lights, camera pose. Normally you fix xi, and minimise the error over positions of the cube. Now you minimise the average error, over positions and over settings.
>
> What's the best network for that? It has to work for all settings at once. Anything that depends on the setting is noise to it. So the average pushes towards features that survive every change. Edges, corners, shape.
>
> And there's an honest assumption in there. Reality must be in the range, or near it. The real world has a setting xi as well, one that we don't know. If it lies far outside everything we've sampled, there's no promise at all.
>
> So this trades one difficult question for an easier one. Not: what is the real friction, the real light? Only: between which bounds does it lie?

**On screen:** the plane of settings. Training on a single point, then on a box. A star for reality: outside the point, inside the box.

```math
\min_\theta\ \mathbb E_{\xi\sim p(\xi)}\ \mathbb E_{(x,y)\sim \text{sim}(\xi)}\big[\|f_\theta(x)-y\|^2\big]
```

**Source:** the idea is Sec. III; the notation is ours.

## 5. What they randomise

> Now concretely. The table, the floor, the background and the robot each get a random texture: one colour, a gradient between two, or a checkerboard. Up to ten random objects lie around as distraction. The lamps change in number, place and shine. And there's some noise on the image.
>
> The camera moves too, but only a little. A box of ten by five by ten centimetres around its measured place, a tenth of a radian of tilt, and five percent in the field of view.
>
> Notice the difference. Textures are randomised wildly, because we want the network to ignore them. The camera only within its real uncertainty, because the network needs it. A tenth of a radian, at a distance of one metre, already moves the image by ten centimetres. If the camera could be anywhere, one picture couldn't tell you where the cube is.
>
> That's the art here. Randomise what doesn't matter, generously. Randomise what matters, only as far as you don't know it.

**On screen:** two columns: "ignore" (texture, light, clutter), with wide bars, and "need, but uncertain" (camera pose, field of view), with narrow bars. The cube position itself: "the answer".

**Source:** Sec. III-A for the ranges. The ignore/need distinction is our reading.

## 6. The network, and one trap

> The network is a standard one, V G G sixteen, slightly shortened at the end. An image of two hundred and twenty-four pixels goes in, and three numbers come out: x, y and z. Squared error, Adam. There's one detector for each object.
>
> No policy, no reward, and no reinforcement learning. In the vocabulary of our foundations video: it's a regression. And since each picture has one right answer, squared error is fine here. Nothing to average over.
>
> One detail is worth knowing. With the usual learning rate, the network got stuck at predicting the centre of the table, every time. That's the best constant answer. It's the average that we know so well. With a learning rate ten times smaller, it escaped. If your regression predicts the mean of your labels, that's not a small error. It's a network that isn't looking at the image yet.

**On screen:** the architecture as a narrowing strip. Then predictions for 100 test images: all on one dot in the middle, then spreading to the right places after the learning rate drops to 1e-4.

**Source:** Sec. III-B. Usual rate 1e-3, theirs about 1e-4.

## 7. What mattered

> They photographed four hundred and eighty real scenes, and measured the error. On average, about one and a half centimetres. That's worse than in simulation, but enough to grasp many things.
>
> Then they removed one ingredient at a time, and this is the useful part. Leave out the distracting objects during training, and then put some on the real table. The error goes from one point eight to seven point two centimetres. By far the largest effect. Fix the camera: from one point three to two centimetres. Leave out the image noise: practically nothing.
>
> And the number of textures. Under a thousand different ones, it degrades clearly. With a fixed number of images, variety is what counts. A thousand images with a thousand textures were as good as ten thousand images with a thousand textures.
>
> So the lesson isn't "randomise everything". It's: find out what your network could cheat with, and randomise that.

**On screen:** bars for the ablation: distractors 1.8 → 7.2, camera 1.3 → 2.0, noise 1.3 → 1.4. Then error against the number of textures, with a knee at 1,000 (sketch).

**Source:** Table I, Table II (20,000 training images), Sec. IV-C, Fig. 5.

## 8. Then the robot uses it

> Finally the test that counts. The detector sits on a real robot. It sends the position to an ordinary motion planner, and the gripper closes there. In cluttered scenes, thirty-eight of forty attempts succeed. With a can of meat, between food items that the detector had never seen, nine out of ten.
>
> Look at how the work is divided. The learned part does what's hard to programme: find the thing in the picture. The classical part does what's well understood: move there. And the interface between them is three numbers.
>
> One and a half centimetres is fine for a gripper that opens ten centimetres wide. It isn't fine for inserting a plug. So always ask about your tolerance first, and then whether simulation gets you there.

**On screen:** the pipeline: camera → detector → (x, y, z) → planner → gripper. The error of 1.5 cm drawn as a circle inside the gripper's opening, and then around a plug, which it doesn't fit.

**Source:** Sec. IV-D. The 10 cm opening is a typical value of ours, not from the paper.

## 9. The price

> Nothing is free. A network that has to work in every world can't be the best in any one. In simulation it could have used the exact light. It has given that up. The wider the range, the harder the problem, the more data you need, and the more cautious the answer.
>
> For perception, the price is small. For control, it's larger. A controller that must walk on ice and on rubber with the same behaviour walks timidly on both. That was the beginning of R M A, and there the repair was to let the robot find out which world it's in.
>
> And who sets the ranges? Here, a person, by judgement. The hand that turned a cube took this method from pictures to physics. And a year later, an algorithm widened the ranges by itself.

**On screen:** error against the width of the range: a U-shape. Too narrow: reality is outside. Too wide: the task becomes too hard. Then signposts to Dactyl, Rubik's cube and RMA.

**Source:** our synthesis, see the scripts for [Dactyl](dactyl.md), [Rubik's cube](rubiks-cube.md) and [RMA](rma.md). The U-shape is qualitative.

## Maths sheet

**M1. Omitted information.** For squared error, the optimal f(x) = E[y | x], where the expectation includes ξ. If a feature is independent of y given the other features across ξ, it gets no weight.

**M2. The toy, in closed form.** Randomised: w₁ = Cov(x₁, y)/Var(x₁) = 1/(1 + 0.09) = 0.917. RMSE = √(0.09/1.09) = 0.287. Not randomised, in reality: RMSE = √(1 + 1) = 1.414.

**M3. Augmentation or randomisation?** Augmentation transforms a real image after the fact. Randomisation changes the scene before rendering, so shadows, occlusion and geometry stay consistent.

**M4. Camera sensitivity.** A tilt error δ at distance D moves the estimate by about D·δ: 0.1 rad at 1 m is 10 cm.

**M5. Policy:** none.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Renderer | MuJoCo's built-in, not photorealistic | Sec. III-A |
| Input | 224 × 224 RGB | Sec. III-B |
| Network | VGG-16 convolutions, then dense 256, 64, 3; ReLU, no dropout | Sec. III-B, Fig. 2 |
| Loss, optimiser | L2; Adam, about 1e-4 (searched 1e-4, 2e-4) | Sec. III-B, IV-A |
| Batch size | searched 25, 50, 100 | Sec. IV-A |
| Distractors | 0–10 | Sec. III-A |
| Textures | flat, gradient, checkerboard, with random RGB | Sec. III-A |
| Camera | position in a 10 × 5 × 10 cm box; angle ±0.1 rad; FOV ±5% | Sec. III-A |
| Images | useful from about 5,000; improving to about 50,000 with pretraining | Sec. IV-C, Fig. 4 |
| Pretraining | helps when data is scarce, not needed with a lot | Sec. IV-C |
| Light ranges, noise level | **not in our extraction** | n/a |

```python
def random_scene(rng):
    scene.cube.pos   = rng.uniform(table_lo, table_hi)              # the label
    for obj in (table, floor, sky, robot, cube): obj.texture = random_texture(rng)
    scene.distractors = [random_shape(rng) for _ in range(rng.integers(0, 11))]
    scene.lights     = random_lights(rng)
    scene.camera.pos = cam_measured + rng.uniform(-1, 1, 3) * [0.05, 0.025, 0.05]
    scene.camera.fov = fov * rng.uniform(0.95, 1.05)
    return add_noise(render(scene)), scene.cube.pos
```

**Tests for the future code**
1. The toy regression gives (0, 1) and (0.917, 0), with real RMSE 1.41 and 0.287.
2. The label stays inside the camera's view for every random scene.
3. Train on 50 images until the error is near zero. If it isn't possible, the pipeline is wrong.
4. Compare predictions with the constant "mean label". If they're equal, lower the learning rate.
5. Keep a small real test set, and use it only once: with no real validation data, it's easy to tune on the test.

**Start small.** Coloured squares drawn with PIL on random backgrounds. Predict the centre. Train with fixed and with random backgrounds, and test on photographs as backgrounds.

## Check yourself
1. In the toy, you randomise the shadow in only half of the training images. What happens to the two weights?
2. Which quantities of your own robot belong in "ignore", and which in "need, but uncertain"?
3. Why is image noise almost irrelevant here, but distractors are decisive?
