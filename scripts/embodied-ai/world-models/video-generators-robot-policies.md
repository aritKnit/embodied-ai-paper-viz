# Video generators are robot policies: film the solution, then copy it

**Paper:** Liang et al., 2025, [arXiv:2508.00795](https://arxiv.org/abs/2508.00795)
**The question:** if a video model can already imagine a robot doing the task, how much of a policy is left to learn?
**By the end you can:** attach an action head to a video diffusion model, decide where gradients may flow, and design the experiment that shows what the video contributes.
**Assumed:** video diffusion, Diffusion Policy. **Built here:** video-conditioned action decoding, two-stage training, transfer without actions. Watch the [Diffusion Policy](../imitation-learning/diffusion-policy.md) film and [UniSim](unisim.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The director and the stuntman

> Imagine a film director. You show them an image: a robot in front of a drawer. And a sentence: "open the drawer". The director closes their eyes, and sees the film. The hand moves forward, takes hold of the handle, pulls. They've never controlled a robot. But they know what it looks like when it works.
>
> Next to them, there's a stuntman. They only see the film, and copy the movement. They don't have to understand what a drawer is. They only have to translate: if the hand in the picture is here, then the joint has to go there.
>
> Who has the hard job? The director. They have to know what handles look like, where you pull, what happens next. The stuntman's job is always the same, whatever the film.
>
> That's the thesis of this paper. The video generator is the policy. The rest is an adapter.

**On screen:** the director with a thought bubble full of film frames. The stuntman with a protractor. The two jobs on a scale.

**Source:** Secs. 1, 3.1. The image is ours.

## 2. What imitation usually learns from

> Look at ordinary imitation once more. For each image, there are seven numbers as feedback: this is how the person moved. That's a thin signal. The network has to deduce from it what an object is, what matters, where it's going.
>
> With fifty demonstrations, it finds shortcuts. "If there's something red at the top left, move to the right." That works in the laboratory, and nowhere else.
>
> If you ask the network for the film instead, the feedback is enormous. Every pixel of the next seconds. To draw a hand that opens a drawer, it has to know where the handle is, that the drawer is rigid, that it only slides in one direction. No shortcut paints a correct film.
>
> And there's a second advantage. The video generator had already seen millions of films before it ever met a robot. It isn't beginning at zero.

**On screen:** two funnels: "7 numbers" and "24 images". The thin one is fed by a shortcut: a red spot. The thick one can only be filled with the whole scene.

**Source:** Sec. 1. The red spot is our illustration.

## 3. The building plan

> Two networks, side by side. The first is a finished video model, Stable Video Diffusion. It gets the first image and the sentence. From noise, it develops a film, in thirty steps.
>
> The second is small, and you know it: the action network from Diffusion Policy. It also starts with noise, and develops a path for the gripper, thirty-two steps long.
>
> What connects them? At every step of the denoising, five layers in the video model are tapped. Not the finished film. The features inside, while it's being created. They're compressed into a vector, and tell the action network what's just emerging in the film.
>
> So both become clear at the same time. In step one, the film is a grey fog, and the action as well. In step thirty, the hand is at the handle, on both sides. The action doesn't wait for the finished film. It grows along with it.

**On screen:** two rows of 30 fields: at the top, the film getting clearer, at the bottom, the path. Between them, five cables per step.

```math
\{\hat v_t\}=f(v_0,c),\qquad \{a_t\}=g(\psi_0,\dots,\psi_i),\ \ \psi_i=f_i(v_0,c)
```

**Source:** Sec. 3.2, Eqs. 1–3, Fig. 2 (decoder layers 9, 14, 17, 20, 23).

## 4. Two losses and a barrier

> The training is known in both halves. For the film: add noise to the real video, guess the noise. For the action: add noise to the real path, guess the noise. Two squared errors.
>
> And now the question that keeps coming up in this series: may the second one change the first? If the action error flows back into the video model, then it learns to be useful for the action. That sounds good.
>
> The authors say: no. Put up a barrier. The video model learns only from films. According to them, it's clearly better that way.
>
> Why would that be? The thin signal, seven numbers from fifty demonstrations, would draw the shortcuts into the large model again. We've seen the same decision in pi zero point seven, there it was called knowledge insulation. And in Dreamer: the actor may read from the model, but not write in it. Three papers, the same barrier.

**On screen:** the two rows with return arrows. On the cable from the lower one to the upper one: a barrier. The three papers next to each other with the same barrier.

```math
\mathcal L_{video}=\mathbb E\|\epsilon-\mu_\theta(z_i,i,\phi(c),z_{i,0})\|^2,\qquad \mathcal L_{action}=\mathbb E\|\epsilon-\alpha_\theta(a_i,i,\text{sg}(h_i))\|^2
```

**Source:** Sec. 3.3, Eqs. 4–5. The benefit of the barrier is stated in the text, without a table of its own.

## 5. Is it a policy?

> Let's sort it into our table. Image and sentence go in, a path comes out. So yes, it's a policy. With different noise, a different path comes out. So it's a distribution. As with all diffusion models, you can't simply look up the probability of a path.
>
> But it's a policy with a peculiarity. It first decides what the world should look like. And then how you get there.
>
> You can write that as a product. The probability of the film, given the start. Times the probability of the action, given the film. The first factor contains all the understanding. The second is called inverse dynamics: from a change to a movement. It's always the same for a robot, whether it's opening drawers or stacking cups.
>
> And that's a prediction that you can test. If the second factor really doesn't know anything about the task, then you should be able to train it on some tasks, and use it for others.

**On screen:** the formula as two gears. The first one is large and changes with the task, the second is small and always the same.

```math
\pi(a_{1:H}\mid o,c)=\int \underbrace{p(v\mid o,c)}_{\text{director}}\;\underbrace{p(a_{1:H}\mid v)}_{\text{stuntman}}\,dv
```

**Source:** our formulation of Sec. 3.1; the paper's action head reads features, not the finished film.

## 6. The test

> And that's precisely what they do. Twenty-four kitchen tasks in simulation. The video model sees films of all twenty-four. The action head gets the actions for only twelve.
>
> Then the test on all twenty-four. For half of them, no action was ever shown. An ordinary Diffusion Policy, trained on the same twelve, manages twenty-one percent on average. This method: forty-one.
>
> So it's transferred. Not perfectly. If it had had the actions for everything, it'd be at sixty-three. But a good part of the way can be covered with films alone.
>
> That's worth a lot of money. A film without actions can be recorded by anybody. A demonstration with a robot costs time, a robot and a trained person.

**On screen:** 24 fields. All have a film symbol, only the first 12 have an action symbol. Then the bars 21, 41, 63.

**Source:** Fig. 4, Table 6 (average rows: Video Policy 0.41 and Diffusion Policy 0.21 with actions for 12 tasks, 0.63 with actions for all; the averages run over all 24 tasks, so they include the 12 with actions).

## 7. How far must it look ahead?

> Another experiment. How long should the film be? They let the model predict thirty-two steps, sixteen, or none at all. "None" means: it only has to repeat the current image. The network is the same, the size as well. Only the task is different.
>
> No preview: thirty percent. Sixteen steps: fifty-five. Thirty-two: sixty-seven.
>
> So it's not the size of the network, and not the pretrained weights alone. It's the looking ahead. Whoever has to predict what happens understands the scene better.
>
> And the opposite check: take the video model as it was downloaded, without showing it robot films. Nine percent. So knowing films in general isn't enough. It has to have seen what this robot looks like.
>
> And one after the other is better than at the same time. First only the film, then the action: sixty-three. Both together: fifty-seven.

**On screen:** three horizons as film strips of different lengths, with bars 30, 55, 67. Then: "never seen a robot": 9.

**Source:** Fig. 3, Tables 3, 6, 8.

## 8. Numbers, and where it fails

> On the kitchen tasks with fifty demonstrations: sixty-three percent. GR00T, with three hundred demonstrations: fifty. On another collection, ninety-four, ahead of pi zero with eighty-five.
>
> On the real robot, five tasks with ten attempts each. Drawers: eight to ten out of ten, even with strange drawers and backgrounds. Stacking cups: two or three out of ten.
>
> And why does it fail there? You can look at it. The film is already wrong. The cup tips over, and rights itself again. The physics in the video doesn't add up, and the stuntman faithfully copies the nonsense.
>
> That's a strength in its own way. If an ordinary policy fails, you see seven strange numbers. Here, you watch the film, and you know what it was thinking.

**On screen:** the bars. Then a wrong film: a cup slides through another one. Next to it, the robot, which does exactly that.

**Source:** Tables 1, 2, 4, 7, Sec. 4.6.

## 9. Nine seconds per thought

> The biggest catch is speed. Creating a film takes nine seconds, on an expensive graphics card. In this time, the robot stands still, or carries out a long plan blindly. Catching a ball is out of the question.
>
> The authors name it openly, and point to methods that make video diffusion faster.
>
> So there are two questions for the next two papers. Do you need two networks at all, director and stuntman? Or can the video model write down the action itself? And: can it be done fast enough, so that you can react?
>
> The first is answered by Cosmos Policy. The second by DreamZero.

**On screen:** a clock with 9 s next to a rolling ball. Then two signposts.

**Source:** App. A.1, Sec. 6; see [Cosmos Policy](cosmos-policy.md), [DreamZero](dreamzero.md).

## Maths sheet

**M1. Joint noise level.** Film and path share the step i: h_i comes from the video network at the same noise level.

**M2. Barrier.** ∂L_action/∂θ_video = 0. Two-stage training is the special case in which the video model is finished before.

**M3. Inverse dynamics.** p(a|v) is approximately independent of the task, if the robot is visible in the film. That's what allows the transfer in section 6.

**M4. Guidance.** ε̂ = ε(∅) + 2.0·(ε(c) − ε(∅)).

**M5. Error analysis.** P(success) ≤ P(film correct)·P(action | film correct) + P(success | film wrong)·(…). Measure both factors separately.

**M6. log π.** Not available.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Video model | Stable Video Diffusion (image to video), fixed VAE, text by CLIP | Sec. 3.2 |
| Film | 3 cameras × 8 images + 1 filler = 25 images, 256 × 256 | Sec. 4.1, App. A.1 |
| Path | 32 steps, 7-D | Sec. 4.1 |
| Action network | 1-D U-Net as in Diffusion Policy | Sec. 3.2 |
| Learning rates | 1e-5 (video), 5e-5 (action) in Sec. 4.1; Table 5 lists 1e-5 | contradiction in the paper |
| Batch, steps | 32; about 369,000 per stage (RoboCasa) | Table 5 |
| Sampling | 30 steps, guidance 2.0, about 9 s on an A100 | App. A.1 |
| On the robot | 24 of 32 steps, impedance control | App. A.4 |
| Compute | 8 A100 for about two weeks | App. A.1 |

```python
# stage 1
z = vae(video); loss = mse(eps, unet_v(noised(z, i), i, clip(text), z[0]))

# stage 2: unet_v frozen
with no_grad():
    _, feats = unet_v(noised(z, i), i, clip(text), z[0], tap=(9, 14, 17, 20, 23))
h = adapter(feats)
loss = mse(eps_a, unet_a(noised(a, i), i, h))

# operation: both together
for i in schedule(30):
    e_v, feats = cfg(unet_v, z, i, text, 2.0);  e_a = unet_a(x, i, adapter(feats))
    z, x = step(z, e_v), step(x, e_a)
```

**Tests for the future code**
1. After an action step, all video weights are unchanged.
2. The noise levels of film and path are the same in training and operation.
3. An action head trained on real films (instead of generated ones) gives an upper limit: what does the film cost?
4. Leave out a task's actions but not its films: better than leaving out both.
5. Swap the text: the film and the path change, consistently.

**Start small.** Push-T as a video with 64 × 64 pixels. A small video diffusion model plus the action U-Net from our film's code.

## Check yourself
1. Why are the features inside perhaps better than the finished film?
2. For which robots is the claim "the stuntman is always the same" wrong?
3. How would you find out whether a failure was the director's fault or the stuntman's?
