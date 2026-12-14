# Ubuntu setup

Ubuntu 24.04 with Isaac Lab 3.0.0, on a laptop with an RTX 5070 (8 GB). The exact versions are in [`versions.txt`](versions.txt).

## Ubuntu next to Windows

Both systems are on the same drive. Windows stays as it was, Ubuntu gets 150 GB and is only for Isaac Lab.

1. In Windows: turn off Fast Startup and hibernate with `powercfg /h off`, so Windows really shuts down.
2. Shrink C: by 150 GB (153600 MB) in Disk Management. Leave the new space empty.
3. Download Ubuntu 24.04 from [releases.ubuntu.com](https://releases.ubuntu.com/24.04/), compare its SHA256 with the one on the site, and write it to a USB stick with Rufus.
4. Start from the stick. Tick the third-party software for graphics and Wi-Fi: this also installs the NVIDIA driver. Secure Boot can stay on.
5. Choose **Manual installation**, never "Erase disk". Make one Ext4 partition with mount point `/` in the free space. Before pressing Install, check that only the new partition gets formatted.
6. Update Ubuntu and restart. `nvidia-smi` now has to show the GPU and driver 580.65.06 or higher.

   ```bash
   sudo apt update && sudo apt full-upgrade -y
   ```

## Isaac Lab

Isaac Lab stays outside this repo. It runs on Newton, so Isaac Sim is not installed.

1. Install the tools. git-lfs is for the robot arm course, Cartpole works without it.

   ```bash
   sudo apt install git git-lfs curl
   ```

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

6. Test it on new starts with [`check_cartpole.py`](check_cartpole.py). `play` has to run first, because it saves `policy.pt`:

   ```bash
   uv run python PATH/TO/check_cartpole.py logs/rsl_rl/cartpole_direct/RUN/exported/policy.pt
   ```

## Does it work

Checked on 14 December 2026 with the training command above: 4,096 robots, 150 iterations, seed 42.

| Check | Result |
|---|---|
| Training time | 37 seconds, 85 seconds with starting up |
| Mean reward | 4.93. The course shows 4.94 for its own version of Cartpole |
| Mean episode length | 300 of 300 steps |
| GPU memory in use | 355 MiB at most, read once per second with `nvidia-smi` |

The trained robot was also tested separately with `check_cartpole.py`, on 256 random starts with another seed. Angle of the pole, 0 is upright:

| | Mean at the start | Mean at the end | Largest at the end |
|---|---|---|---|
| Trained | 23° | 0.2° | 0.4° |
| No force on the cart | 23° | 166° | 180° |

`Metrics/success_rate` in the training log only means that the cart stayed on the track until the time was up. The robot without any force also never left the track, with its pole hanging down. So that number does not say that the pole is upright.

## Steps and problems

One row per step that mattered, also when nothing went wrong.

| Step | What happened | Cause | Fix | Time |
|---|---|---|---|---|
| Ubuntu installation | *to fill in* | | | |
| NVIDIA driver | Works, also with Secure Boot on | The Ubuntu installer added driver 620 (open), signed by Canonical | None needed | Part of the install |
| Isaac Lab packages | Installed without errors | | None needed | 2 minutes |
| Viewer | Warning once during `play`: CUDA/OpenGL interoperability is not available. It still works | Probably the two GPUs: the desktop runs on the AMD one, the simulation on the NVIDIA one | None needed | |
