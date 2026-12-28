# Hinton Atlas — 2024, Learning Algorithms

> 17 quotes from 2024 whose primary topic is `Learning Algorithms`. These quotes are also listed in the [topic index](../../index/by-topic/learning-algorithms.md). Entry format: `SCHEMA.md`.

### Q3329

> The way it attends to relevant parts of the visual input seems almost human, though its attending in parallel as well as sequentially.

- **date**: 2024-01-08
- **venue**: Geoffrey Hinton (@geoffreyhinton) on X — archived mirror timeline (lightbrd snapshot of 2025-07-25; TwStalker snapshot of 2025-09-05)
- **medium**: x
- **source_url**: https://web.archive.org/web/20250725143118/https://lightbrd.com/geoffreyhinton
- **locator**: Post of 2024-01-08 (post ID not captured by the archived mirror)
- **topics**: ["Learning Algorithms","Digital & Biological Intelligence"]
- **tier**: A
- **note**: Posted from @geoffreyhinton; text verified in the archived mirror timeline captured 2025-07-25 (lightbrd via Wayback Machine); live x.com requires login. Comment on a Vayu Robotics research post about attention maps.

---

### Q1100

> That's the back propagation algorithm. You do it with calculus in the cain rule, and that is more efficient than the mutation method by a factor of the number of weights in the network.

- **date**: 2024-02-29
- **venue**: University of Oxford — Prof. Geoffrey Hinton - "Will digital intelligence replace biological intelligence?" Romanes Lecture
- **medium**: lecture
- **source_url**: https://www.youtube.com/watch?v=N1TEjTeQeg0
- **locator**: YouTube English captions 00:03:50–00:04:01
- **topics**: ["Learning Algorithms","AI History"]
- **tier**: B
- **note**: On why backpropagation beats random mutation. Manual English YouTube captions (not auto-generated); Hinton delivers the whole Romanes Lecture, so speaker attribution is direct; caption errors preserved.

---

### Q0153

> But once you have multiple layers, it's very, very hard to understand what a neuron deep inside the system is really doing, because it's its marginal effect that counts. And its marginal effect is very different depending on what the other neurons are doing, depending on the input.

- **date**: 2024-05-31
- **venue**: AI for Good Global Summit 2024 — Keynote interview with Geoffrey Hinton and Nicholas Thompson (ITU, Geneva)
- **medium**: interview
- **source_url**: https://dig.watch/event/ai4good2024/keynote-interview-with-geoffrey-hinton-remote-and-nicholas-thompson-in-person
- **locator**: Section on interpretability — individual neurons in deep networks
- **topics**: ["Learning Algorithms","Language Models & Understanding","AI Risk & Alignment"]
- **tier**: B
- **note**: On why understanding individual neurons becomes hard in multilayer networks: what a deep neuron does depends on its marginal effect, which shifts with context. Source is Digital Watch Observatory's DiploAI automatic transcript (not an official record; ASR errors possible). Official session page: https://aiforgood.itu.int/?p=26880 (video: https://www.youtube.com/watch?v=dNjClDI6zT4); replay dated 2024-06-18 for the summit session of 30–31 May 2024.

---

### Q0171

> The whole point of a Hopfield net is that each neuron can locally compute what it needs to do in order to reduce the energy, where energy is badness.

- **date**: 2024-12-08
- **venue**: Nobel Prize Lecture in Physics 2024 — "Boltzmann Machines" (Aula Magna, Stockholm University)
- **medium**: lecture
- **source_url**: https://singjupost.com/transcript-of-nobel-prize-lecture-geoffrey-hinton-nobel-prize-in-physics-2024/
- **locator**: Section "Understanding Hopfield Networks"
- **topics**: ["Learning Algorithms","AI History"]
- **tier**: B
- **note**: Explains how a binary Hopfield net works: each neuron locally lowers the energy, which Hinton defines as the negative of a configuration's 'goodness' (badness). Third-party transcript (Singju Post).

---

### Q0174

> The visible neurons are where you show it a sensory input, maybe a binary image. The hidden neurons are where it constructs the interpretation of that sensory input, and the energy of a configuration of the network represents the badness of the interpretation, so we want low energy interpretations.

- **date**: 2024-12-08
- **venue**: Nobel Prize Lecture in Physics 2024 — "Boltzmann Machines" (Aula Magna, Stockholm University)
- **medium**: lecture
- **source_url**: https://singjupost.com/transcript-of-nobel-prize-lecture-geoffrey-hinton-nobel-prize-in-physics-2024/
- **locator**: Section "Constructing Interpretations"
- **topics**: ["Learning Algorithms","AI History"]
- **tier**: B
- **note**: Explains visible versus hidden neurons in their interpretation network, with energy representing how bad an interpretation is. Third-party transcript (Singju Post).

---

### Q0175

> So the problem of vision is to go backwards from the single line in the image to figure out which of these edges is really out there.

- **date**: 2024-12-08
- **venue**: Nobel Prize Lecture in Physics 2024 — "Boltzmann Machines" (Aula Magna, Stockholm University)
- **medium**: lecture
- **source_url**: https://singjupost.com/transcript-of-nobel-prize-lecture-geoffrey-hinton-nobel-prize-in-physics-2024/
- **locator**: Section "From 2D Lines to 3D Interpretations"
- **topics**: ["Learning Algorithms","AI History"]
- **tier**: B
- **note**: Frames vision as an inverse problem: going backwards from lines in the image to the 3D edges that could have caused them. Third-party transcript (Singju Post).

---

### Q0176

> It's not what you first expect, which is that the system is settled to a stable state. What's stabilized is not the state of the system. What's stabilized is a far more abstract thing that's hard to think about. It's the probability distribution over configurations of the system.

- **date**: 2024-12-08
- **venue**: Nobel Prize Lecture in Physics 2024 — "Boltzmann Machines" (Aula Magna, Stockholm University)
- **medium**: lecture
- **source_url**: https://singjupost.com/transcript-of-nobel-prize-lecture-geoffrey-hinton-nobel-prize-in-physics-2024/
- **locator**: Section "Understanding Thermal Equilibrium"
- **topics**: ["Learning Algorithms","AI History"]
- **tier**: B
- **note**: On thermal equilibrium: what stabilizes is the probability distribution over configurations, not any single state of the system. Third-party transcript (Singju Post).

---

### Q0178

> That's it for the physics. So let's imagine generating an image now, not interpreting an image, but generating an image. To generate an image, you start by picking random states for all of the hidden neurons and the visible neurons.

- **date**: 2024-12-08
- **venue**: Nobel Prize Lecture in Physics 2024 — "Boltzmann Machines" (Aula Magna, Stockholm University)
- **medium**: lecture
- **source_url**: https://singjupost.com/transcript-of-nobel-prize-lecture-geoffrey-hinton-nobel-prize-in-physics-2024/
- **locator**: Section "Generating Images"
- **topics**: ["Learning Algorithms","AI History"]
- **tier**: B
- **note**: Transition from interpreting images to generating them, starting from random states of hidden and visible neurons. Third-party transcript (Singju Post).

---

### Q0179

> The aim of learning in a Boltzmann machine is to ensure that when the network generates images—essentially dreaming or randomly imagining things—those images resemble the ones it perceives when processing real images.

- **date**: 2024-12-08
- **venue**: Nobel Prize Lecture in Physics 2024 — "Boltzmann Machines" (Aula Magna, Stockholm University)
- **medium**: lecture
- **source_url**: https://singjupost.com/transcript-of-nobel-prize-lecture-geoffrey-hinton-nobel-prize-in-physics-2024/
- **locator**: Section "The Boltzmann Distribution and Machine Learning"
- **topics**: ["Learning Algorithms","AI History","Analogy"]
- **tier**: B
- **note**: On the learning goal of a Boltzmann machine: making images generated during 'dreaming' resemble perceived real images so hidden units capture underlying causes. Third-party transcript (Singju Post).

---

### Q0181

> What the learning is doing is lowering the energy of configurations the network derives from real data during the wake phase, and raising the energy of configurations during the sleep phase. You're essentially teaching it to believe in what you see when awake and disbelieve what you dream when asleep.

- **date**: 2024-12-08
- **venue**: Nobel Prize Lecture in Physics 2024 — "Boltzmann Machines" (Aula Magna, Stockholm University)
- **medium**: lecture
- **source_url**: https://singjupost.com/transcript-of-nobel-prize-lecture-geoffrey-hinton-nobel-prize-in-physics-2024/
- **locator**: Section "The Simple Learning Algorithm"
- **topics**: ["Learning Algorithms","Analogy","AI History"]
- **tier**: B
- **note**: On the wake/sleep learning procedure; 'wake' and 'sleep' are the two phases of the Boltzmann-machine learning algorithm. Third-party transcript (Singju Post).

---

### Q0182

> Somehow these correlations measured in these two situations tell a weight everything it needs to know about all other weights. This is surprising because in an algorithm like backpropagation, which all neural nets now use, you require a backward pass to convey information about other weights, and that backward pass behaves very differently from the forward pass.

- **date**: 2024-12-08
- **venue**: Nobel Prize Lecture in Physics 2024 — "Boltzmann Machines" (Aula Magna, Stockholm University)
- **medium**: lecture
- **source_url**: https://singjupost.com/transcript-of-nobel-prize-lecture-geoffrey-hinton-nobel-prize-in-physics-2024/
- **locator**: Section "The Correlation Difference"
- **topics**: ["Learning Algorithms","AI History"]
- **tier**: B
- **note**: Contrasts Boltzmann-machine learning (two correlations) with backpropagation, which requires a separate backward pass unlike the forward pass. Third-party transcript (Singju Post).

---

### Q0183

> In the forward pass, you're communicating activities of neurons to later layers of neurons. In the backward pass, you're conveying sensitivities—a different kind of quantity altogether.

- **date**: 2024-12-08
- **venue**: Nobel Prize Lecture in Physics 2024 — "Boltzmann Machines" (Aula Magna, Stockholm University)
- **medium**: lecture
- **source_url**: https://singjupost.com/transcript-of-nobel-prize-lecture-geoffrey-hinton-nobel-prize-in-physics-2024/
- **locator**: Section "The Correlation Difference"
- **topics**: ["Learning Algorithms","Digital & Biological Intelligence"]
- **tier**: B
- **note**: Distinguishes the forward pass (neuron activities) from the backward pass (sensitivities) in backpropagation. Third-party transcript (Singju Post).

---

### Q0184

> This makes backpropagation rather implausible as a theory of how the brain works. When Terry and I developed this learning procedure for Boltzmann machines, we were completely convinced it must be how the brain works. We decided we were going to get the Nobel Prize in physiology or medicine.

- **date**: 2024-12-08
- **venue**: Nobel Prize Lecture in Physics 2024 — "Boltzmann Machines" (Aula Magna, Stockholm University)
- **medium**: lecture
- **source_url**: https://singjupost.com/transcript-of-nobel-prize-lecture-geoffrey-hinton-nobel-prize-in-physics-2024/
- **locator**: Section "The Correlation Difference"
- **topics**: ["Learning Algorithms","Digital & Biological Intelligence","Research Career","AI History"]
- **tier**: B
- **note**: Argues backpropagation is implausible as a brain theory, then recalls that he and Terry Sejnowski expected a Nobel in physiology or medicine for Boltzmann machines. Third-party transcript (Singju Post).

---

### Q0193

> The idea of using unlearning during sleep, though, to get an algorithm that's more biologically plausible and avoids the backward-past-the-back propagation, I still think there's a lot of mileage in that idea.

- **date**: 2024-12-08
- **venue**: Nobel Prize Lecture in Physics 2024 — "Boltzmann Machines" (Aula Magna, Stockholm University)
- **medium**: lecture
- **source_url**: https://singjupost.com/transcript-of-nobel-prize-lecture-geoffrey-hinton-nobel-prize-in-physics-2024/
- **locator**: Section "The Role of Restricted Boltzmann Machines"
- **topics**: ["Learning Algorithms","Digital & Biological Intelligence","Memory"]
- **tier**: B
- **note**: On still finding 'a lot of mileage' in learning by unlearning during sleep. 'Backward-past-the-back' is reproduced as printed in the Singju Post transcript. Third-party transcript (Singju Post).

---

### Q0194

> And I'm still optimistic that when we do eventually understand how the brain learns, it will turn out to involve using sleep to do unlearning.

- **date**: 2024-12-08
- **venue**: Nobel Prize Lecture in Physics 2024 — "Boltzmann Machines" (Aula Magna, Stockholm University)
- **medium**: lecture
- **source_url**: https://singjupost.com/transcript-of-nobel-prize-lecture-geoffrey-hinton-nobel-prize-in-physics-2024/
- **locator**: Section "The Role of Restricted Boltzmann Machines"
- **topics**: ["Learning Algorithms","Digital & Biological Intelligence","Memory"]
- **tier**: B
- **note**: Closing optimism that sleep-based unlearning will turn out to be part of how the brain learns. Third-party transcript (Singju Post).

---

### Q4434

> worked a little bit better than the best existing techniques for recognizing fragments of phonemes in speech and that then changed the speech recognition community.

- **date**: 2024-12-08
- **venue**: CTV News — Nobel recipient Geoffrey Hinton wishes he thought of AI safety sooner (by The Canadian Press)
- **medium**: speech
- **source_url**: https://www.ctvnews.ca/sci-tech/article/nobel-recipient-geoffrey-hinton-wishes-he-thought-of-ai-safety-sooner/
- **locator**: Nobel lecture — on speech recognition
- **topics**: ["Learning Algorithms","AI History"]
- **tier**: B
- **note**: Lowercase fragment: quoted mid-sentence in the reporter's narration; comma inside the closing quote before 'Hinton said' normalized to a period; on his students' 2009 phoneme-recognition result, Nobel lecture 2024-12-08, published 2024-12-08.

---

### Q1126

> But it was mainly scale. And we just didn't understand that this whole idea would only really come into its own when you had a lot of connections, and a lot of training data, and a huge amount of compute. So we couldn't have done it back then.

- **date**: 2024-12-17
- **venue**: Valence — AI Unpacked with Nobel Laureate Geoffrey Hinton
- **medium**: interview
- **source_url**: https://www.youtube.com/watch?v=9JlKg57GPgM
- **locator**: YouTube English captions 00:02:15–00:02:31
- **topics**: ["Learning Algorithms","AI History","Timelines"]
- **tier**: B
- **note**: On scale being the missing ingredient. Manual English YouTube captions (not auto-generated), unlabelled speakers; questions from the Valence host were excluded and Hinton's answers inferred from the Q&A context; caption errors preserved.

---
