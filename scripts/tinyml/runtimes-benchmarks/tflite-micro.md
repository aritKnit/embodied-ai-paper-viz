# TensorFlow Lite Micro: one model, a hundred chips

**Paper:** David et al. (Google and others), MLSys 2021, [arXiv:2010.08678](https://arxiv.org/abs/2010.08678)
**The question:** how do you run the same model on completely different tiny devices, without an operating system and without asking for memory?
**By the end you can:** explain interpreter against generated code, plan an arena with bin packing, and estimate the overhead.
**Assumed:** what a network graph is, basic C. **Built here:** operator resolvers, the arena with two stacks, memory planning by first-fit decreasing. Watch [CMSIS-NN](cmsis-nn.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. No floor under your feet

> On your laptop, there's an operating system. If a programme needs memory, it asks for it. If it wants to read a file, it opens it. If something's missing, it loads a library.
>
> On a microcontroller, there's nothing. No files. No operating system, often. If a programme asks for memory in the middle of its work, and there isn't any, then nobody gives an error message. The heart monitor simply stops.
>
> And every manufacturer builds things differently. This chip has a special calculator, that one has two memories, a third one a completely different instruction set. There are thousands of types.
>
> Now somebody has trained a model. It's supposed to run on all of them. Do you want to write a programme by hand for each one? In twenty nineteen, that's more or less what people did.

**On screen:** a laptop as a house with floors, water and electricity. A chip as a tent in the desert. Then a hundred different tents.

**Source:** Secs. 1, 2.

## 2. Reading or translating?

> There are two ways. You can translate the model. A tool generates a finished C programme from it, tailor-made. It's fast. But if you change the model, you have to generate anew, compile anew, test anew, and install all of it.
>
> Or you can have the model read. There's one small, fixed programme on the device, an interpreter. The model's just a file with a list: first do this, then that. If you change the model, you only swap the file.
>
> Interpreters have a bad reputation. They're supposed to be slow. Think of Python: for each small addition, it has to look up what's to be done.
>
> But here, the individual steps are huge. "Do this convolution." That's a million multiplications. Whether you spend another hundred steps before that looking up what to do makes no difference.
>
> So they choose the interpreter. That's the central decision in the paper. And it can be checked with a number.

**On screen:** two ways from the model to the chip: a printing press (new book for every change) and a reader with an exchangeable sheet of music. Then the timeline: a tiny strip "look up", a long bar "calculate".

```math
\text{Overhead}=\frac{n_{\text{ops}}\cdot t_{\text{lookup}}}{\sum_it_i+n_{\text{ops}}\cdot t_{\text{lookup}}}
```

**Source:** Sec. 3 (Design principles), Sec. 4.1.

## 3. What does the reader cost?

> They measure it. Recognising a person in a picture, nineteen million clock ticks. The administration: less than zero point one percent.
>
> And a tiny model that listens for a single word. Only forty-five thousand ticks. There, the administration's three to four percent. You notice: the smaller the model, the more the look-up counts.
>
> Remember the formula as a rule. The overhead's a fixed amount per step. If the steps are large, it disappears. If the steps are small, it eats you up. That's true for interpreters. For function calls, for meetings, for messages between two computers in a robot, too.

**On screen:** two pies: person detection, with a slice you can hardly see; keyword, with a small but visible one. The slice is the same size in absolute terms, more or less, only the pie differs.

**Source:** Sec. 5.2, Table 2 (Cortex-M4: 18,990.8K ticks and < 0.1%; 45.1K ticks and 3.3%, with optimised kernels 4.1%).

## 4. Only take what you need

> The large TensorFlow has over fourteen hundred kinds of operation. The version for phones, around a hundred and thirty. A single model perhaps needs five.
>
> If you packed all of them in, the flash would be full before the model gets there. But the interpreter doesn't know in advance what'll be in the file.
>
> The solution's a list. You, as the developer, write down: my device can do convolution, depthwise, average, softmax. Only these are linked in. They call it the operator resolver. If the model asks for something that isn't on the list, there's an error right at the start, not in the middle.
>
> And this list's also the door for the chip manufacturers. In the place of the ordinary convolution, enter the fast one, from CMSIS, for example. The model doesn't notice. The rest of the programme doesn't either.

**On screen:** a toolbox with 130 tools. Five are taken out, and put onto a small board. One of them is swapped for a golden one: "CMSIS-NN".

**Source:** Secs. 4.1, 4.7, 4.8.

## 5. One single block of memory

> Now the heart of it. Memory. The rule's strict: after the start, nobody asks for memory any more. Everything has to be settled beforehand.
>
> You give the interpreter one block. An arena. A hundred kilobytes, for example. It has to make do with that.
>
> In it, there are two kinds of things. Some have to live as long as the programme does: tables, settings. Others only live for a short time: the intermediate results of a layer.
>
> So they let two piles grow towards each other. The short-lived things from the left, the long-lived things from the right. In the middle, there's the free space. If they collide, the memory's too small. And you get to know that right at the start. Not after three weeks, in the field.
>
> That's worth more than it sounds. A programme that never asks for memory can't run out of it either.

**On screen:** a long bar. Blue blocks grow from the left, orange ones from the right. In one version, they meet: a red flash, "too small", at second zero.

```math
\text{Arena}\ \ge\ \text{head (short-lived)}+\text{tail (long-lived)}
```

**Source:** Sec. 4.4.1, Fig. 3 (two-stack allocation; later an additional middle section for temporary things).

## 6. Tetris with lifetimes

> And for the short-lived ones, there's a riddle. Each intermediate result has a size and a lifetime. From the step in which it's created, to the last one in which it's needed. Two that don't live at the same time may use the same place.
>
> Draw it as a rectangle. The width is the lifetime, the height the size. Now push the rectangles together so that nothing overlaps, and the pile stays as low as possible. That's Tetris.
>
> The best solution's hard to find. So take a rule of thumb. Sort them by size. The largest first. Put each into the lowest gap that it fits into.
>
> An example. Four results: fifty, forty, thirty and twenty kilobytes. One after the other, that'd be a hundred and forty. But the fifty only overlaps with the forty, and the forty with the thirty. So the thirty can go to where the fifty was before. And the twenty finds a place, too. In the end: ninety.

**On screen:** four rectangles over a time axis. First, stacked: 140. Then they fall one after the other, the largest first, into gaps. The height ends at 90.

```math
\min\max_i(o_i+s_i)\quad\text{s.t. if lifetimes overlap: }[o_i,o_i+s_i)\cap[o_j,o_j+s_j)=\varnothing
```

**Source:** Sec. 4.4.2, Fig. 4 (first-fit decreasing). The example is ours: sizes 50, 40, 30, 20 with lifetimes 0–1, 1–2, 2–3, 3–4; the lower bound is 50 + 40 = 90.

## 7. How small, how fast?

> The interpreter itself: under two kilobytes of memory. The person model needs eighty-two in total. The word model: just under thirteen.
>
> And the speed? They take the simple kernels first, then the optimised ones. On an Arm chip, four times faster. On a signal processor for sound, almost eight times. The same model, the same file. Only a different tool in the box.
>
> That's the proof that the design works. A chip manufacturer can put all of their skill into a single operation. And every model in the world benefits from it, without anyone having to know.

**On screen:** the memory bar: 82 KB, with a wafer-thin slice "interpreter < 2 KB". Then two pairs of bars for time: 3.9×, 7.7×.

**Source:** Tables 2, 3 (person model on Cortex-M4: 18,990.8K → 4,857.7K ticks; on HiFi Mini: 387,341.8K → 49,952.3K; memory 81.79 KB and 12.80 KB).

## 8. What it doesn't do

> No tool can do everything. The shapes have to be fixed in advance. A sentence of variable length? Not intended. Because otherwise, you couldn't plan the memory.
>
> A call blocks. While the network's calculating, that thread does nothing else. For a robot, that's a real question. If the picture takes two hundred milliseconds, and the motors want to be controlled every millisecond, then the control has to be able to interrupt. So put it into an interrupt, or onto a second core. Never into the same loop behind the network.
>
> And the interpreter works through one step after the other, in the given order. Tricks such as patches, from MCUNet version two, don't fit in without further work. That's why the M I T group built its own engine, with generated code, and gained speed with it. The old argument, reading or translating, isn't over.

**On screen:** a time axis: network, 200 ms. Over it, small ticks every millisecond: "motor". In the first version, 200 ticks are missing. In the second, the ticks cut through the network's bar.

**Source:** Secs. 4.5, 4.6, 4.7. The robot example is ours; comparison with TinyEngine: see [MCUNet](../efficient-architectures/mcunet.md).

## 9. Planning before running

> Let me put the three ideas together. Because you can use them without ever touching this software.
>
> Separate what changes from what stays. The model's data, the reader's code. Then you can improve one without breaking the other.
>
> Make the overhead countable. A fixed amount per step. And then make sure that the steps are large.
>
> And settle at the start what you can settle at the start. A robot that says in the first second "I don't have enough memory" is a good robot. One that says it on the stairs isn't.
>
> There's only one question left now. If everyone claims to be the fastest: who's right?

**On screen:** three cards. Then a robot at the foot of a staircase, with a sign: "arena: OK". In the background, a podium, on which seven people are jostling for first place.

**Source:** synthesis ours; see [MLPerf Tiny](mlperf-tiny.md).

## Maths sheet

**M1. Overhead.** n·c/(T + n·c).

**M2. Lower bound.** max_t Σ_{i alive at t} s_i. No planner can get below that.

**M3. First-fit decreasing.** Sort by s_i; for each i: the smallest offset that doesn't collide with buffers already placed that overlap in time. O(n²).

**M4. Not always optimal.** The general problem is NP-hard (dynamic storage allocation). That's why you can also hand over a plan that was calculated offline.

**M5. Several models.** If they never run at the same time, they share the head: max instead of sum. The tails add up.

**M6. Control loop.** Blocking time t_net > T_ctrl requires interruptibility, or a second core. A policy with π at 10 Hz and a controller at 1 kHz is the usual division.

## Build sheet

| Setting | Value | From |
|---|---|---|
| Model format | FlatBuffer, read directly from flash, operations sorted in order | Sec. 4.3 |
| Memory | an arena provided by the application | Sec. 4.4 |
| Planning | first-fit decreasing, or an offline plan in the metadata | Sec. 4.4.2 |
| Shapes | fixed | Sec. 4 |
| Test boards | Cortex-M4 at 96 MHz, HiFi Mini at 10 MHz | Table 1 |

```python
def plan(bufs):                                        # (size, first, last)
    placed = []
    for i in sorted(range(len(bufs)), key=lambda i: -bufs[i].size):
        b = bufs[i]
        busy = sorted((p.off, p.off + p.size) for p in placed if p.first <= b.last and b.first <= p.last)
        off = 0
        for lo, hi in busy:
            if off + b.size <= lo: break
            off = max(off, hi)
        placed.append(Placed(off, *b))
    return placed, max(p.off + p.size for p in placed)

def invoke(model, arena, resolver):
    for op in model.ops:                               # topologically sorted
        resolver[op.code](op, arena)                   # no allocation in here
```

**Tests for the future code**
1. The example with 50, 40, 30, 20: height 90.
2. No two buffers that live at the same time overlap (1,000 random graphs).
3. The height is never below the bound M2. How often is it exactly there?
4. An unknown operation: an error at initialisation, not in `invoke`.
5. Overwrite dead buffers with garbage: the result remains the same.

**Start small.** The planner as an animation with rectangles. Then a mini interpreter in Python with four operations and a NumPy arena.

## Check yourself
1. Why are ReLU operations in place such a gain for the planner?
2. Your model has 200 tiny operations. Interpreter or generated code?
3. Where in your robot's software is memory requested while it's running?
