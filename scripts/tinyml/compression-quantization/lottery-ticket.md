# The lottery ticket hypothesis: the winners were there from the start

**Paper:** Frankle and Carbin (MIT), ICLR 2019, [arXiv:1803.03635](https://arxiv.org/abs/1803.03635)
**The question:** if 90% of a trained network is superfluous, why can't you train the remaining 10% straight away?
**By the end you can:** run iterative pruning with rewinding, design the decisive control experiment, and say where the hypothesis holds.
**Assumed:** pruning, initialisation. **Built here:** masks versus values, control experiments, the role of learning-rate warmup. Watch [Deep Compression](deep-compression.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. A riddle

> Deep Compression left us with a riddle. Train a large network. Throw away ninety percent of the connections. It works just as well.
>
> So the small one's enough! Then you could save yourself the large one. Build the small one straight away, with exactly these connections, and train it from the beginning.
>
> People tried that. It doesn't work well. It learns more slowly, and in the end, it's worse. The same wiring, the same data. So the received wisdom was: you need the big one for learning. The surplus is what makes the training easy.
>
> But there's something odd about this experiment. A detail that seemed unimportant. When they built the small network again, they rolled the dice for new starting values.

**On screen:** a large network, pruned, works. The same small network, trained from the beginning, limps. A magnifying glass over the starting values: a dice, rolling.

**Source:** Sec. 1.

## 2. The change

> So here's the experiment. Roll the dice for the starting values, and write them down. All of them. Train the large network. Look at which connections have become large at the end. The others are cut.
>
> And now, wind back. Every surviving connection gets back exactly the value that it had at the very beginning. Not a new one. Its own. As if the training had never taken place.
>
> Then train this small network.
>
> It learns. Just as well as the large one. Often faster, and sometimes even better. With ten or twenty percent of the connections, or fewer.
>
> So it wasn't just the size. It was the combination: this wiring, with precisely these starting values. The authors call such a small network a winning ticket.

**On screen:** four pictures: dice → training → cut → rewind (an arrow that goes all the way back). Then two learning curves: the large and the small one, the small one ahead.

```math
\theta_0\ \xrightarrow{\text{train }j}\ \theta_j\ \xrightarrow{\text{prune}}\ m\ \xrightarrow{\text{rewind}}\ f(x;\,m\odot\theta_0)
```

**Source:** Sec. 1 (steps 1–4).

## 3. Why a lottery?

> The picture behind it. Imagine you want to win the lottery. One ticket: poor chances. A million tickets: a far better one.
>
> A large network is a huge pile of tickets. In it, there are an incredible number of small networks, all intertwined with each other. Each one with random starting values. Most are duds. But with so many, it's likely that somewhere, there's one whose values happen to be favourable.
>
> The training, according to this view, doesn't build the solution from nothing. It finds the one that was already lucky, and makes it strong. The rest are blanks that were bought along with it.
>
> That'd explain why larger networks are easier to train. Not because they need the room. But because they've got more tickets.
>
> Mind you: that such tickets exist is the hypothesis, and it's been tested. That training itself picks out the winners, the authors expressly call a conjecture. They didn't show that.

**On screen:** a dense network, in which small sub-networks light up one after the other, in grey. One lights up gold. Then the comparison: few tickets, many tickets.

```math
\exists\,m\in\{0,1\}^{|\theta|}:\quad j'\le j,\quad a'\ge a,\quad \|m\|_0\ll|\theta|
```

**Source:** Sec. 1 (formal statement; j: training steps, a: accuracy), Sec. 5 (conjecture).

## 4. The decisive control

> How can you be sure that it's the starting values? With a control experiment, and it's the most beautiful thing in the paper.
>
> Take the winning ticket. Keep the wiring exactly as it is. And only roll new dice for the starting values. If the wiring's the secret, it still has to win.
>
> It loses. The more connections are missing, the slower it learns, and the worse it gets. At a fifth of the connections, the real ticket reaches its best point two and a half times as fast as the re-rolled one. And it's half a percentage point better.
>
> So one variable changed, everything else kept. This is how you separate two explanations. When you read a paper in future that says "our trick helps", ask: what's the equivalent of the re-rolled dice? What else did they change, and did somebody check it?

**On screen:** the same wiring twice. Left with gold values, right with new dice. The two learning curves over a decreasing size: gold stays up, the other falls.

**Source:** Sec. 2, Figs. 3, 4 (Lenet on MNIST at P_m = 21%: 2.51 times faster than with re-initialisation).

## 5. In small bites

> How do you find the ticket? You could cut away ninety percent in one go. That works, but moderately.
>
> Better in small bites. Cut twenty percent. Wind back. Train again. Cut twenty percent of the rest. Wind back. And so on.
>
> Each time, zero point eight remains. After five rounds, a third. After ten, eleven percent. After fifteen, three and a half.
>
> Why might that be better? After each round, the training shows anew who's important. A connection that was mediocre in the large network can turn out to be essential when its neighbours are missing. If you cut everything at once, you'll never find that out.
>
> The price is obvious. Fifteen rounds are fifteen complete trainings. So this isn't a method for saving. It's an experiment to understand something.

**On screen:** a block shrinks in steps by 20% each: 80, 64, 51, 41, 33 … 11 … 3.5%. Below, a training clock that starts from the beginning each time.

```math
P_m=0.8^{k}:\quad k=5:0.33,\quad k=10:0.107,\quad k=15:0.035
```

**Source:** Sec. 1 (iterative), Fig. 4, Fig. 2 (20% per round for fully connected layers), Sec. 6 ("15 or more" trainings). The explanation is ours.

## 6. A hill

> If you draw the accuracy over the size, you'd expect it to go down. The less network, the worse.
>
> That's not what happens. At first, it goes up. With thirteen percent of the connections, the small digit network's more accurate than the full one. With small image networks, it's over three points better, at a size of between five and twenty-six percent. Only then does it fall.
>
> The authors call that Occam's hill, after the monk with the razor. The simplest explanation that still works is the best. At one end of the hill, the network's too large, and learns by heart. At the other, it's too small, and can't manage it.
>
> For you as a TinyML person, that's a pleasant message. Small isn't always a sacrifice. For a while, smaller even means better.

**On screen:** the curve as a hill: from left (100%) up, a peak at about 10–25%, then down steeply. A monk with a razor stands at the top.

**Source:** Sec. 2 (over 0.3 points at P_m = 13.5%), Sec. 3 (Conv-2/4/6: +3.4, +3.5, +3.3 points at 4.6, 11.1 and 26.4%), Sec. 5.

## 7. Where it stops working

> And now honesty. With deeper networks, it suddenly no longer works. V G G with nineteen layers, ResNet with eighteen. With the usual learning rate, they find no winning tickets.
>
> With a smaller learning rate, the picture gets better again. Or if you start gently: small steps first, and full steps only later. That's called warmup.
>
> What might that tell us? At a high learning rate, the network makes such large leaps at the beginning that the starting values are soon forgotten. If the starting point no longer matters, then there's no lucky one either.
>
> The same group later found a remedy. Don't wind back to the very beginning. Wind back to a point shortly after. When the wild phase is over. So perhaps the ticket isn't drawn at the start, but after a few hundred steps. That's a modification of the hypothesis, not a footnote.

**On screen:** a point on a loss landscape. With small steps, it stays in its valley. With large ones, it leaps over three hills, and its starting point is irrelevant. Then the rewind arrow, which no longer goes to 0, but to a point shortly after.

**Source:** Sec. 4, Figs. 7, 8 (VGG-19: none at 0.1; with warmup, for P_m ≥ 1.5%; ResNet-18: none at 0.1). The explanation is ours. Rewinding to a later step comes from follow-up work by Frankle et al., not this paper; cite it before animating.

## 8. Useful or only beautiful?

> Can you use that? Let's be sober. The tickets are sparse: scattered holes. We already had this in Deep Compression: ordinary chips hardly calculate faster with that. And finding them costs fifteen trainings.
>
> So as a tool for your microcontroller: hardly, for now.
>
> But as knowledge, very much so. It says: small networks can learn. The obstacle isn't only the size. It's the start. That's a hopeful sentence for everybody who wants to train on a device that has no room for a large network. In the next cluster, it'll be exactly about that.
>
> And for policies? There, everything's noisier: the data comes from the network itself. If you want to try it, take many dice. One seed proves nothing. You know that from the first cluster.

**On screen:** a balance: on the left "tool" (light), on the right "insight" (heavy). Then a tiny chip, on which a small network starts to learn.

**Source:** Sec. 6 (limitations: small data sets, unstructured). The outlook on policies is ours.

## 9. What a good question achieves

> What was new here? No new layer. No new optimiser. Not even new pruning. A single line of code: put the old values back.
>
> Many people had seen the experiment. And drawn the same conclusion from it. Until somebody asked: what else did we change?
>
> That's why this paper's in the charter. Not because it makes your model smaller. But because it shows how to take apart an accepted opinion. With a hypothesis that you can write on one line. With a control that only changes one thing. And with a chapter on where it doesn't work.
>
> If you only copy one thing from this cluster, then copy that.

**On screen:** the line of code: `net.load(theta_0); net.apply(mask)`. Beside it, three boxes: hypothesis, control, limits. All three get a tick.

**Source:** the assessment is ours.

## Maths sheet

**M1. Hypothesis.** Section 3.

**M2. Rounds.** For a target share P: k = ln P/ln(1 − p). For P = 3.5%, p = 0.2: 15.0.

**M3. Criterion.** |θ_j| after training, per layer (small networks) or global (VGG, ResNet).

**M4. Number of tickets.** C(|θ|, k) masks with k connections. For 266,000 and 10%, that number has tens of thousands of digits. An argument for "there are many", not for "one of them is good".

**M5. Early stopping as a measure.** The step with the lowest validation loss. Compare that and the accuracy.

**M6. Statistics.** Several dice (three re-initialisations per trial, 15 per point). Show the range, not only the mean.

**M7. No policy.** For RL: the return of a masked policy, at least five seeds, with the same three curves.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Lenet 300-100 | Adam 1.2e-3, 20% per round | Fig. 2 |
| Conv-2/4/6 | Adam 2e-4, 3e-4, 3e-4; batch 60; 20,000/25,000/30,000 steps; 10/10/15% per round in convolutions, 20% fully connected | Fig. 2, Sec. 3 |
| VGG-19 | SGD 0.9, 160 epochs, ÷10 at 80 and 120; warmup over 10,000 steps at 0.1; 20% global | Sec. 4 |
| ResNet-18 | SGD 0.9, 30,000 steps, ÷10 at 20,000 and 25,000; warmup over 20,000 at 0.03 | Sec. 4 |
| Rate for the output layer | check Figure 2; **not in our extraction** | n/a |

```python
theta0 = deepcopy(net.state_dict());  mask = ones_like(weights(net))
for k in range(15):
    train(net, mask)                                    # masked gradients!
    mask = prune_lowest(net, mask, p=0.2)
    net.load_state_dict(theta0);  apply(net, mask)
    results.ticket[k] = evaluate(train(deepcopy(net), mask))
    results.reinit[k] = [evaluate(train(fresh_net(seed=s), mask)) for s in range(3)]
    results.random[k] = evaluate(train(net_from(theta0), shuffle(mask)))
```

**Tests for the future code**
1. After rewinding: every surviving weight is equal to θ₀, bit for bit, all others are 0.
2. After any number of steps, the cut weights are still 0 (also with momentum and weight decay!).
3. The share after k rounds is 0.8ᵏ.
4. The three curves (ticket, re-rolled, random mask) over the size, with error bars.
5. Increase the learning rate tenfold: does the advantage disappear?

**Start small.** Lenet 300-100 on MNIST: one round is a matter of minutes on a laptop, the complete Figure 4 a night.

## Check yourself
1. Which result would have refuted the hypothesis?
2. Why does the shuffled mask test something different from the re-rolled values?
3. You've got a chip that can train, but only 50 KB. How could you use a winning ticket, and who pays for finding it?
