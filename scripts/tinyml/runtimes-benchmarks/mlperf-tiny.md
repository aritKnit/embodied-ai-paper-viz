# MLPerf Tiny: who is really the fastest?

**Paper:** Banbury et al. (MLCommons), NeurIPS Datasets and Benchmarks 2021, [arXiv:2106.07597](https://arxiv.org/abs/2106.07597)
**The question:** how do you compare systems that range from microwatts to watts, without anyone being able to cheat?
**By the end you can:** design a fair measurement, tell closed from open rules, and read a benchmark table with suspicion.
**Assumed:** the four kinds of tasks at a glance, int8. **Built here:** benchmark design, median latency, energy per inference, isolation. Watch [Hello Edge](hello-edge.md) and [MobileNets](../efficient-architectures/mobilenets.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Everybody's first

> Company A says: our chip does a picture in ten milliseconds. Company B says: ours needs only one millijoule. A research group says: we've got ninety percent accuracy in fifty kilobytes.
>
> Who's the best? You can't say. A used a small picture. B didn't count the camera. And the ninety percent were on a different data set.
>
> None of them lied. Each of them measured what they were good at.
>
> It gets worse: with these tiny systems, everything's different at the same time. The chip, the software, the model, the number format. One uses a microwatt, the other a whole watt. That's a factor of a million.
>
> So more than fifty organisations, companies and universities, sat down at one table. Including those who compete with each other. And asked: what would a race look like that all of us accept?

**On screen:** three podiums, each with a winner at the top. Beneath them, the small print: "96 × 96", "without camera", "own data". Then a round table.

**Source:** Secs. 1, 2, 3. The three companies are invented by us.

## 2. Four tasks from real life

> First: what's to be done? They choose four things that small devices really do.
>
> Recognise a word. Say, for a light switch. See whether there's a person in the picture. Sort a tiny picture into one of ten classes. And listen to a machine, and notice if it's about to break. For the last one, there are no examples of "broken". The network only knows what healthy sounds like.
>
> For each one, there's a data set. A model that serves as a reference. And a mark that you have to reach. Ninety percent for the words. Eighty for the person.
>
> This mark's important. Otherwise, you could simply take a network that guesses. It's extremely fast. So: first you have to show that you can do it. Only then does the clock count.

**On screen:** four little scenes: a light switch, a doorbell, a toy car picture, a motor. Beneath each one, the model and the bar that has to be cleared.

**Source:** Sec. 4, Table 1 (DS-CNN 52.5 KB, 90%; MobileNetV1 0.25 325 KB, 80%; ResNet 96 KB, 85%; autoencoder 270 KB, AUC 0.85).

## 3. How do you hear that something's broken?

> Let's take a look at the fourth one, because it's different. How do you recognise something that you've never seen?
>
> Take a network that has to press its input through a bottleneck, and then restore it. Six hundred and forty numbers go in. In the middle, there's only room for eight. And six hundred and forty should come out again.
>
> It's trained only with healthy machines. It learns the shortcuts for them: what does a healthy sound consist of?
>
> Then there comes a strange sound. The network presses it through the bottleneck, but its shortcuts don't fit. What comes out is something healthy, that doesn't match what went in. The difference is large. And that's the alarm.
>
> For a robot, that's a wonderful tool. You don't have to foresee everything that can break. You only have to know what normal looks like.

**On screen:** an hourglass: 640 → 8 → 640. A healthy sound comes out as it went in. A strange one goes in with a spike, and comes out without it. The difference glows.

```math
s(x)=\frac1n\|x-D(E(x))\|^2,\qquad \text{alarm if }s(x)>\theta
```

**Source:** Sec. 4 (ToyADMOS, 5 frames × 128 bands, fully connected autoencoder with 128-wide layers and a bottleneck of 8).

## 4. Closed or open

> Now the rules. There's a dilemma. If everyone has to use exactly the same model, then you're comparing the hardware fairly. But the best idea might be a different model, that fits better. If you allow everything, you no longer know what the advantage came from.
>
> The solution: two races. In the closed one, you have to take the reference model. You may convert it to whole numbers, but not train it again. There, it's about chips and software.
>
> In the open one, you may do anything. Another model, other data, other training. You only have to say what you did. There, it's about ideas.
>
> That's good advice for your own experiments. If you want to know whether your new network's better, then keep the chip. If you want to know whether the chip's better, keep the network. And if you change both, then be honest, and say so.

**On screen:** two running tracks. On one, everybody wears the same shoes. On the other, someone comes with a bicycle, and a sign "documented".

**Source:** Sec. 5 (closed and open divisions).

## 5. Stop the time, properly

> How long does one answer take? Start the stopwatch, calculate, stop. But an answer takes maybe a millisecond. The stopwatch itself takes time.
>
> So calculate many in a row, for at least ten seconds. Then divide. And do the whole thing five times.
>
> And from the five, take the middle one. Not the average. Why? Suppose you measure: ninety-eight, a hundred and one, a hundred and two, a hundred and four, and once a hundred and thirty, because something got in the way. The average is a hundred and seven. No single good run was that slow. The middle one is a hundred and two. The outlier doesn't bother it.
>
> Small rule, big effect. Whenever a measurement can only be disturbed in one direction, upwards, take the median. Or the minimum. But say which.

**On screen:** five bars, one of them much taller. The line for the average is pulled up. The line for the median stays calm.

```math
\{98,101,102,104,130\}:\quad \text{mean}=107,\quad \text{median}=102
```

**Source:** Sec. 5 (at least 10 seconds and 10 iterations per run, five runs, median). The numbers are ours.

## 6. How do you measure a microjoule?

> With energy, it gets more delicate. A chip that needs a milliwatt. And now a cable goes to the computer, so that you can read the result. Current flows through the cable. You're measuring your own measuring.
>
> So they put a second small board in between. It passes on the start signal, and separates the test device electrically from the computer. And an energy meter supplies the chip with current, and counts along.
>
> The result's in microjoules per answer. Not in watts! A chip with a low power may take so long that it needs more in the end. You remember: energy is power times time.
>
> And there's something that they expressly don't measure. The sensor, and the preparation of the sound. They say that openly. For your device, it may well be that the microphone needs more than the network.

**On screen:** a cable from the laptop to the chip, a little current trickles through. An "isolator" is put in between, the trickle stops. A meter counts: µJ.

```math
E_{\text{inf}}=\frac1N\int P(t)\,dt
```

**Source:** Sec. 5, Fig. 2 (I/O manager on an Arduino UNO, energy monitor; data preparation excluded).

## 7. The first race

> In June twenty twenty-one, the first results came. An ordinary Arm chip. One with the open instruction set, RISC-V. A Raspberry Pi. A special chip for neural networks. And one team that had poured the network into freely programmable hardware.
>
> The spread's enormous, over several orders of magnitude. And that's precisely the message: "TinyML" isn't one class. It's a whole landscape.
>
> And you find something else that a single company's brochure would never show you. A system that's in front with words may be in the middle with pictures. A special chip is brilliant at what it was built for. And with everything else, it isn't even taking part.
>
> Empty fields in a table are information, too.

**On screen:** a table with four columns (tasks) and five rows (systems). Some fields fill up, others stay empty. The empty ones are circled.

**Source:** Sec. 6 (version 0.5; systems from microwatts to watts). We don't quote individual results, as we haven't extracted them.

## 8. What a benchmark can't do

> Every yardstick bends what it measures. As soon as there's a prize for person recognition with ninety-six pixels, chips are built that can do precisely that. That needn't be bad. But you should know it.
>
> And look at the size of the test. For the small pictures, two hundred are used for the accuracy check. With eighty-six and a half percent, the uncertainty from chance is a good two points. So if two systems are one point apart, that's nothing.
>
> And what's missing for robots? All of these tasks are: one input, one answer. No loop. No worst case. For a control loop, not the median counts, but the slowest of a thousand answers. For it, there's still no accepted yardstick at this size. That'd be a nice project.

**On screen:** 200 little pictures, a bar with a trembling edge: ±2.4. Then a distribution of response times: the median's marked green, the long tail on the right red: "here's where the robot falls".

```math
\sqrt{\frac{0.865\cdot0.135}{200}}\approx0.024,\qquad \text{for control: }\ t_{99.9\%}\ \text{instead of }\ t_{50\%}
```

**Source:** our own calculation and assessment; the 200 images: Sec. 4 / the reference implementation.

## 9. Your own small race

> Take the recipe with you. It fits on one hand.
>
> Fix the task, and the mark that has to be reached. Say what's allowed. Measure for a long time, several times, and take the middle one. Measure at the place where it counts, and say what you've left out. And publish everything, so that somebody else can repeat it.
>
> That sounds like bureaucracy. In reality, it's a protection. Mainly against yourself. Because there's nobody you can fool as easily with a pretty number as the person who's been working on it for three months.

**On screen:** a hand with five fingers, one rule on each. Then a mirror.

**Source:** synthesis ours; see [TinyML: progress and futures](tinyml-progress-futures.md).

## Maths sheet

**M1. Median and mean.** The breakdown point of the median is 50%, that of the mean 0.

**M2. Uncertainty.** σ = √(p(1 − p)/n). To resolve one point at p = 0.865 with 2σ: n ≈ 4,700.

**M3. AUC.** P(s(anomaly) > s(normal)) for a random pair. 0.5: guessing. Independent of the threshold θ.

**M4. Energy per day.** N·E_inf + P_sleep·T + E_sensor.

**M5. Autoencoder.** Minimises ‖x − D(E(x))‖². Linear: PCA with 8 components. A Gaussian view: s(x) ∝ −log p(x | reconstruction) + const.

**M6. No policy.** For a policy: success rate, with an interval, the slowest latency, and energy per completed task instead of per inference.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Words | Speech Commands v2, 49 × 10, DS-CNN; reference 92.2% (int8 91.6) | Sec. 4, Table 1 |
| Person | Visual Wake Words, 96 × 96, MobileNetV1 0.25; about 86% | Sec. 4, Table 1 |
| Images | CIFAR-10, small ResNet; 86.5% | Sec. 4, Table 1 |
| Anomaly | ToyADMOS (toy car), autoencoder; AUC 0.88 (int8 0.86) | Sec. 4, Table 1 |
| Reference board | NUCLEO-L4R5ZI with TFLite Micro | Sec. 4 |
| Runs | 5 × at least 10 s, median | Sec. 5 |

```python
def latency(infer, x, runs=5, min_s=10, min_iter=10):
    out = []
    for _ in range(runs):
        n, t0 = 0, time.perf_counter()
        while n < min_iter or time.perf_counter() - t0 < min_s: infer(x); n += 1
        out.append((time.perf_counter() - t0) / n)
    return median(out), out

def report(system):
    acc, ci = accuracy(system)
    if acc < TARGET[system.task]: return "not valid"
    return dict(acc=acc, ci=ci, latency=latency(system.infer, sample)[0], energy=energy(system),
                excluded=["sensor", "feature extraction"])
```

**Tests for the future code**
1. The five numbers: median 102, mean 107.
2. The interval for 200 images: ±2.4 points (1σ).
3. A network that guesses is reported as "not valid", no matter how fast.
4. The autoencoder on synthetic sinus sounds: AUC > 0.95 for a strange frequency.
5. Measure the time for an empty function. That's your overhead.

**Start small.** Compare two of your own models on your laptop with this protocol. Then draw all of the individual times, not only the median.

## Check yourself
1. Why must you say in the closed race that no retraining is allowed?
2. System A: 1 mW, 500 ms. System B: 10 mW, 20 ms. Which one do you take for a battery, and what else do you need to know?
3. Design a fifth task that a robot would need. What's the mark, what's the measured quantity?
