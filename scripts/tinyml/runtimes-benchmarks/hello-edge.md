# Hello Edge: listening for one word, all day long

**Paper:** Zhang, Suda, Lai, Chandra (Arm, Stanford), 2017, [arXiv:1711.07128](https://arxiv.org/abs/1711.07128)
**The question:** which network recognises a spoken command best, if you only have 80 kilobytes?
**By the end you can:** turn sound into a small image, set a budget before choosing a network, and compare architectures fairly.
**Assumed:** CNNs, the idea of recurrent networks. **Built here:** speech features, always-on inference, resource-constrained comparison. Watch [MobileNets](../efficient-architectures/mobilenets.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. The ear that never sleeps

> "Hey", you say, and a device wakes up. That's so ordinary that you no longer wonder about it. But think about it for a moment. In order to hear the word, it must have been listening all the time. All day. All night.
>
> You can't send everything to the cloud. Because of the battery, because of the connection, and above all, because nobody wants that. So there's a small chip that does nothing but listen. For one word, or for ten.
>
> It has perhaps a hundred kilobytes of memory. It's got to decide ten times a second. And for the most part, the right answer is: nothing. That wasn't for me.
>
> The question sounds simple. Which network do you put on it? In twenty seventeen, there were a dozen proposals. Every one of them had been tested on different data, and with a different size. You couldn't compare them.

**On screen:** a device on a shelf at night, a waveform flows past, the display says "–, –, –". Then the word, and a light.

**Source:** Sec. 1.

## 2. Sound becomes a picture

> First, the preparation. One second of sound is sixteen thousand numbers. Too much, and too fidgety.
>
> So cut the second into small pieces, forty milliseconds each. And move on by twenty milliseconds, so that they overlap. How many pieces fit into it? A thousand minus forty, divided by twenty, plus one. Forty-nine.
>
> For each piece, work out which pitches are in it. And condense that, following the way a human ear hears, into ten numbers. They're called M F C C.
>
> So a second becomes a small table. Forty-nine by ten. Four hundred and ninety numbers. And a table of numbers is what we've been calling a picture all along. The time runs downwards, the pitch to the right. A word is a pattern in it. From here on, you can use all the tools for images.

**On screen:** the waveform, a window slides over it, 40 ms wide, in steps of 20. Each piece becomes a row with ten fields. A 49 × 10 picture is created, in which "yes" looks like a hook.

```math
T=\frac{L-l}{s}+1=\frac{1000-40}{20}+1=49,\qquad 49\cdot10=490
```

**Source:** Sec. 2.1, App. A (10 MFCC features in the resource-constrained models; Sec. 4.1 lists 40 for the reproduced baselines).

## 3. First the budget

> And now the thing for which I like this paper. They don't begin with the network. They begin with the budget.
>
> Three classes of chips. Small: eighty kilobytes, and six million operations per answer. Medium: two hundred, and twenty million. Large: five hundred, and eighty million.
>
> Where do these numbers come from? From a simple calculation. A small chip can do so and so many operations a second. The answer has to come ten times a second. So divide. And leave something over for the sound.
>
> Then the competition. Every kind of network may present its best version for each class. Not the one from its own paper. The best that they can find within the budget.
>
> So the question isn't: who's better? It's: who's better, if everybody's allowed to pay the same? That's a completely different question. And in most papers, it isn't even asked.

**On screen:** three weight classes, like in boxing: S, M, L with their limits. The architectures stand on the scales before they're allowed into the ring.

```math
\text{Ops per answer}\le\frac{\text{Ops/s of the chip}}{10\ \text{answers/s}}
```

**Source:** Sec. 3.2, Table 3.

## 4. The candidates

> Who's competing? The plain fully connected network. It takes the four hundred and ninety numbers, and links everything with everything. It doesn't know that neighbours belong together.
>
> The convolutional network. It looks for small patterns, no matter when they come. Whether you say the word a little earlier or later doesn't matter to it.
>
> The recurrent network. It listens from front to back, and has a memory. That suits speech.
>
> A mixture of the two. First local patterns, then memory.
>
> And finally, one that nobody had yet used for this. The depthwise separable convolution, from MobileNet. First look, then mix. It came from image recognition, and had been published a few months before.

**On screen:** the 49 × 10 picture, and five "readers": one stares at everything at once; one slides a window; one reads line by line; one does both; the last slides ten thin windows, one after the other.

**Source:** Sec. 3, Sec. 3.1.

## 5. The race

> In the small class. Fully connected: eighty-four point six percent. Convolution: ninety-one point six. Recurrent: about ninety-three. Mixed: ninety-four. The separable one: ninety-four point four. With less than half of the permitted memory.
>
> In the large class: the separable one's at ninety-five point four. The best of the others is just under half a point behind.
>
> Look at the fully connected one. It gets six times more memory, and improves by two points. The kind of network's more important than its size. With convolution, you give it knowledge for free: patterns can be moved. The other one has to learn that for each position, separately. And it doesn't have enough memory for that.
>
> That's one of the deepest sentences in our field, by the way. If you have little capacity, then you have to build the knowledge in. If you have an infinite amount, you can let it be learned.

**On screen:** three groups of bars, for S, M, L, one colour per architecture. The bars for the fully connected one stay down. The green one (DS-CNN) is at the top everywhere.

**Source:** Table 5 (DNN 84.6/86.4/86.7; CNN 91.6/92.2/92.7; GRU 93.5/94.2/94.7; CRNN 94.0/94.4/95.0; DS-CNN 94.4/94.9/95.4; DS-CNN-S: 38.6 KB, 5.4M operations). The interpretation is ours.

## 6. Eight bits, for free

> The weights and the intermediate results then get eight bits instead of thirty-two. You know this from the integer quantisation film. And what does it cost in accuracy?
>
> Nothing. In some cases, it even gets a touch better. The fully connected one goes from eighty-six point seven to eighty-seven point six.
>
> How can something become better by being rounded? Rounding is a small disturbance. And a small disturbance can work like regularisation: the network was a little too attached to its training data. Don't rely on it, though. This is a side effect, not a method.
>
> And four times less memory means: in the same class, there's room for a network four times as large. So the eight bits aren't just a detail for the end. They're part of the budget right from the beginning.

**On screen:** the bars before and after rounding, almost the same height. Then the memory: one block becomes a quarter, and three more fit next to it.

**Source:** Table 6 (DNN 86.66 → 87.60; CRNN 95.00 → 95.03). The regularisation explanation is the usual one.

## 7. On the device

> Then they put one of these on a real board. A Cortex M seven. The time for one answer, including the preparation of the sound: about twelve milliseconds. Ten times a second. So the chip works for an eighth of the time. For the rest, it can sleep.
>
> The memory: about seventy kilobytes. Sixty-six of them weights, one for the intermediate results, two for the sound.
>
> But read closely. What's running there isn't the winner. It's the fully connected network. The simplest one, for which the routines were ready.
>
> That isn't a criticism. It's a typical gap. What's best on paper, and what runs on the board, aren't the same at first. Somebody has to write the fast routines for the winner as well. The authors come from Arm. And the next video's about exactly this toolbox.

**On screen:** a board with a microphone. A timeline: 12 ms working, 88 ms sleeping, ten times in a row. Then a sign on the board: "DNN", while the winner's cup stands next to "DS-CNN".

```math
\frac{12\ \text{ms}}{100\ \text{ms}}=12\%\ \text{on duty}
```

**Source:** Sec. 4.4, Fig. 6 (STM32F746G-DISCO).

## 8. A decision that lasts

> One more thing that you'll recognise from robotics. The network answers ten times a second. Each time for the last second. So for a single word, it hears it several times over, in different positions.
>
> If you believe each individual answer, the device flickers. "Yes", "nothing", "yes". So the last few answers are averaged. Only when the average's high enough is the light switched on.
>
> That's a filter. The longer it is, the calmer, and the slower. You've got exactly the same trade-off with every policy that sees noisy sensor data: reaction time against certainty.
>
> And the two kinds of mistake don't cost the same. If it doesn't hear you, you say it again. If it wakes up during the night by itself, you unplug it. So the threshold isn't a question of machine learning. It's a question of what a mistake costs.

**On screen:** the raw answers as a fidgety line, over it the smoothed one, with a threshold. Two scales: "missed" and "false alarm". When the threshold moves, one rises, and the other falls.

```math
\bar p_t=\frac1n\sum_{i=0}^{n-1}p_{t-i},\qquad \text{trigger if }\bar p_t>\theta,\qquad \theta^*=\frac{C_{FA}}{C_{FA}+C_{miss}}
```

**Source:** Sec. 2 (averaging of the output probabilities over time). The threshold formula is standard decision theory (for calibrated probabilities), added by us.

## 9. Why it became a yardstick

> The numbers have been surpassed. The network's still there. The small separable one is the reference for speech in the MLPerf benchmark for tiny devices to this day.
>
> But the method's more important. Fix the task. Fix the data. Fix the budget. And then give everybody a fair chance.
>
> When you compare two networks the next time, for a drone or a gripper, start with the table with three rows. How much memory? How many operations? How often per second? Fill it in before you've opened a single paper. It's astonishing how many candidates have disappeared by then.

**On screen:** an empty table with three rows. It's filled in. Out of twenty network names, sixteen fall off the screen.

**Source:** see [CMSIS-NN](cmsis-nn.md), [MLPerf Tiny](mlperf-tiny.md), [MicroNets](../efficient-architectures/micronets.md).

## Maths sheet

**M1. Frames.** T = (L − l)/s + 1.

**M2. MFCC.** Windowing → |FFT|² → mel filter bank → log → DCT, the first 10 coefficients.

**M3. Budget.** Weights + max. activations + audio buffer ≤ RAM or flash; ops ≤ throughput/rate.

**M4. Smoothing.** n independent answers: variance/n. Overlapping windows are correlated, so it's less in reality.

**M5. Cost threshold.** Trigger if p·C_miss > (1 − p)·C_FA ⇒ p > C_FA/(C_FA + C_miss).

**M6. No policy**, but a decision under costs: "trigger" is an action, and M5 is its best policy for one step.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Data | Google Speech Commands, 65,000 clips, 30 words; 10 targets + "silence" + "unknown" | Sec. 4.1 |
| Division | 80:10:10 | Sec. 4.1 |
| Input | 40 ms window, 20 ms step, 10 MFCC | App. A |
| Training | Adam, batch 100, 20,000 steps, 5e-4, then 1e-4 from 10,000 | Sec. 4.1 |
| Disturbance | background noise, shift up to 100 ms | Sec. 4.1 |
| Classes of size | 80 KB/6M, 200 KB/20M, 500 KB/80M | Table 3 |

```python
def features(wav):                                     # 16,000 samples
    return mfcc(wav, sr=16000, win=640, hop=320, n_mfcc=10)      # (49, 10)

dscnn = nn.Sequential(conv(1, 64, (10, 4), stride=(2, 2)), *[sep(64, 64, 1) for _ in range(4)],
                      nn.AdaptiveAvgPool2d(1), nn.Flatten(), nn.Linear(64, 12))

hist = deque(maxlen=5)
for window in stream(step_ms=100):
    hist.append(softmax(dscnn(features(window))))
    p = mean(hist);  k = p.argmax()
    if k in KEYWORDS and p[k] > theta: trigger(k)
```

The layer sizes of the small DS-CNN are in Appendix A; check them there (they correspond to the commonly used version).

**Tests for the future code**
1. One second gives exactly 49 frames.
2. DS-CNN-S: under 40 KB with 8 bits, about 5.4M operations by the paper's way of counting.
3. Shift the clip by 100 ms: the CNN's prediction changes less often than the DNN's.
4. DNN against DS-CNN at the same size: a gap of around 10 points in class S.
5. Smoothing over 5 answers reduces false alarms on a minute of noise.

**Start small.** Four words and your own laptop microphone. The picture 49 × 10, live, is a good first animation.

## Check yourself
1. How do memory and operations change if you take a step of 10 ms instead of 20?
2. Why does a CNN benefit more from shifts in time than a DNN?
3. Your robot should stop when it hears "stop". How do you set the threshold, and why differently from a music box?
