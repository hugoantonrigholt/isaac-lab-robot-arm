# Experiments

Every experiment gets its own folder with a `README.md` and its results. The prediction is written down before the run, and only one thing changes at a time.

| # | Experiment | Robot | What it prepares | Status |
|---|---|---|---|---|
| 1 | Short training against long training | Cartpole | Reading a training log | Planned |
| 2 | Switch off one part of the reward | Cartpole | Experiment 5 | Planned |
| 3 | The same training with three seeds | Cartpole | Experiment 6 | Planned |
| 4 | How many robot arms fit on 8 GB | Course arm | The size of the own task | Planned |
| 5 | Change one part of the reward | Course arm | Writing the own reward, and setting the targets | Planned |
| 6 | Three trainings, with the part 0, 1, 2, 3, 4 and 5 cm away | Own task | The answer to the test question | Planned |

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
