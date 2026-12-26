# Diffusion Policy: why averaging good advice crashes the robot

**Paper:** Chi et al., RSS 2023, [arXiv:2303.04137](https://arxiv.org/abs/2303.04137)
**The question:** two demonstrations are both correct. Why is their average wrong, and what should a network predict instead?
**By the end you can:** derive the optimal denoiser for a two-mode action by hand, and explain why the normalising constant vanishes.
**Assumed:** Gaussian likelihood, gradients, feedback control. **Built here:** score functions, denoising, action chunks. Watch [Policies and the one gradient](../../foundations/policy-math.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The crash that minimises the loss

> A robot arm has to get past an obstacle. We record two demonstrations. In one, the operator goes left. In the other, the operator goes right. Both are perfect.
>
> Call the sideways action a. Left is minus one, right is plus one. Now train a network the usual way, with mean squared error. What does it learn?
>
> Let's just compute it. Suppose the network says plus one. Half the time the demonstration agrees, and the error is zero. The other half, the error is two, squared, four. The average loss is two.
>
> Now suppose it says zero, straight into the obstacle. Every demonstration is one unit away. The average loss is one.
>
> So the crash scores better than either correct answer. The optimiser isn't failing. It is doing exactly what we asked. Squared error asks for the conditional mean, and the mean of two good plans is not a good plan.

**On screen:** top view with obstacle and two demo paths. Below it, the loss curve L(a) = ½(a−1)² + ½(a+1)² = a² + 1. A dot slides from a = 1 (loss 2) down to a = 0 (loss 1) while the arm above swings into the obstacle. The two views stay linked.

## 2. Three repairs, and where each one breaks

> What if we predict a distribution instead of a point? Three natural attempts.
>
> First, a mixture of Gaussians. That handles left and right, but we have to choose the number of modes in advance, and real demonstrations don't tell us that number.
>
> Second, chop the action into bins and classify. That works for one dimension. But suppose we want sixteen future steps of a two-dimensional action, with a hundred bins each. The joint table has a hundred to the power thirty-two entries.
>
> Third, and this is the interesting one: learn an energy. Low energy means a good action. The probability is e to the minus energy, divided by a constant Z that makes everything sum to one. Any shape is allowed, with any number of modes.
>
> The trouble is Z. It is an integral over every possible action, and it changes with every observation. We can't compute it, so training has to estimate it from sampled bad actions. The paper traces the instability of implicit behaviour cloning to exactly this estimate.
>
> So here is the state of play. We like the energy. We hate the constant. Can we keep one and lose the other?

**On screen:** three panels, each drawn and then struck through at its failure point. The energy panel survives, with only Z circled in red.

**Source:** Sec. 4.4, Eqs. 6–8. The 100-bin example is ours.

## 3. The constant disappears

> Take the logarithm of the probability. It becomes minus the energy, minus log Z. Now differentiate with respect to the action.
>
> Z depends on the observation. It does not depend on the action, because the action has already been integrated out. So its derivative is zero. It's gone.
>
> What's left is the gradient of the log probability. It's called the score. Think of it as an arrow at every point in action space, pointing toward more plausible actions. If we know the arrows, we can start anywhere and walk uphill, and we never need Z.
>
> But how do we train a network to output arrows, when nobody ever labelled an arrow?

**On screen:** ∇ₐ log p(a|o) = −∇ₐE(o,a) − ∇ₐ log Z(o). The last term is crossed out as the "depends on o only" tag lands on it. Then a 2-D arrow field appears over the obstacle scene.

## 4. Noise gives us the labels

> Take a real action. Add noise that we chose ourselves. Now ask the network: what noise did I add? We know the answer, so this is ordinary supervised learning, with ordinary squared error.
>
> Wait. Squared error is what caused the crash. Why is it safe now?
>
> Go back to our two actions, plus one and minus one. Add Gaussian noise of width sigma, and look at a noisy value, a. Where did it come from? Compare two Gaussian likelihoods. Their ratio is e to the two a over sigma squared. Work out the average clean action from those weights, and you get something very clean: the hyperbolic tangent of a over sigma squared.
>
> Now put numbers in. Say the noisy value is zero point three. With sigma equal to one, the best guess is zero point two nine. The noise is large, both sides are plausible, so the network hedges near the middle. With sigma at one half, the guess is zero point eight three. With sigma at zero point two, it's one, to three decimal places. It has committed to the right.
>
> So the network still predicts a mean. But it's the mean given this noisy sample, at this noise level. Early on, hedging is the honest answer. By the end, the sample itself has chosen a side, and the average is over one mode only.
>
> And what if we start at exactly zero? Then the pull is zero as well. It's a ball balanced on a ridge. The random start and the noise added at each step knock it off, to one side or the other. That is where the choice comes from. The paper names the same two sources: random initialisation, and random sampling.

**On screen:** the curve tanh(a/σ²) sharpening from a gentle slope into a step as σ falls from 1 to 0.2. A marker at a = 0.3 climbs from 0.29 to 0.83 to 1.00. Then 40 particles start from noise and split into two streams.

**Derivation card (hold 6 s):**
- weights: w₊ ∝ exp(−(a−1)²/2σ²), w₋ ∝ exp(−(a+1)²/2σ²), so w₊/w₋ = exp(2a/σ²)
- E[a₀ | a] = (w₊ − w₋)/(w₊ + w₋) = tanh(a/σ²)
- optimal noise prediction: a − tanh(a/σ²)

**Source:** training loss Eq. 5, multimodality Sec. 4.1. The two-point example is ours. It uses the simple "clean + noise" form that matches the paper's Eq. 5.

## 5. The version you would actually code

> The simple picture was: clean action plus noise. Real implementations also shrink the clean action as they add noise, so the total variance stays near one. The amount of signal left at level k is called alpha bar.
>
> At level zero, alpha bar is one: pure action. At level one hundred, it's practically zero: pure noise. The square root of alpha bar multiplies the action, and the square root of one minus alpha bar multiplies the noise.
>
> Training is four lines. Pick a random level. Pick random noise. Mix. Ask the network for the noise.
>
> Now take one step back by hand. Say alpha bar is one half, and our noisy value is zero point three. The two-mode formula, with the shrinking included, gives a clean guess of zero point four zero. So the implied noise is about zero point zero two four. Now rebuild the sample at a cleaner level, with alpha bar at zero point nine. Mostly clean guess, plus a little of that same noise. We land at zero point three nine. A small step to the right, and the next guess will be more confident.
>
> And here is the link to the arrows. The score is minus the predicted noise, divided by the noise scale. The paper writes this without the scale, which is fine for intuition. In code, the scale matters.

**On screen:** the signal and noise coefficients √ᾱ and √(1−ᾱ) as two crossing curves over k. The point 0.3 moves through the three lines of arithmetic to 0.387.

```math
x_k=\sqrt{\bar\alpha_k}\,x_0+\sqrt{1-\bar\alpha_k}\,\varepsilon,\qquad \nabla_{x_k}\log p(x_k\mid o)=-\frac{\mathbb E[\varepsilon\mid x_k,o]}{\sqrt{1-\bar\alpha_k}}
```

**Source:** standard DDPM/DDIM form. The paper's Eqs. 3 and 5 write the unscaled version x₀ + ε. The worked step is ours.

## 6. From one number to a plan

> A robot needs more than one number. There's a second trap here. Suppose we sample a fresh action every step. At one step we sample left. At the next, right. Each choice is valid, and the arm shivers in front of the obstacle.
>
> So don't sample an action. Sample a whole sequence, and denoise it together. Left at step one is now tied to left at step two.
>
> The paper uses three horizons. Look at the last two observations. Predict sixteen future actions. Execute eight, then throw the rest away and plan again. If you know model predictive control, this is the same receding-horizon habit. The difference is that no explicit model or cost is being optimised. The plan is sampled from what demonstrators did.
>
> Eight is a compromise. Execute more, and the motion is consistent but slow to react. Execute less, and it reacts quickly but can start to dither. In their ablation, eight was best for most tasks.
>
> One more design choice. The images are a condition, not something to denoise. So the vision network runs once per plan, and only the small action network runs repeatedly.

**On screen:** a timeline with 2 observation ticks, 16 predicted ticks and 8 solid executed ticks. The window slides forward by 8. Beside it, a one-step sampler jitters left and right.

**Source:** Sec. 2.3; defaults are for the CNN variant (Tables 7–8); ablation Sec. 5.3.

## 7. What kind of policy is this?

> Let's place this in the language of policies. A Gaussian policy gives you a formula for log pi. You can evaluate it, and differentiate it.
>
> This policy gives you no such formula. You can sample from it, by denoising. You can get the slope of log pi, the score. But the value of log pi itself isn't available cheaply.
>
> For cloning, that doesn't matter. The denoising loss stands in for maximum likelihood, and every demonstration has weight one.
>
> For reinforcement learning, it matters a lot. PPO needs the ratio of new to old probabilities, and we've just said we can't compute them directly. So you can't take this policy and simply switch on PPO. Later work gets around that, for example by treating every denoising step as a small Gaussian policy of its own, since each of those steps does have a formula.

**On screen:** a table with three columns: "sample", "slope of log π", "value of log π". Gaussian gets three ticks. Diffusion gets two ticks and a cross.

**Source:** our framing, using Sec. 4.4 for the score. The per-step idea is from DPPO (Ren et al., 2024).

## 8. Does it fit inside a control loop?

> Now the question a latency-minded engineer asks first. If every action needs a hundred network passes, how does this run on a robot?
>
> They train with one hundred noise levels, but use a deterministic sampler, DDIM, that skips most of them. With ten passes, they report about a tenth of a second on an RTX 3080.
>
> Do the budget. In their real-robot test, actions come at ten hertz, and each chunk executes six of them. That's six tenths of a second of motion. Inference takes about one tenth. The chunk pays for the compute. The ten hertz commands are then interpolated to a hundred and twenty-five hertz for the arm.
>
> There's a subtle finding here. Most cloning work preferred velocity commands. This policy does better with position commands. An error in velocity integrates over time. An error in position does not. And with position commands, performance held up with delays of up to four steps.
>
> As a sanity check, they take a linear system, with an expert that applies minus K times the state. For a one-step horizon, the ideal denoiser converges to exactly minus K times the state. When the right answer is a linear feedback law, diffusion gives you that law back.

**On screen:** a budget bar with 0.1 s of inference inside a 0.6 s chunk. Then two drifting errors, velocity (growing ramp) against position (flat offset). Then a = −Ks as the fixed point of the denoising arrows.

**Source:** Secs. 3.4, 4.2, 4.5, 5.3, 6.1 (real Push-T uses Ta = 6). Note: the appendix lists 16 inference steps for real-world tasks, while Sec. 3.4 says 10.

## 9. Evidence, read carefully

> Across fifteen tasks from four benchmarks, the reported average improvement is forty-six point nine percent. Read the fine print: that compares the best diffusion variant with the best baseline on each task. It's a fair summary of potential, not a promise for one fixed configuration.
>
> The real-robot test is pushing a T-shaped block onto a target. The end-to-end policy succeeds ninety-five percent of the time, with an overlap of zero point eight. The human demonstrator reaches zero point eight four.
>
> And a detail worth remembering: in that test, the vision encoder trained end to end beat both frozen pretrained encoders they tried.

**On screen:** Push-T outline with overlap filling to 0.80 against a 0.84 human line. The "best variant vs best baseline" note stays visible beside 46.9%.

**Source:** Table 6, App. B.2.

## 10. What it doesn't solve

> Diffusion fixes how we represent the demonstrations. It does not fix the demonstrations. If nobody showed a recovery, the policy has no reason to know one. This is still behaviour cloning.
>
> It also costs more compute than a single forward pass, and chunking hides that delay rather than removing it. If something moves in the middle of a chunk, the robot is briefly working from old information.
>
> But the central idea travels far. Don't ask a network for the answer when there are many answers. Ask it which way is better from here, and take several small steps. Pi-zero takes that idea, straightens the path, and attaches it to a vision-language model. That's a later video.

**On screen:** the opening obstacle scene returns. The red mean path fades and the two green streams remain.

**Source:** Sec. 9.

## Maths sheet

**M1. Squared error gives the mean.** d/dc E[(a − c)²] = −2(E[a] − c) = 0, so c* = E[a | o].

**M2. The score has no Z.** log p(a|o) = −E(a,o) − log Z(o), and ∇ₐ log Z(o) = 0.

**M3. The two-mode denoiser with scaling.** For x₀ = ±1 with equal probability:

```math
\mathbb E[x_0\mid x_k]=\tanh\!\Big(\frac{\sqrt{\bar\alpha_k}\,x_k}{1-\bar\alpha_k}\Big),\qquad \varepsilon^*=\frac{x_k-\sqrt{\bar\alpha_k}\,\mathbb E[x_0\mid x_k]}{\sqrt{1-\bar\alpha_k}}
```

**M4. Schedule** (squared cosine, s = 0.008, K = 100):

```math
f(k)=\cos^2\!\Big(\frac{k/K+s}{1+s}\cdot\frac{\pi}{2}\Big),\quad \beta_k=\min\!\Big(1-\frac{f(k)}{f(k-1)},\,0.999\Big),\quad \bar\alpha_k=\prod_{i\le k}(1-\beta_i)
```

Values to test against: ᾱ₁ = 0.9994, ᾱ₁₀ = 0.9721, ᾱ₅₀ = 0.4938, ᾱ₉₀ = 0.0241.

**M5. Loss:** L = E over (o, A₀), k, ε of ‖ε − ε_θ(o, √ᾱₖ A₀ + √(1−ᾱₖ) ε, k)‖².

**M6. Sampling step, DDPM** (αₖ = 1 − βₖ, with no noise at k = 1):

```math
x_{k-1}=\frac{1}{\sqrt{\alpha_k}}\Big(x_k-\frac{\beta_k}{\sqrt{1-\bar\alpha_k}}\,\varepsilon_\theta\Big)+\sqrt{\tfrac{1-\bar\alpha_{k-1}}{1-\bar\alpha_k}\beta_k}\;z
```

**M7. Sampling step, DDIM** (jump from k to any j < k, no noise):

```math
\hat x_0=\frac{x_k-\sqrt{1-\bar\alpha_k}\,\varepsilon_\theta}{\sqrt{\bar\alpha_k}},\qquad x_j=\sqrt{\bar\alpha_j}\,\hat x_0+\sqrt{1-\bar\alpha_j}\,\varepsilon_\theta
```

## Build sheet

**Shapes** (Push-T images; B = batch): images [B, 2, 3, 96, 96] cropped to 84; low-dim state [B, 2, D_s]; actions [B, 16, D_a]; output has the same shape as the actions.

| Setting | Value | From |
|---|---|---|
| To / Tp / Ta | 2 / 16 / 8 (real Push-T: Ta = 6) | Table 7 |
| Levels, train / inference | 100 / 100 in sim, 100 / 16 real (Sec. 3.4 says 10) | App. A |
| Optimiser settings | lr 1e-4, weight decay 1e-6 (CNN), cosine with 500 warm-up steps | Table 7, App. A |
| Batch | 256 state-based, 64 image-based | App. A |
| Action scaling | each dimension to [−1, 1] by min and max | App. A |
| Vision | ResNet-18 from scratch, spatial softmax, GroupNorm | Sec. 3.2 |
| Optimiser type, EMA decay, padding at episode ends | **not stated in the paper**: check the released code | n/a |

```python
def train_step(obs, A0):                      # A0: [B, Tp, Da], scaled to [-1, 1]
    k   = randint(1, K, size=B)
    eps = randn_like(A0)
    Ak  = sqrt(abar[k]) * A0 + sqrt(1 - abar[k]) * eps      # abar[k] broadcast to [B,1,1]
    return mse(eps_net(Ak, k, encode(obs)), eps)

def act(obs):
    c, A = encode(obs), randn(1, Tp, Da)      # the encoder runs once
    for k, j in pairs(ddim_steps):            # e.g. (100,90), (90,80) ... (10,0)
        e  = eps_net(A, k, c)
        x0 = clip((A - sqrt(1 - abar[k]) * e) / sqrt(abar[k]), -1, 1)
        A  = sqrt(abar[j]) * x0 + sqrt(1 - abar[j]) * e
    return unscale(A[:, To-1 : To-1+Ta])      # the window starts at the oldest observation
```

The slice in the last line follows the common convention that the predicted window lines up with the first observation. Confirm it in the released code before relying on it.

**Tests for the future code**
1. Plug the exact denoiser from M3 into the sampler. 20,000 samples should split about 50/50 between −1 and +1. We ran this: DDPM with 100 steps and DDIM with 10 both do. A few DDIM samples (about 0.3%) stop between the modes.
2. One DDIM step from x = 0.3, ᾱ 0.5 → 0.9 gives 0.3875.
3. Train the network on that two-point data and compare it with M3 on a grid.
4. Replace the denoising loss with plain MSE. The output should collapse to 0.

## Check yourself
1. With three demos at −1, +1, +1, what does squared error predict? Does it hit the obstacle?
2. Why is it safe for the denoiser to output an average when σ is large?
3. You raise Ta from 8 to 16 on a robot catching a rolling ball. What improves, and what breaks?
