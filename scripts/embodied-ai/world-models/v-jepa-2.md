# V-JEPA 2: predict what matters, not what it looks like

**Paper:** Assran et al. (Meta FAIR), 2025, [arXiv:2506.09985](https://arxiv.org/abs/2506.09985)
**The question:** can a robot plan with a world model that never draws a single pixel?
**By the end you can:** write the joint-embedding loss and say why it doesn't collapse, train an action-conditioned predictor, and plan with CEM towards a goal image.
**Assumed:** vision transformers, EMA teachers, CEM. **Built here:** JEPA, latent planning, energy landscapes. Watch [World Models](world-models.md) and [QT-Opt](../../robot-rl/rl-algorithms/qt-opt.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Leaves in the wind

> A tree in the wind. A model is supposed to predict the next second of this video. Every single leaf. Each of them moves in its own way, nobody can predict that. And yet the model spends most of its effort on it, because leaves have many pixels.
>
> In front of the tree, a ball rolls onto the road. That's small. A few dozen pixels. But it's the only thing in the picture that you need to know.
>
> With the previous papers in this cluster, the model had to draw. So it had to deal with the leaves. Or it drew them blurred, because the average is the best answer to uncertainty.
>
> Yann LeCun has argued for years: this is the wrong target. You shouldn't predict the image. You should predict what the image means. This paper is the largest attempt so far to do that. And to control a robot with it.

**On screen:** the tree, coloured by "effort per pixel": the leaves glow, the ball stays dark. Then the colours swap.

**Source:** Secs. 1–2. The tree is a common illustration for this idea, not from the paper.

## 2. Covering up, and guessing the meaning

> Here's how it works. Take a video, and cover large parts of it. An encoder sees only the rest. It turns that into feature vectors. A second network, the predictor, gets those, and has to say what's under the covers.
>
> But not which colours. Which features. For that, there's a second encoder. It's allowed to see the whole video. Its features for the covered parts are the target.
>
> So the comparison takes place in the space of meanings. If the second encoder has decided that single leaves are unimportant, then they don't appear in the target, and the predictor doesn't have to bother with them. "Foliage, moving" is enough.
>
> The loss is the absolute difference between the two vectors. No image is ever painted. There isn't even a part that could do it.

**On screen:** the video with grey blocks. Upper path: visible part → encoder → predictor. Lower path: the entire video → target encoder. Between the two ends: L1.

```math
\min_{\theta,\phi,\Delta_y}\ \big\|P_\phi(\Delta_y,\,E_\theta(x))-\text{sg}\big(E_{\bar\theta}(y)\big)\big\|_1,\qquad \bar\theta\leftarrow m\bar\theta+(1-m)\theta
```

**Source:** Sec. 2.1, Eq. 1.

## 3. Why doesn't it cheat?

> You may have noticed the loophole. The target is produced by the network itself. What if the encoder outputs the same vector for everything? A row of zeros. Then the prediction is always perfect. Loss zero, and nothing learned.
>
> That's called collapse, and it's the ghost that haunts this family of methods. A model that has to draw can't do that. The pixels are what they are.
>
> Two measures prevent it. First: no gradient flows into the target. The target encoder can't make itself easier to predict. Second: it's a slow copy. Its weights are an average over the past of the other one. So the learner chases after a target that moves slowly, and never agrees with it on a shortcut.
>
> Is that a proof? No. In theory, the collapse is still a solution. In practice, it isn't reached. If you build it yourself, monitor the spread of the features. If it falls towards zero, you have the ghost in the house.

**On screen:** all vectors collapse to a point, loss 0. Then the padlock on the lower path, and the slow shadow copy. The gauge "spread of the features" stays up.

**Source:** Sec. 2.1. The check for the spread is general practice, not from the paper.

## 4. A million hours

> Then size. Over a million hours of video, plus a million images. The encoder has up to a billion parameters. They measure step by step what helps: more data, a point. A larger model, one and a half. Longer training, a bit less. Higher resolution, a bit less again.
>
> Afterwards, the encoder is frozen, and you put small readers on top. What's happening in this video? What will the person do next? On tests about movements, it reaches seventy-seven percent, and for the question about the next action in the kitchen, it's clearly better than models that are eight times its size.
>
> That's remarkable, because nobody ever told it what a kitchen is. No text, no captions. It only had to predict what's behind the covers.
>
> But so far, it's an observer. It doesn't know what it can do. It lacks an action.

**On screen:** the staircase 84.2 → 85.2 → 86.7 → 87.5 → 88.2. Then the frozen encoder with small readers.

**Source:** Sec. 2, Fig. 3, Tables 1, 4, 5 (Something-Something v2: 77.3; EK100: 39.7 recall against 27.6).

## 5. Sixty-two hours for the hands

> Now the second stage. Freeze the encoder. And train a new predictor. It gets the features now, the position of the robot arm and the action. And it predicts the features a quarter of a second later.
>
> The data: sixty-two hours of a robot arm, from an open dataset. No goals, no rewards, failed attempts included. For a world model, a failure is just as good as a success. It shows what happens.
>
> Compare that: a million hours of watching, sixty-two hours of doing. A child does it in a similar proportion, incidentally.
>
> The loss has two parts. In the first, the predictor always gets the real past, and predicts one step. In the second, it has to continue from its own prediction. We know why that's important. Whoever has only ever learned from the truth gets lost at the first mistake of their own.

**On screen:** two bars: 1,000,000 h and 62 h (barely visible). Then the two training types: one step from the truth; two steps, the second from its own output.

```math
\mathcal L_{tf}=\frac1T\sum_{k=1}^{T}\big\|P_\phi\big((a_t,s_t,E(x_t))_{t\le k}\big)-E(x_{k+1})\big\|_1,\qquad \mathcal L_{roll}=\big\|P_\phi(a_{1:T},s_1,z_1)-z_{T+1}\big\|_1
```

**Source:** Secs. 3, 3.1, Eqs. 2–4 (T = 15 and T = 2; 4 images per second; 300M parameters).

## 6. Planning without a policy

> And how does the robot act? There's no policy. No network that says: do this. Instead, there's a question.
>
> You give it a photo of the goal. The cup stands there. The encoder turns it into features. Then the robot asks its model: if I did this, how close would I be to the goal? The distance between the predicted features and the goal's features is called the energy. Low is good.
>
> And now search for the action with the lowest energy. With the cross-entropy method, that we know from Q T Opt. Eight hundred random actions. Look at the best ones. Draw new ones around them. Ten rounds. Carry out the first action. Take a new picture. Start again.
>
> So the policy is an optimisation, at every step anew. It's no distribution that you've learned, and it has no log probability. The good thing: a new goal needs no new training. Only a new photo.

**On screen:** the energy landscape over the action plane (Δx, Δy) with a valley. The cloud of 800 points contracts into it. Then: act, look, search again.

```math
\hat a_{1:T}=\arg\min_{a_{1:T}}\ \big\|P(a_{1:T};s_k,z_k)-z_g\big\|_1
```

**Source:** Sec. 3.2, Eq. 5, Figs. 7 and 9. The smooth valley in the paper has its lowest point near (0, −0.05), while the true movement was (0, −0.1).

## 7. Sixteen seconds

> How long does that take? Eight hundred actions times ten rounds: eight thousand questions to the model. Sixteen seconds. That's two thousandths of a second per question.
>
> The comparison: a video model that draws. Cosmos. There, they could only afford eighty candidates, and it took four minutes. Three tenths of a second per question. So the model without pixels is a hundred and fifty times faster per question.
>
> And better, too. Putting the cup down at the right place: eighty percent. The one that draws: zero. For some tasks, it only reaches or barely grasps.
>
> That's the argument, in a nutshell. If you only want to know whether the cup will be standing at the right place, you don't have to paint the wallpaper. Still: sixteen seconds per movement isn't exactly nimble. It's a thinker, not a juggler.

**On screen:** two stopwatches, 16 s and 240 s, with 8,000 and 800 questions. Per question: 2 ms and 300 ms. Then the bars 80 and 0.

```math
\frac{16\ \text{s}}{800\cdot10}=2\ \text{ms},\qquad \frac{240\ \text{s}}{80\cdot10}=300\ \text{ms}
```

**Source:** Sec. 4.2, Table 3 (Lab 2, ten attempts each). The times per question are our division.

## 8. In two unknown laboratories

> The test takes place in two laboratories that don't appear in the training data. A Franka arm, one ordinary camera, not calibrated. No additional training.
>
> Reaching for a place: always. Grasping the cup: sixty-five percent. The box, only twenty-five. Pick up the cup and put it down: eighty percent. A comparison model, Octo, that imitates: fifteen.
>
> Look at the odd thing in these numbers. Picking up and putting down works better than grasping alone. That's because for the longer task, they give it several goal photos in between: at the object, holding it, at the target. So the difficult part, the long planning, is done by a human being.
>
> The plan itself only ever looks one step ahead. For longer ones, the error grows, and the number of possibilities explodes.

**On screen:** the table as bars, with 10 attempts per field. Then the sequence of three goal photos as stepping stones.

**Source:** Secs. 4.1–4.3, Table 2. With ten attempts per laboratory and task, the uncertainty is around ±15 points.

## 9. What's missing

> One weakness is telling. If the robot's base isn't visible in the picture, the model doesn't know what "forward" means. The action is in the coordinates of the robot, and the model has to guess these from the image. So the authors tried several camera positions until it worked. We had this problem with Open X, too.
>
> And goals have to be photos. "Tidy up" isn't a photo.
>
> But the principle stays: separate understanding from drawing. A million hours to learn how the world behaves. A few dozen to find out what you can do in it.
>
> The next three papers take the opposite side. They say: no, please do draw. Because in a good film, the action is already there. Watch it as a debate. Both sides have good arguments.

**On screen:** two camps: "features" (V-JEPA) and "pixels" (Video Policy, Cosmos Policy, DreamZero), with one argument each.

**Source:** Sec. 4.3; see [Video generators as policies](video-generators-robot-policies.md).

## Maths sheet

**M1. L1 and medians.** With L1, the predictor learns the median of the target features, given what's visible.

**M2. Collapse.** E ≡ c, P ≡ c gives a loss of 0. Stop-gradient plus slow average make this point unattractive in practice, but don't exclude it.

**M3. CEM.** a_i ~ N(μ, σ²), μ, σ ← mean and spread of the best. Start: 0 and 1. The actions are limited to a small ball (0.075).

**M4. Receding horizon.** Only the first action is carried out. The feedback corrects model errors that would otherwise add up.

**M5. Energy as a policy.** With a temperature T, you could define π(a) ∝ exp(−E(a)/T). CEM only looks for the maximum. No log π with a normalisation.

**M6. EMA.** With momentum m, the time constant is 1/(1 − m) steps.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Encoder | ViT-L (300M) to ViT-g (1B); blocks of 2 × 16 × 16; 3D-RoPE | Sec. 2.1 |
| Pretraining | 252,000 steps: 12,000 warm-up, 228,000 constant, 12,000 at higher resolution | Sec. 2.4 |
| Action model | 24 layers, 16 heads, 1,024 wide, about 300M | Sec. 3.1 |
| Features | 16 × 16 × 1408 per image | Sec. 3.1 |
| Data | 62 h of Droid, clips of 4 s, 4 images per second, 256 × 256, 7-D actions | Sec. 3.1 |
| Planning | CEM, 800 candidates, 10 rounds, horizon 1, limit 0.075 | Sec. 4.1, Table 3 |
| Number of best candidates, momentum m | **not in our extraction** | n/a |

```python
# stage 1
z_ctx = E(x[visible]);  z_hat = P(z_ctx, mask_tokens(pos[hidden]))
with no_grad(): z_tgt = E_ema(x)[hidden]
loss = (z_hat - z_tgt).abs().mean();  ema(E_ema, E, m)

# stage 2 (E frozen)
z = E(frames)                                            # [T+1, 256, 1408]
loss = l1(Pa(z[:-1], a, s), z[1:]) + l1(rollout(Pa, z[0], a[:2], s[0]), z[2])

# acting
zg = E(goal)
while not close(z := E(camera()), zg):
    mu, sd = zeros(7), ones(7)
    for _ in range(10):
        A = clip(mu + sd * randn(800, 7), limit)
        cost = l1(Pa(z, A, s()), zg)
        best = A[cost.argsort()[:k]];  mu, sd = best.mean(0), best.std(0)
    robot.step(mu)
```

**Tests for the future code**
1. The standard deviation of each feature over a batch stays clearly above 0.
2. No gradient reaches E_ema.
3. Shuffle the actions: the prediction gets worse. Otherwise, it isn't listening.
4. CEM finds the minimum of a known quadratic function in 10 rounds.
5. A map of the energy over (Δx, Δy) on real data: one valley, in the right direction.

**Start small.** A coloured dot on a 32 × 32 field, with a moving, random background. Compare a model that draws and one with features: which one still plans when the noise gets louder?

## Check yourself
1. When does the energy landscape lie? Think of two situations with similar features and different meanings.
2. Why are failed attempts worth just as much here, and not in imitation?
3. How would you give this robot the goal "tidy up"?
