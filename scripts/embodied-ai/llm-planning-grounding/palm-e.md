# PaLM-E: images as words in a sentence

**Paper:** Driess et al. (Google), ICML 2023, [arXiv:2303.03378](https://arxiv.org/abs/2303.03378)
**The question:** can one large language model see, plan for a robot and answer questions, without forgetting how to write?
**By the end you can:** inject any sensor into a language model with a linear layer, set up the loss on mixed sequences, and explain what size has to do with forgetting.
**Assumed:** transformers, embeddings, ViT. **Built here:** multimodal sentences, projection layers, co-training, catastrophic forgetting. Watch [SayCan](saycan.md) first.

Lines starting with `>` are narration, spoken word for word.

## 1. A blind planner

> SayCan had a clever language model. But it was blind. It received a sentence, and suggested something. What was in the room, only the value function knew. And that could only say one thing: this skill works, or it doesn't.
>
> Now, somebody says: "sort the blocks into the corners by colour." The planner would have to know which blocks are lying where. Which one's already in the corner. Which one's hidden behind another. You can't press that into five hundred numbers between zero and one.
>
> You could describe the scene in words. "There's a red block at the top left." But who writes that? And which details do you leave out?
>
> There's a more direct way. Let the model look at the image itself. The question's just: how do you get an image into something that can only read words?

**On screen:** the planner with a blindfold. A long description in words, which gets more and more complicated. Then the blindfold comes off.

**Source:** Sec. 1.

## 2. What a word is, for a model

> What does a language model do with the word "apple"? It looks up a vector in a table. A few thousand numbers. From this point on, there are no more words. There are only vectors, one after the other.
>
> The transformer doesn't know where a vector comes from. It could be from the table. Or from somewhere else.
>
> So take an image. Send it through a vision network. That gives you vectors, one per tile of the image. They have the wrong length, and they speak a different language. So a matrix that translates them. After that, they look like words. Words that aren't in any dictionary.
>
> And then you insert them into the sentence. "What's happened between", then two hundred and fifty-six image vectors, "and", again two hundred and fifty-six, "question mark". The authors call that a multimodal sentence.

**On screen:** the sentence as a row of coloured cards. Between the text cards, there are image cards. A small matrix turns image features into cards of the same size.

```math
x_i=\begin{cases}\gamma(w_i)&\text{word: from the table}\\ \phi_j(O_j)_i&\text{sensor: }\phi_j=\text{network + affine map }\psi\end{cases}
```

**Source:** Sec. 3, Eq. 3. The number of image vectors is our illustration.

## 3. Anything can be a word

> And it doesn't stop at images. The robot's state, a list of joint angles? A small network turns it into a vector. Another word. A scene that's been divided into objects? One word per object.
>
> They try out several eyes. A large, pretrained vision network. A smaller one, trained from scratch. And one that divides the scene into objects by itself, without anybody telling it where they are.
>
> For planning with many blocks, the last one wins. If there are three objects in the picture, then you want three words. Not two hundred and fifty-six tiles, from which you first have to piece together what belongs together.
>
> That's a point that easily gets lost with today's large models. How you cut up the world decides what's easy to think about.

**On screen:** the same scene three times: as a vector of numbers, as a grid of tiles, as three coloured silhouettes. Below each: the number of "words".

**Source:** Sec. 4 (state vector, ViT-4B/22B, OSRT object slots), Table 1.

## 4. One loss for everything

> What's trained? The model gets the beginning, with images, sensors and the question. It has to continue the text. Cross-entropy on the words of the answer. For the images, no loss. It isn't supposed to predict images. It's supposed to read them.
>
> For a robot, the answer is a plan. "One: push the yellow block to the green one." A low-level policy carries it out. It's a different, smaller network that understands short sentences like these. While it works, PaLM-E looks at the new picture, and writes the next step. Once a second.
>
> So the policy is once again two-storeyed. Above, a language model with a log probability for each word. Below, a trained hand at five hertz.
>
> And compared with SayCan? The value function has gone. The knowledge of what's possible in the room is now in the image, and in the training data. That's more elegant. But it's also less certain, because nobody checks whether the suggested step can be done at all.

**On screen:** the row of cards: grey (no loss), then coloured (loss on every word). Then the loop with 1 Hz above, 5 Hz below.

```math
\mathcal L=-\frac{1}{|\text{answer}|}\sum_{i\in\text{answer}}\log p_\theta(w_i\mid x_{1:i-1})
```

**Source:** Secs. 3, 5, 6.3, Fig. 7a.

## 5. The menu

> The training mix isn't only robots. On the contrary. Images with captions. Questions about images. Texts. The robot data makes up eight point nine percent.
>
> We've had something like that with pi zero point five: two point four percent. Again and again, the same experience. The robot data teaches what a robot does. Everything else teaches what the world is.
>
> They test it with a task on a simulated table. Only one percent of the robot data is used, three hundred and twenty examples. A model that was only trained on robot data makes a mess of it. If images and questions from the web come along, it works well.
>
> In a comparison with SayCan, which was given perfect value functions there: thirty-nine percent against eighty-three.

**On screen:** the cake with a small slice of 8.9%. Then the bars 30.6 and 74.1, and the bars 38.7 and 82.5.

**Source:** Sec. 5, App. A, Table 6; Sec. 6.2, Table 1 (object-centric version). Robot data only against the full mixture: 30.6 and 74.1 (Table 1, ViT-4B, first planning task).

## 6. The larger, the less it forgets

> Now the most interesting finding, for me. If you fine-tune a language model for something new, then it normally loses the old. It learns to control robots, and can no longer write a summary. That's called catastrophic forgetting.
>
> They measure this for three sizes. On a collection of tasks for writing text. The small model, twelve billion parameters: it loses eighty-seven percent of its ability. It's practically ruined. The large one, five hundred and sixty-two billion: not quite four percent.
>
> The same training, the same data. Only the size is different.
>
> Why might that be? Picture a huge space, with room everywhere. The new things only need a small shift in some direction in which nothing old is stored. In a small space, every direction's already taken. Whatever you move, you knock something over.

**On screen:** two rooms, a small one full of furniture, and a hall. The same new cupboard is pushed in. In the small one, everything falls over. Then the bars 87.3 and 3.9.

**Source:** Sec. 6.6, Table 8. The picture with the rooms is an intuition, not a proof.

## 7. Or simply freeze it

> There's a cheaper way not to forget. Don't touch the language model at all. Only train the eye and the small translation matrix. The language stays as it was, by construction.
>
> That works amazingly well. For questions about images, the frozen model with twelve billion parameters is quite good. The images learn to be words that the model already understands.
>
> For robot tasks, it's sometimes not enough. If something is needed that the model has never thought, no translation helps.
>
> For your own experiments, this is the first thing to try. It costs little, and it can't break anything. And it tells you how much of your problem is a translation problem, and how much is really new.

**On screen:** the large block with a padlock. Only the small matrix in front of it is coloured. The gradient passes through the lock, but doesn't change anything inside.

**Source:** Sec. 5, Table 5, Sec. 7 (12B frozen: 70.3 on VQAv2).

## 8. On the robot

> Then the real thing. A mobile robot in a kitchen. "Bring me the bag of rice crisps from the drawer." PaLM-E writes the steps, and a policy, R T one, carries them out. A person takes the bag away again and puts it back. The next picture shows that. The next step takes it into account. The loop is closed, without anybody having written a success detector. It's simply in the image.
>
> And on the table with the coloured blocks: "push everything that's red to the cup". It works for objects that it didn't see in training. A toy turtle, for example.
>
> But these are demonstrations, for the most part. In the simulated table, there are numbers, and there, the larger model is better in two of three tasks. So size helps. Not everywhere.

**On screen:** the sequence with the bag: step, picture, disturbance, new step. The success detector from the last video is crossed out: "it's in the picture".

**Source:** Secs. 6.3, 6.4, Figs. 5 and 7. The details of the drawer scene are from the paper's demonstrations; check the wording against Fig. 1.

## 9. The bridge

> PaLM-E can see, talk and plan. But it can't move. It writes sentences, and somebody else has to carry them out.
>
> The next step suggests itself. If images can be words, then why not movements, too? Not at the entrance, but at the exit. That was R T two, a few months later. And one of its two base models was precisely this one, in the version with twelve billion.
>
> So the picture to keep is the row of cards. Text, image, sensor, all of the same size, all in one row. If you've understood this row, you've understood the building plan of nearly every multimodal model today.

**On screen:** the row of cards. At its end, instead of a word, a card with "1 128 91 241 …" appears.

**Source:** see [RT-2](../vla-foundation-models/rt-2.md).

## Maths sheet

**M1. Projection.** ψ(z) = Wz + b, W ∈ ℝ^{k×d}. For vision features of 1,408 and an LLM width of 4,096, that's 5.8M parameters: tiny compared with the model.

**M2. Loss mask.** Only the answer counts. The prefix (images, sensors, question) has a weight of 0.

**M3. Frozen.** ∂L/∂W flows through the LLM; θ_LLM remains fixed. Memory for the activations is still needed.

**M4. Forgetting.** Relative loss: (score before − score after)/score before.

**M5. Policy.** Text plan: categorical per token, log π exact. The hand below it is separate.

## Build sheet

| Setting | Value | From |
|---|---|---|
| 12B | PaLM 8B + ViT-4B | Sec. 5 |
| 84B | PaLM 62B + ViT-22B | Sec. 5 |
| 562B | PaLM 540B + ViT-22B | Sec. 5 |
| Mixture | 8.9% robot data | Sec. 5, Table 6 |
| Other sensors | state via MLP; object slots via OSRT + MLP | Sec. 4 |
| Rates | plan 1 Hz, hand 5 Hz | Sec. 6.3 |
| Knowledge questions | OK-VQA 66.1 (562B) | Table 5 |
| Learning rate, batch | **not in our extraction** | n/a |

```python
def embed(sentence):
    out = []
    for part in sentence:
        if   isinstance(part, str):   out.append(lm.embed(tok(part)))
        elif isinstance(part, Image): out.append(proj_img(vit(part)))        # [N, d]
        elif isinstance(part, State): out.append(mlp_state(part.q)[None])
    return cat(out)

x = cat(embed(prefix), lm.embed(answer))
logits = lm(inputs_embeds=x)
loss = cross_entropy(logits[len(prefix_emb)-1:-1], answer)

for p in lm.parameters(): p.requires_grad = not frozen
```

**Tests for the future code**
1. A sentence with only text gives exactly the same result as the original model.
2. Exchange the image: the answer changes. Exchange it for noise: the answer becomes vague.
3. In the frozen version, all the text benchmarks are identical to before.
4. The loss doesn't change if you alter the targets in the prefix (they're masked).
5. Measure M4 for full training, LoRA and frozen.

**Start small.** A language model with 0.5B parameters, a small frozen CLIP, one linear layer. Task: which block's on the left? A few thousand synthetic images.

## Check yourself
1. Why is there no loss on the image positions? What would change if there were?
2. What did you lose when the value function from SayCan went away?
3. How would you put a force curve of 200 measurements into the sentence? As how many words?
