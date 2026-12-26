# Genie: finding the joystick in videos that never had one

**Paper:** Bruce et al. (Google DeepMind), ICML 2024, [arXiv:2402.15391](https://arxiv.org/abs/2402.15391)
**The question:** can you learn a playable world from raw internet video, when nobody recorded which buttons were pressed?
**By the end you can:** build a latent action model, generate frames with masked prediction, and measure controllability.
**Assumed:** VQ-VAE, transformers. **Built here:** latent actions, spatiotemporal attention, MaskGIT, the ΔPSNR metric. Watch [UniSim](unisim.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The controller outside the picture

> On the internet, there are hundreds of thousands of hours of people playing computer games. A little figure runs, jumps, climbs. You can see everything that happens. Except for one thing: the hands on the controller.
>
> If you'd known which button was pressed when, you'd have the perfect training data for a simulator. Image, button, next image. But nobody recorded it.
>
> The usual reaction is: then this data is useless. Collect new data, with buttons.
>
> This paper says: wait. If the figure has jumped, then somebody pressed "jump". The button's in the video. You just have to find it. And if you find it, then every video in the world becomes a world that you can play in.

**On screen:** a platform game. The figure jumps. Below it, a greyed-out controller with a question mark. Then a button lights up, because the picture gives it away.

**Source:** Sec. 1 (over 200,000 hours of public gaming videos; filtered down to 30,000 hours).

## 2. A bottleneck with eight exits

> How do you find something that nobody has named? You build a bottleneck.
>
> One network sees the past, and also the next image. It's allowed to pass on a single message about what has changed. A second network only gets the past and the message. From these, it has to draw the next image.
>
> How large may the message be? If it's large, the first network simply describes the whole image. Then the message isn't an action, but a photo. So it's made as small as possible. A choice from eight options. Three bits.
>
> What do you put into three bits, if you want to help the other one? Not the clouds. It can guess those. Not the colour of the wall. It's already seen that. What it can't know is what the player decided. Left, right, jump. So precisely that ends up in the message. Not because somebody asked for it, but because there's nothing more useful.

**On screen:** two boxes with a narrow tube. Large objects ("clouds", "wall") don't fit, and are sent back. Eight small coloured balls fit. One of them turns out to be "jump".

```math
a_t=\text{VQ}\big(E(x_{1:t+1})\big)\in\{1,\dots,8\},\qquad \min\|D(x_{1:t},a_{1:t})-x_{t+1}\|^2,\qquad \log_2 8=3\ \text{bits}
```

**Source:** Sec. 2.1, Table 5 (latent action model with 300M parameters). The formula is simplified.

## 3. What are they called?

> Afterwards, you've got eight buttons without labels. Which one is "left"? You have to try them out. Take any image, press button three, and look.
>
> And here's the surprise. Button three means the same everywhere. In a game with a knight, in one with a frog, in a hand drawing. The figure goes to the right. Nobody demanded this consistency. It arises because the same decoder has to make do with the same eight messages for all games.
>
> When it's finished, the network that found the messages is thrown away. Only the table with the eight buttons stays. From now on, the person presses.
>
> Do you remember GR00T? The latent actions there come from exactly this idea. Only that it's not a game any more, but human hands.

**On screen:** four completely different scenes, the same button, the same movement. Then the encoder disappears, and a human finger takes its place.

**Source:** Secs. 2.1, 3.2, Figs. 10–13. In operation, only the codebook is kept.

## 4. Images as tokens

> Now the rest. Images are too large for a transformer. So another codebook. Each little tile of four by four pixels, across several frames, becomes one token out of a thousand and twenty-four. An image has about nine hundred and twenty tokens. Sixteen images: nearly fifteen thousand.
>
> If each token looks at every other one, that's two hundred million pairs. In every layer.
>
> But is that necessary? A tile at the top left in image three rarely needs to know what was at the bottom right in image nine. So they split the attention. First, all tiles look at each other within the same image. Then each tile looks back in time, only at itself.
>
> Do the sums: fourteen million instead of two hundred and seventeen. About sixteen times less. And the main part now only grows linearly with the number of images. Without this trick, video would be unaffordable.

**On screen:** a cube of tokens (time × height × width). First, a slice lights up (space), then a rod (time). The counter: 217 M → 13.8 M.

```math
(16\cdot920)^2=2.17\cdot10^8\quad\longrightarrow\quad 16\cdot920^2+920\cdot16^2=1.38\cdot10^7
```

**Source:** Sec. 2, Fig. 4, Table 7. The token count (40 × 23 tiles for 160 × 90 pixels) and the sums are ours.

## 5. Filling in the gaps

> Now the model that continues the game. It gets the past tokens and the button. It's supposed to output the nine hundred and twenty tokens of the next image.
>
> One by one, like text? That'd be nine hundred and twenty passes per image. Instead, all at once, and then in rounds. The next image begins completely covered. The model guesses every tile. Some it's certain of: the sky, the ground. They're kept. The rest is covered again, and guessed anew, now with more context. After twenty-five rounds, the image is finished.
>
> It's like a crossword puzzle. You begin with the easy words, and they help you with the hard ones.
>
> The training fits that: cover a random part, at least half, and have it filled in. Cross-entropy. Ten billion parameters, the biggest part of the whole. It's called the dynamics model, and it's trained on nine hundred and forty billion tokens.

**On screen:** a covered image that becomes clear in 25 rounds. First sky and ground, last the figure. The counter 920 against 25.

```math
\mathcal L=-\sum_{i\in\text{masked}}\log p_\theta\big(z_{t+1}^{(i)}\mid z_{1:t},\,a_{1:t},\,z_{t+1}^{\text{visible}}\big)
```

**Source:** Sec. 2.1, Sec. 3 (MaskGIT; masking rate uniform between 0.5 and 1; 25 rounds; temperature 2), Table 12.

## 6. Does it really listen?

> How do you measure whether a world is controllable? The picture quality doesn't tell you. A film that ignores you can be beautiful.
>
> So a new measure. Take a real video. Let the model redraw it, with the actions that it itself has found in the video. Compare it with the original. Then once more, but with random buttons. That should fit worse.
>
> The difference between the two is the influence of the buttons. If it's zero, then it doesn't matter what you press. The larger, the more it listens. They state it in decibels.
>
> With this measure, they make a decision. Should the action finder look at the raw pixels, or at the compressed tokens? With tokens, the images are minimally prettier. But with pixels, it listens much better: one point nine instead of one point three. So pixels. If you only have a measure for beauty, you make the wrong choice.

**On screen:** the original in the middle. Left, the redrawing with the right buttons, right, with random ones: the figure ends up somewhere else. The difference as a bar.

```math
\Delta_t\text{PSNR}=\text{PSNR}(x_t,\hat x_t)-\text{PSNR}(x_t,\hat x'_t),\qquad \text{PSNR}=10\log_{10}\frac{1}{\text{MSE}}
```

**Source:** Sec. 3 (t = 4), Table 2 (platform games: 1.91 against 1.33; image quality FVD 40.1 against 38.8).

## 7. From the game to the arm

> Does this also work with robots? They take a large collection of robot videos, and throw the motor commands away. On purpose. Then the same method, two and a half billion parameters.
>
> And again, it finds consistent actions. Arm down, arm up, arm to the left. In a scene that it's never seen, with a bag of crisps that crumples when it's touched.
>
> That matters for us. It means: from videos of robots without a log file, or from videos of people, you can extract something that behaves like a command.
>
> It has a limit, of course. Eight buttons are plenty for a jumping frog. For a hand with twenty joints, they aren't.

**On screen:** a robot arm in three images: "down", "up", "left", always with the same button in different scenes.

**Source:** Sec. 3.2, Fig. 13 (FVD 82.7). The remark about twenty joints is ours.

## 8. Learning a policy from watching

> And now the step to the policy. Somebody plays a game really well. We only have the video. The action finder labels every image: button five, button five, button two.
>
> Then ordinary imitation. A policy learns: with this image, button five. It's a choice from eight options, so a categorical distribution, with a log probability. Trained with cross-entropy.
>
> But the real game doesn't know button five. It knows "jump". So you need a translation. For that, a few recordings with real buttons are enough. Look at what was really pressed when the finder says five, and write it down in a table.
>
> The result: with only two hundred labelled examples, this policy is as good as one that was given all the real buttons. Two hundred examples are a minute of playing. The rest came from watching.

**On screen:** the expert's video gets coloured button labels. Then the small dictionary, 5 → "jump", filled in with 200 examples. The two curves meet.

```math
\pi(\tilde a\mid x)\ \text{from videos},\qquad p(a\mid\tilde a)\ \text{from 200 labelled examples},\qquad \pi(a\mid x)=\sum_{\tilde a}p(a\mid\tilde a)\,\pi(\tilde a\mid x)
```

**Source:** Sec. 3.3, App. E, Fig. 15 (CoinRun). The sum is our way of writing the mapping.

## 9. One image per second

> Is it a game? Not really. It creates about one image per second. It remembers sixteen images. Whatever happened before that is gone. And sometimes, it simply invents things.
>
> But the idea has spread. Newer versions run in real time, in three dimensions. And the latent actions have become a tool of their own, in robot models.
>
> The big thought is: an action isn't something that has to be recorded. It's whatever is left over when you subtract everything that was predictable.
>
> And there's a question that Genie leaves open. Does a model of the world really have to paint every pixel? For playing, yes. For planning, perhaps not. That's the next paper.

**On screen:** the equation in words: "next image − what was predictable = action". Then an image, in which more and more pixels go out, until only the essentials are left.

**Source:** Sec. 5; see [V-JEPA 2](v-jepa-2.md). The remark on newer versions refers to Genie 2 and 3, which aren't part of this paper.

## Maths sheet

**M1. Information bound.** I(a_t; x_{t+1} | x_{1:t}) ≤ log₂|A| = 3 bits per step.

**M2. VQ.** a = argmin_k ‖e − c_k‖; the gradient is passed straight through; codebook and commitment losses, as in the VQ-VAE.

**M3. Identifiability.** The codes are only determined up to a permutation. And "action" includes everything unpredictable: camera movements and enemies as well.

**M4. MaskGIT.** In round r, the share γ(r/R) of tokens with the lowest confidence is covered again, with γ falling from 1 to 0.

**M5. PSNR.** An increase of the squared error by the factor 1.55 lowers the PSNR by 1.9 dB: that's the size of Genie's ΔPSNR.

**M6. Policy.** Categorical over latent actions, log π exact.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Data | 6.8M clips of 16 s, 10 images per second, 160 × 90 | Sec. 3 |
| Tokeniser | 200M parameters, 1,024 codes, tiles of 4, 32-D | Sec. 3, Table 7 |
| Action finder | 300M, 8 codes, tiles of 16, 32-D, 20 layers, 1,024 wide | Sec. 3, Table 5 |
| Dynamics | 10.1B, 48 layers, 36 heads, 5,120 wide | Table 12 |
| Training | batch 512, 125,000 steps, 256 TPUv5p, learning rate 3e-5 | Sec. 3.1, Table 9 |
| Sequence | 16 images | Sec. 3 |
| Sampling | 25 rounds, temperature 2 | Sec. 3 |

```python
# 1. tokeniser alone; 2. together:
a = lam.encode(x)                           # [B, T-1], sees the next image
L_lam = mse(lam.decode(x[:, :-1], a), x[:, 1:]) + vq_loss
z = tok.encode(x)
m = rand(B, T-1, N) < uniform(0.5, 1)
logits = dyn(where(m, MASK, z[:, 1:]), z[:, :-1], sg(lam.codebook[a]))
L_dyn = cross_entropy(logits[m], z[:, 1:][m])

# playing
z = tok.encode(first_image)
while True: z = append(z, maskgit(dyn, z, button(), rounds=25)); show(tok.decode(z[-1]))
```

The stop-gradient on the actions follows the paper's description that the action model is trained from pixels with its own loss; check Sec. 2.1 for the details.

**Tests for the future code**
1. A toy game with four directions and four codes: each code corresponds to exactly one direction (up to permutation).
2. The same with 256 codes: the codes get redundant, or carry other things.
3. Moving clouds in the background: do they end up in the code? They shouldn't, if they're predictable.
4. ΔPSNR = 0 if you disconnect the action input.
5. Attention: 1.38e7 against 2.17e8 pairs.

**Start small.** Test 1, with a square on a 16 × 16 field. That's one page of code, and it's fascinating to watch.

## Check yourself
1. In a game with an enemy that moves at random, what happens to your eight codes?
2. Why is the action finder allowed to see the next image, but the dynamics model isn't?
3. How would you extend latent actions to a hand with 20 joints?
