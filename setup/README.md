# Ubuntu setup

Ubuntu 24.04 with Isaac Lab 3.0.0, on a laptop with an RTX 5070 (8 GB). The exact versions are in [`versions.txt`](versions.txt).

## Repeat it

Isaac Lab stays outside this repo. It runs on Newton, so Isaac Sim is not installed. No `sudo` needed after Ubuntu and the driver.

1. Install Ubuntu 24.04 and let the installer add the NVIDIA driver. `nvidia-smi` has to show the GPU.
2. Install uv, then open a new terminal:

   ```bash
   curl -LsSf https://astral.sh/uv/install.sh | sh
   ```

3. Get Isaac Lab and its packages (about 8 GB):

   ```bash
   git clone --depth 1 --branch v3.0.0 https://github.com/isaac-sim/IsaacLab.git
   cd IsaacLab
   uv sync --locked
   ```

4. Train Cartpole, from the IsaacLab folder:

   ```bash
   uv run isaaclab train --rl_library rsl_rl --task Isaac-Cartpole-Direct --seed 42 --viz none physics=newton_mjwarp
   ```

5. Watch the trained robot:

   ```bash
   uv run isaaclab play --rl_library rsl_rl --task Isaac-Cartpole-Direct --num_envs 16 --viz newton_gl physics=newton_mjwarp
   ```

## Does it work

Checked on 14 December 2026 with the training command above: 4,096 robots, 150 iterations, seed 42.

| Check | Result |
|---|---|
| Training time | 37 seconds, 85 seconds with starting up |
| Mean reward | 4.93. The course shows 4.94 for its own version of Cartpole |
| Mean episode length | 300 of 300 steps |
| GPU memory in use | 355 MiB at most, read once per second with `nvidia-smi` |

The trained robot was also tested separately, on 256 random starts with another seed. Angle of the pole, 0 is upright:

| | Mean at the start | Mean at the end | Largest at the end |
|---|---|---|---|
| Trained | 22° | 0.2° | 0.4° |
| No force on the cart | 23° | 166° | 180° |

`Metrics/success_rate` in the training log only means that the cart stayed on the track until the time was up. The robot without any force also never left the track, with its pole hanging down. So that number does not say that the pole is upright.

## Steps and problems

One row per step that mattered, also when nothing went wrong.

| Step | What happened | Cause | Fix | Time |
|---|---|---|---|---|
| NVIDIA driver | Works, also with Secure Boot on | The Ubuntu installer added driver 620 (open), signed by Canonical | None needed | Part of the install |
| uv | Not found in a terminal that was already open | The installer changes the PATH for new terminals | Open a new terminal | Seconds |
| Isaac Lab packages | Installed without errors | | None needed | 2 minutes |
| Moving the IsaacLab folder | The environment was made again after the move | It stores full paths | Delete `.venv` and run `uv sync --locked` again. The downloads are kept | Seconds |
| git-lfs | Not installed. Some pictures in Isaac Lab's docs are missing | They are stored with git-lfs | Not needed for Cartpole. The robot arm course does need it: `sudo apt install git-lfs` | |
| Viewer | Warning once during `play`: CUDA/OpenGL interoperability is not available. It still works | Probably the two GPUs: the desktop runs on the AMD one, the simulation on the NVIDIA one | None needed | |
