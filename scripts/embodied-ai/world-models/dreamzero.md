# DreamZero: a 14-billion-parameter dream, seven times a second

**Paper:** NVIDIA, 2026, [arXiv:2602.15922](https://arxiv.org/abs/2602.15922)
**The question:** can a huge video model act in real time, and does dreaming generalise better than imitating?
**By the end you can:** design a joint video–action flow, stop dreams from drifting with real observations, and account for a 38-fold speed-up.
**Assumed:** flow matching, KV caches, π0. **Built here:** world action models, autoregressive chunks, few-step distillation by noise schedules. Watch [Cosmos Policy](cosmos-policy.md) and [π0](../vla-foundation-models/pi0.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Take the hat off the mannequin

> A robot stands in front of a mannequin with a hat. The instruction: take off the hat. In the five hundred hours of training data, there's no hat, no mannequin, and nothing similar.
>
> A vision-language-action model understands the sentence. It knows from the web what a hat is. But its hand has never done this. So it does what it knows: it reaches for the table.
>
> Why? What it learned on the web was words about images. What it lacks is a feeling for how things move. How a hat comes off a head, that's not in any caption.
>
> But it's in videos. And a video model has seen thousands of heads and hats. The thesis of this paper: for new movements, dreaming is a better preparation than reading. For the hat, by the way: eighty-six percent of the possible points.

**On screen:** the mannequin. Left, the language model with the label "hat" and a hand that goes to the table. Right, the video model with a film: the hat is lifted.

**Source:** Secs. 1, 5.1, Fig. 9 (85.7% task progress for "Remove Hat from Mannequin").

## 2. A joint film of world and hand

> The model is called a world action model. It has fourteen billion parameters, and was originally only a video generator. Now it predicts two things at once: the next images, and the movements that belong to them.
>
> You can take that apart, as in the video before last. First, what will happen? Then, which movement leads to it? But here, they don't build two networks for this. One network, one loss, both together.
>
> The loss is flow matching, known from pi zero. A straight line from noise to the real thing. Only that now, the "thing" is a pair: film and action. The network predicts the velocity for both.
>
> So during training, the film pulls the action along. The network can't invent a movement that doesn't fit the film. And the film has to show what this movement brings about.

**On screen:** noise on the left, on the right a pair of film and path. Two parallel threads that share the same network, with cross-links.

```math
\mathcal L=\mathbb E\Big[\tfrac1K\sum_{k}w(t_k)\big\|u_\theta([z_k,a_k]^{t_k};\,\text{past},o,\ell)-v_k\big\|^2\Big],\qquad v_k=[z^1_k,a^1_k]-[z^0_k,a^0_k]
```

**Source:** Sec. 3.1, Eqs. 1–4. Index 1: the clean data; index 0: noise.

## 3. Dreaming in pieces

> A film of one minute can't be generated in one go. And it shouldn't be, because in the meantime, the world changes. So piece by piece. Each piece is one point six seconds. That's two latent images, and forty-eight movement steps.
>
> The next piece builds on the one before. That's called autoregressive. It has a well-known weakness. If the first piece is a bit off, the second is built on that, and is further off. After half a minute, the robot's dreaming of a kitchen that doesn't exist.
>
> And now something that only works with robots. After one point six seconds, you don't need the dream any more. You have the truth. The robot has moved, and the camera shows what really happened.
>
> So throw away the dreamed images, and put the real ones in their place. The next piece builds on reality. The drift is gone. A film generator could never do that. It has no reality to look at.

**On screen:** a chain of dream pieces that drifts away. Then the same chain, in which after each piece a real photo replaces the dreamed one. The drift jumps back to 0 every time.

**Source:** Secs. 3, 3.1, Alg. 2, App. C (AgiBot: 48 actions at 30 Hz = 1.6 s).

## 4. How the memory is swapped

> Technically, that's done in the KV cache. You know it from language models. For every token that's been processed, the keys and values are stored, so that you don't have to compute them again.
>
> Here, the past images are in there. After each piece, the entries of the dream are deleted. The real images run through the network once, and their entries are put into the cache. The next dream then looks back at real memories only.
>
> In training, it's the same. The model always sees the real past, and dreams the next piece. That's called teacher forcing. In language models, it has a bad reputation, because in operation, you suddenly have to build on your own words. Here, it's harmless. In operation, too, there's a teacher: the camera.
>
> The memory reaches back six point six seconds. After that, it forgets. Whoever put the keys in the drawer ten seconds ago won't find them.

**On screen:** the cache as a shelf with four compartments. The dreamed entries (dotted) are replaced by photographed ones (solid). The oldest falls off.

**Source:** Alg. 2, App. C (up to 8 latent frames = 33 images = 6.6 s), Sec. 6.

## 5. From 5.7 seconds to 150 milliseconds

> Now the clock. The naive version needs five point seven seconds, for one point six seconds of movement. It'd be standing still most of the time.
>
> They fight for every factor. The model is asked twice per step because of guidance, once with the sentence and once without. Do that on two cards at the same time. Then: between neighbouring steps, the network's output hardly changes. So reuse it. Sixteen steps become four. Then faster kernels, smaller numbers.
>
> Together, that's a factor of about seventeen on their fastest hardware. Three hundred and fifty milliseconds are left. And then one more trick takes four steps down to one: a hundred and fifty. Thirty-eight times as fast as at the beginning.
>
> And because the thinking happens while the robot's still carrying out the last piece, there's no gap. As long as a hundred and fifty milliseconds are less than one point six seconds, and that they certainly are.

**On screen:** a waterfall diagram: 5,700 ms, and block by block it shrinks to 350 and 150. Beneath it, the movement strip of 1,600 ms, to scale.

```math
\frac{5.7\ \text{s}}{0.15\ \text{s}}=38,\qquad \frac{1}{0.15\ \text{s}}\approx6.7\ \text{Hz}
```

**Source:** Sec. 3.2, Table 1 (two GB200; on H100: 9.6×).

## 6. A sharp action from a blurred film

> The last trick is worth a closer look. If you only allow a single step, the action becomes worse. Success falls from eighty-three to fifty-two percent.
>
> Why? Look at the state after one step. The film is still blurred. During training, the network has learned that film and action are always equally noisy. So with a blurred film, it's never had to deliver a sharp action.
>
> So change the training. Let the noise of the film and the noise of the action be different. The film mostly very noisy, on average only an eighth of the way to being clear. The action, everywhere between. So the network practises exactly this: a sharp movement, although the film is only a hint.
>
> Then one step achieves seventy-four percent. You don't have to see the film to the end in order to know what to do. It's like with a dream. In the morning, you don't remember the pictures, but you know where you wanted to go.

**On screen:** the square of film noise and action noise. First, all the training points on the diagonal. Then in a strip at "film noisy". The bars 83, 52, 74, with 350 and 150 ms.

```math
t_{video}=1-\eta,\ \eta\sim\text{Beta}(7,1)\ \Rightarrow\ \mathbb E[t_{video}]=1-\tfrac78=0.125,\qquad t_{action}\sim U(0,1)
```

**Source:** Sec. 3.2.5, Eqs. 5–6, Table 3 (DreamZero-Flash).

## 7. Better in unknown territory?

> The comparison. The same five hundred hours of training. On known kinds of tasks, in new surroundings: sixty-two percent of the points for DreamZero, twenty-seven for the best vision-language-action model. On entirely new tasks: forty to sixteen.
>
> And in a second experiment, on a different robot, with an open dataset: forty-nine against thirty-three. If you only count complete successes, it's twenty-two and a half against twelve and a half. So keep both numbers in mind. "Task progress" sounds better than "done".
>
> What's the reason? The authors look at the failures. When it goes wrong, it's mostly the film that's wrong. The action follows the film faithfully, even into error. So a better video model would mean a better robot.
>
> Two more findings. The size counts: with five billion parameters, twenty-one percent, with fourteen, fifty. And varied data beats repetition, once again: fifty against thirty-three.

**On screen:** the pairs of bars, progress and success in separate colours. Then a failed film with the robot faithfully following it.

**Source:** Secs. 5.1, 5.2, Figs. 8–9, Table 4. The comparison models are trained on the same data; the 5B and 14B comparison models in Table 4 are at 0%, which should make you ask about their set-up.

## 8. Learning by watching

> If the model primarily predicts films, then it should be able to learn from films without actions. For example, from a completely different robot. Or from people.
>
> They try it. Twelve minutes of film with a person carrying out new tasks. No action, only images. The model's trained on it, but only with the film part of the loss. Result: from thirty-eight to fifty-four percent on these tasks. Twenty minutes of another robot: fifty-five.
>
> The error bars are plus or minus ten. So don't get too excited. But twelve minutes!
>
> And the other way round: a new robot with only half an hour of practice. The model keeps its ability to understand sentences, and reaches for things that didn't appear in this half hour. The reason: the new robot only changes the last part, from film to joints. The rest of the dream stays valid.

**On screen:** twelve minutes of human film flow into the "film" half, the "action" half remains closed. Bars 38, 54, 55 with wide error bars.

**Source:** Sec. 5.1, Table 2 (38.3 ± 7.6; 54.3 ± 10.4; 55.4 ± 9.5), Fig. 12.

## 9. The state of the debate

> So where are we? DreamZero needs two of the fastest computers there are for its seven thoughts per second. Pi zero point five manages more than that on a card for gamers. For tasks with less than a centimetre of tolerance, the dreamer is too imprecise. And it has no long-term memory.
>
> But look at the arc of this cluster. An agent with eight hundred and sixty-seven numbers, which practised in its dream. Then gradients through the dream. Then dreams made from the world's videos. And now: the dream itself is the policy.
>
> The policy in this film, by the way, is once more a flow. You can sample from it, and you don't have a log probability. Learning from rewards is still to come.
>
> Whether you should predict pixels, or features, or nothing at all, is open. In five years, one of these three will look obvious. That's the good thing about a field that's alive.

**On screen:** the arc of the cluster as a timeline with four pictures. At the end, a fork: pixels, features, nothing.

**Source:** Sec. 6; synthesis ours.

## Maths sheet

**M1. Factorisation.** p(o_{next}, a | o, ℓ) = p(o_{next} | o, ℓ)·p(a | o_{next}, o, ℓ): video prediction times inverse dynamics (Eq. 1).

**M2. Training without actions.** For pure videos: only the z-part of the loss. The first factor learns, the second stays.

**M3. Drift.** Error per piece e, amplification ρ: without correction, e·(1 + ρ + ρ² + …). With real images: e.

**M4. Decoupled noise.** The input is (z^{t_v}, a^{t_a}). One step in operation: t_v = t_a = 0 → t_a = 1. The training must cover the points along this path.

**M5. Timing.** H/f = 48/30 = 1.6 s ≥ latency. The first steps of a new piece overlap with those of the old one, and are smoothed.

**M6. log π.** Not available (flow).

## Build sheet

| Setting | Value | From |
|---|---|---|
| Base | Wan2.1-I2V-14B-480P | Sec. 4.1 |
| Piece | K = 2 latent frames; 48 actions at 30 Hz (AgiBot), 24 at 15 Hz (DROID); film at 5 images per second | App. C |
| Memory | up to 4 pieces = 8 latent frames | App. C |
| Training | 100,000 steps, batch 128 | Sec. 4.1 |
| Data | 500 h, 7,193 episodes, 22 environments | Sec. 4.1 |
| Steps | 16 → 4 with caching → 1 with Flash | Sec. 3.2 |
| Smoothing | Savitzky–Golay, window 21, order 3, at double resolution | App. D.3 |
| Learning rate, w(t) | **not in our extraction** | n/a |

```python
# training on one episode
for k, (z1, a1) in enumerate(pieces):
    t_v = 1 - beta(7, 1).sample() if flash else (t := rand());  t_a = rand() if flash else t
    zt, at = lerp(randn_like(z1), z1, t_v), lerp(randn_like(a1), a1, t_a)
    vz, va = net(zt, at, t_v, t_a, cache=real_past[:k], text=l)
    loss += w * (mse(vz, z1 - z0) + has_actions * mse(va, a1 - a0))

# operation
cache = prefill(real_images)
while True:
    z, a = integrate(net, cache, steps=1)          # while the old piece is still running
    robot.queue(smooth(a))
    cache = append(cache, encode(real_images_since_last()));  drop_oldest(cache)   # z is discarded
```

**Tests for the future code**
1. After each piece, the cache contains only entries of real images.
2. For data without actions, the gradient on the action decoder is 0.
3. The mean of t_video is 0.125.
4. Toy: a point moves in circles with a slightly wrong model. Drift with and without real images over 20 pieces.
5. Measure the latency, not the mean but the 99th percentile, and compare it with the length of a piece.

**Start small.** Test 4, then a joint flow over (future image 32 × 32, action) on Push-T, once with coupled and once with decoupled noise, with one step.

## Check yourself
1. Why does the model still need the film at all, if a blurred one is enough?
2. Which kind of task fails because of the 6.6 seconds of memory?
3. Which of the three camps, pixels, features or nothing, would you bet on for a robot with a small battery? Why?
