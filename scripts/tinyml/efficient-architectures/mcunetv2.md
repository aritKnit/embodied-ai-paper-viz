# MCUNetV2: look at the picture through a keyhole

**Paper:** Lin et al. (MIT), NeurIPS 2021, [arXiv:2110.15352](https://arxiv.org/abs/2110.15352)
**The question:** the first few layers need eight times as much memory as all the others. Do you really have to compute them all at once?
**By the end you can:** compute patch by patch, calculate the overlap, and shift the receptive field to where it's cheap.
**Assumed:** receptive fields, peak memory. **Built here:** patch-based inference, overlap, receptive field redistribution. Watch [MCUNet](mcunet.md) and [MobileNetV2](mobilenetv2.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. A mountain with a very thin peak

> Draw the memory requirement of a network, layer by layer. We did that with MCUNet. For MobileNetV2, you get a strange picture. At the front, a steep mountain. Behind it, a plain.
>
> The first five blocks need over four hundred and fifty kilobytes. The remaining thirteen fit comfortably into two hundred and fifty-six. One single block, the third, needs eight times as much as the rest.
>
> And the chip? It has to have as much RAM as the highest peak. For most of the calculation, seven eighths of it lie idle.
>
> It's as if you'd rented a hall all year round because of one party. MCUNet searched for flatter networks. That helps. But the cause remains: at the front, the pictures are large. This paper asks something more fundamental. Does the entire picture have to be there at the same time?

**On screen:** the memory profile with the mountain on the left. A line for the chip at the height of the peak. The empty area above the plain is hatched: "paid for, unused".

**Source:** Secs. 1, 2, Fig. 1 (peak 1,372 KB for MobileNetV2, int8).

## 2. The keyhole

> Think of a very large painting, and you're holding a sheet of paper with a hole over it. You look at the top left corner. You make a small note: "sky, a bird". Then you move the paper on. "Sky, a tower." After sixteen positions, you have sixteen notes. You can throw the painting away. The notes are enough for everything else.
>
> That's what they do. Take the front part of the network. Don't compute it layer by layer over the entire picture. Compute it for a sixteenth of the picture, all the way through, up to the point where the data has become small. Store the small result. Delete everything else. Then the next sixteenth.
>
> Only when all the small results have been put together does it continue normally, layer by layer.
>
> The memory at the front now holds only one patch at a time. In the example: down from thirteen hundred and seventy-two kilobytes to a hundred and seventy-two. Eight times less. The network's still the same. Not a single weight has been changed.

**On screen:** a painting and a sheet with a hole. Sixteen positions, sixteen small notes, which are put together into a small map. The mountain in the memory profile sinks.

```math
\frac{1372\ \text{KB}}{172\ \text{KB}}\approx8.0
```

**Source:** Sec. 3.1, Figs. 1, 3 (4 × 4 patches).

## 3. The edge of the hole

> There's a snag, and you already know it if you've ever cut up a picture for a filter. What happens at the edge?
>
> A three-by-three filter needs its neighbours. If you want to have an output of ten pixels, you need twelve at the input. One more on each side. With the layer before it, two more again. The further you go towards the front, the wider the edge.
>
> And if there's a step of two in between, everything before that counts double. After a handful of layers with three reductions, a small output patch needs a large piece of the picture. The hole must be bigger than a sixteenth.
>
> Then the holes overlap. The pixels at the edge are computed two, three, four times. That's the price. We save memory, and pay with calculations.

**On screen:** a small output patch at the back. From there, a pyramid grows forwards through the layers, wider and wider. At the front, four pyramids overlap, the overlaps glow red.

```math
s_{l-1}=(s_l-1)\cdot\text{stride}_l+k_l
```

**Source:** Sec. 3.1. The recursion is the standard formula for receptive fields.

## 4. Let's calculate it

> A small example. Three layers, each three by three. The first and the third halve the picture. We want one output patch with four by four pixels.
>
> Backwards. The third layer: four minus one, times two, plus three. Nine. The second: nine plus two, eleven. The first: eleven minus one, times two, plus three. Twenty-three.
>
> Without an edge, sixteen would've been enough. Four times two times two. So we need twenty-three by twenty-three instead of sixteen by sixteen. Twice the area.
>
> But only at the front! Towards the back, it's hardly any more. And the front part is only a part of the whole. With MobileNetV2, they work out: forty-two percent more work in the patch part. For the whole network, ten percent. Eight times less memory, for ten percent more work. I'd sign that.

**On screen:** the chain of numbers 4 → 9 → 11 → 23, as squares that grow. Next to it, 4 → 8 → 8 → 16 without an edge. Then the pie of the total work with a small red slice: +10%.

```math
4\to(4-1)\cdot2+3=9\to(9-1)+3=11\to(11-1)\cdot2+3=23,\qquad \Big(\tfrac{23}{16}\Big)^2\approx2.07
```

**Source:** the example is ours; the 42% and 10%: Table 1.

## 5. Move the view to the back

> Ten percent's all right. But for other networks, it's more. Can that be reduced?
>
> The overlap comes from the network looking around at the front. From the three-by-three filters. What if it looked around less there?
>
> Use smaller filters in the patch part. The hole shrinks, from seventy-five to sixty-three pixels. The network's lost some of its field of view, though. So give it back. At the back, where everything's small and is computed in one go anyway, add more looking around. There, it costs no overlap.
>
> In total, the network sees about as far as before. It's only looking around at a different place. The accuracy stays comparable. And the additional work falls from ten to three percent.
>
> They call it receptive field redistribution. I like the thought, because it's so general. If something has to be done, but it's expensive here: can I do it somewhere else?

**On screen:** two networks with the same total field of view. In the first one, it grows at the front, in the second at the back. The red overlap at the front becomes thin.

```math
RF=1+\sum_l(k_l-1)\prod_{i<l}s_i\ \ \text{about the same},\qquad \text{patch input }75\to63
```

**Source:** Sec. 3.2, Fig. 4, Table 1 (MbV2-RD: +18% in the patch part, +3% overall).

## 6. And then search again

> Now there are new sliders. How many patches: one, two by two, three by three, four by four? For how many blocks do you go through the keyhole?
>
> And they're linked with the old ones. If patches are cheap, then you can afford larger pictures. If the picture's larger, you need a different network. So everything has to be searched for together: the network and the order of computing.
>
> They do that with an evolutionary search, as in the first MCUNet. A hundred candidates. The best twenty survive. From them, fifty children through crossing, and fifty through mutation. Thirty rounds.
>
> And what does it make possible? Networks with a larger picture at the front. That was exactly what the RAM had always forbidden. For recognising an object, the resolution doesn't matter that much. But for finding one, for small objects somewhere in the picture, it's everything.

**On screen:** two groups of sliders, "network" and "schedule", linked with springs. A population of small networks, which gets better and better over 30 rounds.

**Source:** Sec. 3.3, App. B.

## 7. What it brings

> On ImageNet, a thousand classes, on a chip with half a megabyte of RAM: seventy-one point eight percent. MobileNetV2 has seventy-two. On a phone! And this here runs on something that costs a few dollars.
>
> With a hundred and ninety-six kilobytes: sixty-five percent.
>
> "Is there a person in the picture?" Over ninety percent, with less than thirty-two kilobytes. That's four times less than before.
>
> And with object detection, the jump is the greatest. Sixty-eight instead of fifty-one. Seventeen points. Because finally, the pictures may be sharp enough. If a bottleneck disappears, it's not the old task that gets better the most. It's the one that was impossible before.

**On screen:** three pairs of bars: ImageNet +3.3, person detection 4× less memory, detection +16.9. For the last one, a picture with small objects, at first blurred, then sharp.

**Source:** Tables 2, 3, Sec. 4.2, Fig. 7 (H7: 71.8% at 465 KB; M4: 64.9% at 196 KB; VOC 68.3 against 51.4 mAP).

## 8. The robot's view

> Why am I telling you this in a project about robots? Because of the time.
>
> A policy on a drone doesn't get a photo once a minute. It gets a stream of them. And for it, latency's more important than for a doorbell camera. Three percent more operations are nothing. But the patches also have to be cut out, and put together. Measure it, don't just calculate it.
>
> And one more idea that follows from it, almost by itself. If you're already going through the picture in patches: do you have to look at all of them? Most of the sky hasn't changed since the last image. A policy could decide where the keyhole goes. Then "where do I look?" would be an action, with a probability and a reward. That isn't in this paper. But it wouldn't be a bad one.

**On screen:** a drone, its camera image in 16 patches. Twelve grey out: "unchanged". The keyhole jumps between the four others. Beneath it: "a_t = next patch".

```math
\pi(\text{patch}_k\mid h_t)\quad\text{(ours, as an outlook)}
```

**Source:** our own outlook, not from the paper; latency overhead measured in Sec. 4.1, Fig. 6 (4% for MbV2-RD).

## 9. The order is a design tool

> In the MobileNetV2 video, we said: memory's a property of the network and of the order. There, the channels were cut into strips. Here, the picture.
>
> In both cases, not a single weight has changed. The result's the same. Only the schedule's different. And suddenly it fits into an eighth.
>
> That's an old wisdom from high-performance computing, by the way. It's called tiling, or loop reordering. There, it's done for the cache. Here, for a chip for a few dollars.
>
> Before you make your network smaller, ask: do I have to know everything at the same time? In surprisingly many cases, the honest answer's no.

**On screen:** three nested loops as blocks: layers, places, channels. They swap places, and the memory mountain changes its shape, from a peak to a plateau.

**Source:** synthesis ours; see [TinyML: progress and futures](../runtimes-benchmarks/tinyml-progress-futures.md).

## Maths sheet

**M1. Backwards recursion.** Section 3. Padding only at the real edge of the picture, not at inner edges.

**M2. Peak.** max( max_l (|x_l^{patch}| + |y_l^{patch}|) + |collected results|, rest of the network ). The collection buffer counts from the beginning!

**M3. Overhead.** Σ_l ops_l·[(p·s_l)²/S_l² − 1] for p × p patches with side s_l, full side S_l.

**M4. Limit.** More patches: smaller holes, but a relatively wider edge. The memory converges to the buffer, the overhead grows.

**M5. Redistribution.** RF = 1 + Σ(k_l − 1)·Π strides before. A k = 7 instead of 3 at a total stride of 16 gives +64 pixels.

**M6. Exactness.** Patchwise = ordinary, as long as nothing global (average, squeeze-excite) is in the front part.

**M7. No policy** in the paper; section 8 sketches one.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Patches | 1 to 4 per side | Sec. 3.3 |
| Kit | k 3/5/7, expansion 3/4/6, depth 2–4, width 0.5/0.75/1, picture 96–256 | Sec. 3.3, App. B |
| Search | 100 individuals, top 20, 50 crossings, 50 mutations (0.1), 30 rounds | App. B |
| Numbers | int8 | Fig. 1 |
| Training of the super-network | **not in our extraction** | n/a |

```python
def input_range(lo, hi, layers):                        # output range [lo, hi) -> required input range
    for k, s, p in reversed(layers):
        lo, hi = lo*s - p, (hi - 1)*s - p + k
    return lo, hi

def patch_inference(img, front, back, P, out_size):
    out = empty(C, out_size, out_size);  step = out_size // P
    for i in range(P):
        for j in range(P):
            y0, y1 = input_range(i*step, (i+1)*step, front.spec)
            x0, x1 = input_range(j*step, (j+1)*step, front.spec)
            tile = crop(img, y0, y1, x0, x1)
            out[:, i*step:(i+1)*step, j*step:(j+1)*step] = front(tile, pad_only_at_image_border=(i, j, P))
    return back(out)
```

Careful: at the border of the picture, every layer pads with its own zeros. Padding only the input tile gives a different result there.

**Tests for the future code**
1. The result is identical to the ordinary one (max. difference < 1e-5 in float, 0 in int8).
2. input_range for the example: 23 pixels wide for an output of 4.
3. The peak memory falls with P = 1, 2, 3, 4. Draw peak and overhead in one chart.
4. If you wrongly fill in zeros at inner edges, test 1 fails.
5. For MobileNetV2, P = 4: about +10% operations.

**Start small.** Three convolutions in PyTorch, and test 1. If it's right, you've understood the paper.

## Check yourself
1. Why don't 8 × 8 patches bring another factor of four?
2. A squeeze-and-excite layer sits in the front part. What goes wrong, and what are your two options?
3. For which robot would you accept +10% latency for −8× memory, and for which one not?
