# World Models: training inside your own dream

**Paper:** Ha, Schmidhuber, 2018, [arXiv:1803.10122](https://arxiv.org/abs/1803.10122)
**The question:** can an agent learn a skill entirely inside a simulation that it learned itself?
**By the end you can:** build the V-M-C split, write the mixture-density loss, evolve a controller with 867 numbers, and explain why a dream needs noise.
**Assumed:** VAEs, LSTMs, Gaussians. **Built here:** latent dynamics, mixture density networks, evolution strategies, model exploitation.

Lines starting with `>` are narration, spoken word for word.

## 1. The racing driver doesn't wait for the picture

> A racing car comes out of a bend at two hundred kilometres an hour. What the driver sees is already past. The light has to be processed, the hand has to move. If they only reacted to the image, they'd be in the gravel.
>
> So what do they do? They have a model in their head. They know how the car behaves, and they steer according to what's about to happen.
>
> The idea is ancient. We don't act on the world. We act on our idea of it.
>
> In twenty eighteen, two researchers built this quite literally. An agent that first learns how its world works. And then practises in this idea of the world, with its eyes closed, so to speak. It's a small paper with small games. But almost everything in this cluster grew out of it.

**On screen:** a car in a bend. The seen position (grey) lies behind the true one (blue). A thought bubble shows the next second, in advance.

**Source:** Sec. 1. The car example is ours, in the spirit of the paper's baseball example.

## 2. Why not just learn everything at once?

> A picture from the game has sixty-four by sixty-four pixels in colour. Twelve thousand numbers. The agent decides on three: steering, gas, brake. And the feedback is a score at the end.
>
> If you train a large network on that signal, millions of parameters are hanging on one single thin wire. Which of them was to blame for the crash in the fifth bend? That's called the credit assignment problem, and it gets worse with every parameter.
>
> Yet there's plenty of other information. Every image contains twelve thousand numbers to learn from. Every pair of images shows how the world works. None of that needs a reward.
>
> So divide the work. The large part learns from the images, without a reward. And only a tiny part learns from the score. How tiny? Let's see.

**On screen:** a thick stream of pixels and a thin wire labelled "reward". The large network is attached to the stream, a small box to the wire.

**Source:** Secs. 1, 2.3.

## 3. V: seeing

> The first part is called V, for vision. A variational autoencoder. It squeezes the image into thirty-two numbers, and then has to draw it again from those.
>
> You know the principle. What's not in the thirty-two numbers is lost. So they have to contain what makes the images different: the curve of the road, the position of the car.
>
> The data comes from an agent that drives at random. Ten thousand runs. No talent is needed for that. It's only supposed to see what this world looks like.
>
> And one weakness is built in here. V learns what makes up many pixels. Not what's important for driving. The authors report that in the shooting game, it carefully draws the brick wall, and on the race track, it misses some details of the road. Remember that. The question of what a model should keep will be with us until the last paper of this cluster.

**On screen:** the image → a column with 32 sliders → a slightly blurred copy. Moving one slider bends the road.

```math
\mathcal L_V=\|x-\hat x\|^2+D_{KL}\big(\mathcal N(\mu(x),\sigma^2(x))\,\|\,\mathcal N(0,I)\big),\qquad z\in\mathbb R^{32}
```

**Source:** Secs. 2.1, 3.2, 7, App. A.1 (4,348,547 parameters, one epoch).

## 4. M: predicting

> The second part is M, for memory. It's a recurrent network. It gets the current code and the action, and predicts the next code.
>
> But the future is open. In the shooting game, a monster may shoot in the next moment, or it may not. If the network predicts a single value with squared error, it says: half a fireball. You know this mistake by now.
>
> So it predicts a distribution. A mixture of five Gaussian bells for each number. One can stand for "shoots", another for "doesn't shoot". The training: maximise the probability of what really came next.
>
> The memory of the network, two hundred and fifty-six numbers, is worth just as much as the prediction. It sums up what's happened so far, in order to say what's coming. Whoever reads this memory knows something about the future, without having to calculate it.

**On screen:** the time chain z_t, a_t → LSTM → five bells → z_{t+1}. Two bells separate: "shot" and "no shot".

```math
P(z_{t+1}\mid a_t,z_t,h_t)=\sum_{k=1}^{5}\pi_k\,\mathcal N(z_{t+1};\mu_k,\sigma_k^2),\qquad \mathcal L_M=-\log P(z_{t+1}\mid\cdot)
```

**Source:** Sec. 2.2, App. A.2 (diagonal; 256 hidden units for racing, 512 for Doom).

## 5. C: acting with 867 numbers

> And now the third part, the controller. The policy. It gets thirty-two numbers from V, and two hundred and fifty-six from M. It outputs three. A single matrix, plus three offsets.
>
> Do the sum. Two hundred and eighty-eight times three is eight hundred and sixty-four. Plus three: eight hundred and sixty-seven. That's the entire driver. Behind it there are almost five million parameters, which only see and predict.
>
> It's a deterministic policy. No distribution, no log probability. So how do you train it? With so few numbers, you don't even need a gradient. You can breed it.
>
> Draw sixty-four sets of numbers from a Gaussian bell. Let each of them drive. Keep the best ones. Move and stretch the bell so that it fits them. Repeat that. That's evolution, in a version that also learns the shape of the bell. You know it as a cousin of the cross-entropy method from Q T Opt. Only here, it isn't searching for an action. It's searching for a whole driver.

**On screen:** the matrix 3 × 288 plus 3, small in front of two large blocks V and M. Then the bell of 64 points wandering over a landscape and stretching.

```math
a_t=W_c\,[z_t\;h_t]+b_c,\qquad 3\cdot(32+256)+3=867
```

**Source:** Secs. 2.3, 2.4, 3.2, App. A.4 (CMA-ES; population 64, each averaged over 16 runs).

## 6. How much is the memory worth?

> The race track counts as solved if you average nine hundred points over a hundred races. Nobody had managed that until then.
>
> If the driver only gets the image from V, it reaches six hundred and thirty-two. It wobbles, and it leaves the track in sharp bends. It sees where it is, but not where it's going.
>
> With the memory from M: nine hundred and six. The same tiny controller. It takes the bends smoothly.
>
> In this experiment, nothing at all was dreamed yet. The model of the world was only used as an eye with a sense of time. So already here, you get something out of it: representations. Good predictions make good features. This thought will return, in V-JEPA.

**On screen:** two lines on the track: one wobbling, one smooth. The bars 632 ± 251 and 906 ± 21, with a line at 900.

**Source:** Table 1, Sec. 3.3.

## 7. In the dream

> Now the actual experiment. The game: dodge fireballs. M is given one more output: am I dead? And now you have everything you need for a game. A state, a transition, an end. So you can switch off the real game.
>
> The controller never sees an image from the game any more. It plays in M. M invents fireballs, and the controller dodges them. Generation after generation.
>
> Then the test. Put it into the real game. You need seven hundred and fifty steps to have solved it. It survives for about eleven hundred.
>
> Pause for a moment on what's happened. An agent has learned a skill in a world that exists only as the memory of a neural network. And the skill was real.

**On screen:** left, the real game, being switched off. Right, the blurry dream, in which the figure practises. Then the switch back, and the survival counter: 1092.

**Source:** Secs. 4.1–4.4, App. A.5 (1092 ± 556 at τ = 1.15).

## 8. The dream that cheats

> But it only worked at the second attempt. In the first, the controller discovered something. There was a way of moving, to and fro, at which the monsters in the dream never shot. In the dream, it was immortal. In the real game, it died straight away.
>
> We know this pattern. Whoever optimises finds the errors in the model. With C Q L it was the critic, with Eureka the reward. Here, it's an entire world.
>
> The countermeasure is surprising: make the dream worse. There's a dial, the temperature. It makes the predictions more random. Turned down to zero point one, everything in the dream is predictable. The controller gets over two thousand points there, and in reality, a hundred and ninety-three. Worse than pure chance.
>
> Turned up to one point one five: in the dream, only nine hundred. In reality, eleven hundred. A dream that's more uncertain than the world makes you robust. That's domain randomisation, invented from the other side. And if you turn it up too far, nothing works at all any more.

**On screen:** the table as two curves over the temperature: dream falling from 2086 to 732, reality rising from 193 to 1092 and dropping to 753. The monsters fall silent at τ = 0.1.

```math
\pi_k\leftarrow\frac{\pi_k^{1/\tau}}{\sum_j\pi_j^{1/\tau}},\quad \sigma_k^2\leftarrow\tau\sigma_k^2:\qquad (0.9,0.1)\ \xrightarrow{\ \tau=0.1\ }\ (1,\;3\cdot10^{-10})
```

**Source:** Sec. 4.5, Table 2 (random play: 210). The example with 0.9 and 0.1 is ours: a shot with 10% probability practically never comes.

## 9. What was missing

> The worlds were small. A random player was enough to collect the data. In a more difficult game, a random player never even gets to see the second room. The authors describe the remedy, but don't carry it out: collect with the agent, improve the model, practise, collect again. In a loop.
>
> And the controller learned through evolution. That works with a thousand numbers. Not with a million.
>
> But look again. M is a neural network. You can differentiate through it. Why breed, if you could calculate, for every action, how it changes the future? That's precisely the next paper. It's called Dreamer.

**On screen:** the loop collect → model → practise → collect, dashed. Then a gradient arrow running backwards through the dream chain.

**Source:** Secs. 5, 7; see [Dreamer](dreamer.md).

## Maths sheet

**M1. Mixture density.** −log Σ_k π_k N(z; μ_k, σ_k²), computed with logsumexp. One mixture per component of z (diagonal).

**M2. Temperature.** As in section 8. τ → 0: only the most likely component, and without spread.

**M3. CMA-ES.** Sample θ_i ~ N(m, s²C), weight the best ones, update m, C and s. Needs only the ranking of the scores. O(n²) memory: 867² ≈ 750,000 numbers.

**M4. Policy.** Deterministic, linear in (z, h). No log π, no policy gradient; the score function acts at the level of the parameters: ∇_m E[F] = E[F·Σ⁻¹(θ − m)].

**M5. Exploitation.** For the learned dynamics p̂, max_π J_p̂(π) ≥ J_p̂(π*), and the gap |J_p̂ − J_p| grows with how far π leaves the training data.

## Build sheet

| Setting | Value | From |
|---|---|---|
| V | convolutional VAE, 64 × 64 × 3, z = 32 (Doom: 64), L2 + KL, 1 epoch | App. A.1 |
| M | LSTM 256 (Doom: 512), 5 Gaussians, 20 epochs | App. A.2 |
| C | linear; 867 (Doom: 1,088) parameters | Secs. 3.2, 4.2 |
| Input of C in Doom | z, h and the LSTM's cell state c | App. A.3 |
| Data | 10,000 random runs | Sec. 3.2 |
| CMA-ES | population 64, 16 runs each, test of the best over 1,024 runs every 25 generations | App. A.4 |
| Generations | 1,800 for racing: average 900.46 | App. A.4 |
| Death in the dream | if the predicted probability is above 50% | App. A.2 |
| Learning rates, batch | **not in our extraction** | n/a |

```python
def dream_rollout(theta, tau):
    z, h, score = z0(), lstm.zero(), 0
    while score < 2100:
        a = tanh(W(theta) @ cat(z, h.h, h.c))            # Doom: no bias
        out, h = lstm(cat(z, a), h)
        logpi, mu, logsig, p_dead = mdn(out)
        k = categorical(softmax(logpi / tau))
        z = mu[k] + exp(logsig[k]) * sqrt(tau) * randn()
        score += 1
        if p_dead > 0.5: break
    return score

es = CMAES(1088, sigma0, popsize=64)
while True:
    thetas = es.ask()
    es.tell(thetas, [-mean(dream_rollout(t, 1.15) for _ in range(16)) for t in thetas])
```

**Tests for the future code**
1. The parameters: 867 and 1,088.
2. The mixture loss for one component equals the Gaussian log-likelihood.
3. τ = 0.1 turns (0.9, 0.1) into practically (1, 0).
4. Fit M to a 1-D world with a random jump of ±1: two components end up on both sides.
5. Reproduce the shape of Table 2 on the toy: dream score falls with τ, real score has a maximum in between.

**Start small.** Test 5 with a one-dimensional dodging game. A dream, a dial, a curve with a maximum.

## Check yourself
1. Why must C be so small here? What would happen with a million parameters?
2. At τ = 0.1, the monsters fall silent. Explain that with the formula.
3. In which respect is the temperature like domain randomisation, and in which isn't it?
