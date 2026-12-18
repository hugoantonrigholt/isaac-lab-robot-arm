# Experiments

Every experiment has its own folder with a `README.md` and its results. The prediction is written down before the run, and only one thing changes at a time.

| # | Experiment | Robot | What it prepares | Status |
|---|---|---|---|---|
| 1 | [Short training against long training](1-short-against-long-training/README.md) | Cartpole | Reading a training log | Planned |
| 2 | [Switch off one part of the reward](2-one-reward-part-off/README.md) | Cartpole | Experiment 5 | Planned |
| 3 | [The same training with three seeds](3-three-seeds/README.md) | Cartpole | Experiment 6 | Planned |
| 4 | [How many robot arms fit on 8 GB](4-arms-on-8-gb/README.md) | Course arm | The size of the own task | Planned |
| 5 | [Change one part of the reward](5-change-one-reward-part/README.md) | Course arm | Writing the own reward, and setting the targets | Planned |
| 6 | [Three trainings, with the part 0, 1, 2, 3, 4 and 5 cm away](6-part-moved-0-to-5-cm/README.md) | Own task | The answer to the test question | Planned |

Experiments 1 to 3 use the Cartpole project from the course, `IsaacLabTutorial-Balance-Cartpole`.

## Template

```
# Experiment N: title

**Question:**

**Prediction:** what I expect and why

**What I changed:** one thing, and the command I ran

**Result:** numbers, plot or video

**Explanation:** why it happened, and where my prediction was wrong
```
