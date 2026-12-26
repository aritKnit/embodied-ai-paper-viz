# PULP-DroNet: a drone the size of your palm that thinks for itself

**Paper:** Palossi et al. (ETH Zürich, Bologna), 2018/2019, [arXiv:1805.01831](https://arxiv.org/abs/1805.01831)
**The question:** can a 27-gram drone see and steer on its own, with less power than its motors lose to noise?
**By the end you can:** turn two network outputs into a flight command, calculate how fast you may fly at a given frame rate, and plan a network across several memories.
**Assumed:** CNNs, fixed-point numbers, a low-pass filter. **Built here:** the loop from pixel to propeller, latency against speed, tiling with DMA. Watch [Integer quantisation](../compression-quantization/integer-quantization.md) and [MCUNetV2](../efficient-architectures/mcunetv2.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. Twenty-seven grams

> There's a drone that weighs as much as a letter. Twenty-seven grams. Ten centimetres across. You can let it fly through your living room, and if it bumps into you, you laugh.
>
> Its motors need seven watts. That leaves perhaps five percent for everything else. A quarter of a watt. For the control, for the radio, and, if possible, for thinking.
>
> The usual solution: don't think. Send the camera picture to a laptop, by radio. It calculates, and sends back "left". That works, as long as the laptop's nearby, and the radio connection isn't disturbed.
>
> The dream's a different one. A thing the size of a dragonfly, that finds its way by itself. No radio. No external computer. In twenty eighteen, somebody did that, with a real deep network. For a few dozen milliwatts.

**On screen:** the drone on a set of scales next to a letter. Then a circle for the power: almost entirely "motors", with a narrow slice for everything else.

**Source:** Sec. 1, Table 1, Sec. 5.4 (Crazyflie 2.0, 27 g, 10 cm; motors 7.3 W, electronics 277 mW). "The size of a dragonfly" is a figure of speech.

## 2. Two questions to a picture

> What does the network have to know? Not much. There's no map, no goal, no 3D model. Two questions.
>
> One: how should I steer? A number between left and right. Two: am I about to bump into something? A probability between zero and one.
>
> That's the network DroNet, from another group in Zürich. A small ResNet, with two outputs. It learned from the wrong vehicles, by the way. Steering from cars: the camera sees the road, the label's the steering angle. And collisions from a bicycle, that somebody rode up to obstacles again and again.
>
> No drone ever flew for this data. That's the charm. A street is a street, and "something large is getting closer" looks similar from a car, a bicycle, and a drone.

**On screen:** a grey camera picture goes into a network. Two needles: a steering wheel, and a traffic light. Then the two data sources: a car and a bicycle.

```math
\mathcal L=\underbrace{(\hat\theta-\theta)^2}_{\text{steering}}+\beta\cdot\underbrace{\text{BCE}(\hat p,c)}_{\text{collision}}
```

**Source:** Sec. 3.1 (200 × 200 grey picture; Udacity data for steering, Zurich bicycle data for collisions; β and its schedule come from the original DroNet paper, **not in our extraction**).

## 3. From two numbers to a flight

> Now, from the two numbers, a flight has to come about. That's the policy, and here, it's written by hand.
>
> Speed: the more likely a collision, the slower. At probability zero: full speed. Above a threshold, zero point seven, stand still.
>
> Direction: the steering angle becomes a rotation about the vertical axis.
>
> And because individual pictures sometimes make nonsense, both numbers are smoothed. New value equals thirty percent of the old one, plus seventy percent of the new measurement.
>
> Let's do that. The road was clear, the probability's zero. Then a wall appears. The network says: one. After the first picture, the smoothed value's at zero point seven. Just not above the threshold. After the second one: zero point nine one. Stop.
>
> So the filter costs us one picture. In return, a single false alarm no longer stops the drone. It's the same trade as with the keyword from Hello Edge. Calm against speed.

**On screen:** a wall appears. The raw value jumps to 1. The smoothed one: 0 → 0.7 → 0.91. A line at 0.7. The drone brakes after the second picture.

```math
p_k=(1-\alpha)\,p_{k-1}+\alpha\,c_k,\quad\alpha=0.7:\ \ 0\to0.7\to0.91,\qquad v=v_{max}(1-p_k),\ \ v=0\ \text{if }p_k>0.7
```

**Source:** Sec. 3.1, Sec. 5 (α = 0.7, threshold 0.7). This paper only says that the probability modulates the speed; the linear form is that of the original DroNet; the sequence is ours.

## 4. How many pictures per second do you need?

> And now the question that links everything. If you've got little power, then the network's slow. How slow may it be?
>
> Calculate. The drone flies at four metres a second. At six pictures a second, it covers sixty-seven centimetres between two of them. At eighteen: twenty-two.
>
> A wall appears, four metres away. The filter needs two pictures. At six per second, that's a third of a second, or one point three metres. Then braking: seventy centimetres. Two metres. That's just about all right, if the network recognises the wall straight away. It doesn't always do that. From far away, a wall's just a grey patch.
>
> In their experiment, with recorded flights, five pictures a second weren't enough. Ten were.
>
> So the frame rate isn't a mark for the chip. It's a safety distance. For any robot: distance to stop equals speed times reaction time, plus braking distance. Write down this equation before you choose a network.

**On screen:** the drone flies towards a wall. Its positions at 6 pictures per second as widely spaced points, at 18 closely spaced. Then the total distance as a bar: recognise, filter, brake.

```math
d_{\text{stop}}=v\Big(t_{\text{recognise}}+\frac{n_{\text{filter}}}{f}+t_{\text{net}}\Big)+d_{\text{brake}},\qquad 4\cdot\frac26+0.7\approx2.0\ \text{m}
```

**Source:** Sec. 5.3 (about 4 m/s, 4 m of free space, braking distance about 0.7 m; 5 Hz fails, 10 Hz is enough; more isn't always better, 20 Hz did better than 25). The breakdown is ours.

## 5. Nine cores instead of one fast one

> Which chip? You could take one fast core. Fast means: high clock rate. High clock rate means: high voltage. And the power rises with the square of the voltage, times the clock rate. So fast is disproportionately expensive.
>
> So instead: eight slow ones, side by side. At a low voltage. For a network, that's no problem. Eight cores can work on eight strips of the picture. The ninth core's the boss. It takes care of the camera, and otherwise sleeps.
>
> The chip's called GAP eight. The calculations are done in whole numbers with sixteen bits. Four bits in front of the point, twelve behind it. The authors trained the network in such a way that it copes with that.
>
> Compare it with a fast single-core chip: both manage around two hundred and eighty million multiplications a second. The one with three hundred and forty-six milliwatts. The other with forty-five.

**On screen:** one core that glows red, at 400 MHz. Next to it, eight cores in green, at 100 MHz. The same pile of work. Then two power bars: 346 and 45 mW.

```math
P\propto f\,V^2,\qquad \text{Q4.12: }[-8,\,8),\ \text{step }2^{-12}\approx0.00024
```

**Source:** Secs. 3.2, 3.3, Sec. 5 (comparison with an STM32H7 at 400 MHz: 276 against 281 million MAC/s).

## 6. Three drawers

> The network has over a megabyte of weights. The memory on the chip is half a megabyte. And the eight cores only have direct access to sixty-four kilobytes. Three drawers: a large slow one outside, a medium one, and a tiny fast one on the desk.
>
> The cores are only allowed to work with what's lying on the desk. So the work's cut up. A tile of the picture comes in, together with its filters, is calculated, goes out again. A tool works out in advance how large the tiles have to be.
>
> And so that nobody waits, there are two sets of tiles. While the cores are calculating the one, a messenger fetches the next. This messenger's its own small circuit, called D M A. It carries, while the others think.
>
> And the medium drawer's managed in such a way that short-lived and long-lived things grow from two sides. You know that from TensorFlow Lite Micro. Six hundred and sixty-five kilobytes would've been needed. This way, it's three hundred and seventy. It fits.

**On screen:** three drawers, in size 8 MB, 512 KB, 64 KB. Tiles wander from left to right. Two tables: at one, there's calculating, at the other, the messenger's laying out things. Then they swap.

```math
t_{\text{tile}}=\max(t_{\text{compute}},\,t_{\text{transfer}})\quad\text{instead of}\quad t_{\text{compute}}+t_{\text{transfer}}
```

**Source:** Secs. 3.3, 4 (64 KB L1, 512 KB L2, external HyperRAM; double buffering; 665 → 370 KB).

## 7. What does thinking cost?

> Now the bill. In the economical setting: six pictures a second, forty-five milliwatts for the chip. With the camera and the memory: sixty-four. At full speed: eighteen pictures, two hundred and seventy-two.
>
> Do the sums per picture. The slow one: seven and a half millijoules. The fast one: fifteen. Three times as fast costs twice as much energy per picture. Because of the voltage.
>
> And within the overall system? Between one and four percent of the power. The motors don't even notice it.
>
> But look at the flight time. The original drone: four hundred and forty seconds. With the additional board, switched off: three hundred and fifty. Switched on: three hundred and forty. What costs flight time isn't the thinking. It's the five grams.
>
> That's a lesson only a real system can teach you. On a laptop, you optimise milliwatts. In the air, you optimise grams.

**On screen:** three flight times as bars: 440, 350, 340 s. The first step is labelled "5 grams", the second, tiny one "thinking".

```math
\frac{45\ \text{mW}}{6\ \text{fps}}=7.5\ \text{mJ},\qquad \frac{272\ \text{mW}}{18\ \text{fps}}\approx15.1\ \text{mJ}
```

**Source:** Secs. 5.2, 5.4, Tables (shield 0.8–3.5% of the total power).

## 8. How good is it, honestly?

> After all the cutting and rounding, does the network still know what it knew? On the original data, practically yes. Collisions are recognised with just under ninety-eight percent.
>
> But then there's the small camera. It sees grey, coarse, with noise. The network learned from much better ones. On its pictures, the hit rate falls to eighty-nine percent. Part of it they'd already won back, by adding pictures from this camera to the training.
>
> That's the same gap as from the simulator into reality. Only here, it lies between two cameras.
>
> And the experiment with the wall was evaluated on recordings. They do show the drone flying by itself, in a video, but without a count of successes. The policy itself can do two things: follow a lane, and stop. It's got no goal. It doesn't fly around the obstacle in order to get to the kitchen. For that, it'd need more than two numbers.

**On screen:** the same scene twice: sharp, and grey with noise. Beneath it, 97.7% and 89.1%. Then the drone stands in front of a chair: "stopped". A thought bubble: "and now?"

**Source:** Sec. 5.1 (accuracy 0.977 and 0.891; F1 0.946 and 0.821), Sec. 5.3.

## 9. The entire loop

> Why does this film belong at the end of the domain? Because everything comes together here. Whole numbers. A plan for the memory. Tiles. Separable tasks. And for the first time, there's a body hanging on it.
>
> And with a body, the question changes. No longer: how many percent? But: does it stop in time?
>
> That's an equation in which everything appears. The network determines how early you recognise the wall. The chip determines how often you look. The filter determines how sure you want to be. The mass determines how quickly you stop. If you improve one of them, you may be more careless with another.
>
> You could now ask: what if there weren't only two outputs? What if this network could understand sentences, and move a gripper? That's no longer possible with sixty-four kilobytes. But how small can it get? That's the last question in this series.

**On screen:** the equation for the stopping distance. At each term, an icon: network, chip, filter, scales. Then the drone turns into a robot arm with a speech bubble.

**Source:** synthesis ours; see [TinyVLA](tinyvla.md), [SmolVLA](smolvla.md).

## Maths sheet

**M1. Filter.** p_k = 1 − (1 − α)^k for a step. Exceeds θ after k > ln(1 − θ)/ln(1 − α). With θ = α = 0.7: k > 1, so 2 pictures.

**M2. Maximum speed.** With braking deceleration a: d ≥ v·t_r + v²/(2a) ⇒ v_max = a(−t_r + √(t_r² + 2d/a)).

**M3. Fixed point.** Q4.12 · Q4.12 = Q8.24; shift by 12 with rounding.

**M4. Voltage.** f ∝ about V in the usable range ⇒ P ∝ f³, energy per operation ∝ f². In practice weaker (minimum voltage, leakage).

**M5. The policy.** Deterministic: a = g(f_θ(o)). If you want log π, set π = N(steering, σ²) × Bernoulli(p). The MSE is then the negative log-likelihood with a fixed σ, the BCE exactly −log π of the collision decision. So the training's behaviour cloning, on data from other vehicles.

**M6. Smoothing as state.** With the filter, the policy depends on the past: the state is (o, p_{k−1}, θ_{k−1}).

## Build sheet

| Setting | Value | From |
|---|---|---|
| Network | DroNet (small ResNet), 200 × 200 × 1, about 41M MAC, over 1 MB of weights in 16 bits | Secs. 3.1, 4 |
| Change | max pooling 2 × 2 instead of 3 × 3 (2.2× faster there) | Sec. 4 |
| Numbers | Q4.12, retrained with rounding | Sec. 3.3 |
| Filter, threshold | 0.7 and 0.7 | Secs. 3.1, 5 |
| Points of operation | 6 fps (FC 50, cluster 100 MHz, 1.0 V); 18 fps | Sec. 5.2 |
| Learning rate, β | from DroNet; **not in our extraction** | n/a |

```python
class Pilot:
    def __init__(self, net, v_max, yaw_max, a=0.7, stop=0.7):
        self.p = self.s = 0.;  self.__dict__.update(net=net, v_max=v_max, yaw_max=yaw_max, a=a, stop=stop)
    def __call__(self, img):
        steer, p = self.net(img)
        self.p = (1 - self.a)*self.p + self.a*p
        self.s = (1 - self.a)*self.s + self.a*steer
        v = 0. if self.p > self.stop else self.v_max*(1 - self.p)
        return v, self.yaw_max*self.s

def corridor(v0, fps, see_at, brake=4**2/(2*0.7)):      # 1D test: does it stop before the wall?
    ...
```

**Tests for the future code**
1. The step response: 0.7, 0.91, 0.973. It stops at the second picture.
2. The corridor in 1D: v = 4 m/s, wall 4 m away, visible from 4 m: stops with 10 fps. When you reduce `see_at`, find the limit for 5, 10, 18 fps.
3. Q4.12: 1.5 · (−2.25) = −3.375 exactly.
4. 45/6 = 7.5 mJ, 272/18 = 15.1 mJ.
5. Tiled convolution = ordinary convolution, bit for bit.

**Start small.** Test 2 with sliders for speed, frame rate and filter. It's a finished interactive scene, with no network at all.

## Check yourself
1. You halve the frame rate, and want to keep the same safety. What are your three options?
2. Why did the flight time fall by 20% even though the board was switched off?
3. How would you extend the two outputs so that the drone can fly around an obstacle?
