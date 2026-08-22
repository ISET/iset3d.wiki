# Local Rendering

Local rendering means MATLAB, the Docker daemon, and PBRT all run on the same
machine — your own laptop or desktop. No Stanford VPN, `orange`/`acorn`
account, or shared storage mount is involved. It's the default and the
recommended starting point; see [Getting Started](Getting-Started) for a
five-minute walkthrough to your first render.

This page covers the concepts behind local rendering in a bit more depth. For
the full step-by-step guide and troubleshooting detail, the canonical source
is [docs/setting-up-iset3d.md](https://github.com/ISET/iset3d/blob/master/docs/setting-up-iset3d.md)
in the ISET3D repository.

## How ISET3D Decides Where To Render

ISET3D stores its Docker configuration in one group of MATLAB preferences,
`ISETDocker`. A single field controls whether rendering is local or remote:

- **`remoteHost` empty → local.** MATLAB talks to the Docker daemon on your
  own machine. The scene is written to `iset3d/local/<sceneName>/`, PBRT
  renders it in place — no file copying — and the result is read straight
  back.
- **`remoteHost` set → remote.** Covered on the [Remote rendering](Remote-rendering)
  page.

## Getting Scenes Onto Your Machine

Most scenes are not stored in the GitHub repository. A few ship in the repo
under `data/scenes/` (for example `cornellbox`, `head`, and `low-poly-taxi`);
everything else is downloaded on demand from the public **Stanford Digital
Repository (SDR)** the first time you ask for it:

```matlab
thisR = piRecipeDefault('scene name','chessset');
```

This looks for the scene locally, doesn't find it, downloads the `.zip` from
SDR into a git-ignored cache (`data/scenes/web/`), and unzips it. Later calls
reuse the cached copy. To browse what's available, use `ieWebGet('list')`,
`ieWebGet('browse','iset3d-scenes')`, or `piSDRSceneNames`. This path needs
only an internet connection — it does not touch the Stanford database or the
`acorn` storage mount used by [Remote rendering](Remote-rendering).

## Running The Docker Container Locally

Local rendering needs the PBRT Docker image pulled once:

```bash
docker pull digitalprodev/pbrt-v4-cpu
```

and the `ISETDocker` preferences pointed at your own machine's Docker
daemon (`renderContext` = `default`, `remoteHost` empty). See
[Getting Started](Getting-Started) for the exact `setpref` block, or the
`iset3d-docker-rendering` skill in the ISET3D repository for preference
details and diagnosing a render that fails before PBRT produces output
(`piDockerConfig`, `piDockerDiagnose`, stale `PBRTContainer`).

### CPU vs. GPU

- **macOS:** CPU rendering only, using `digitalprodev/pbrt-v4-cpu`. Docker
  Desktop on macOS cannot pass a GPU through to a container, and there are no
  Apple-Silicon builds of the image, so on an M-series Mac it runs under
  emulation — correct, just slower. Keep resolution and rays per pixel small.
- **Linux or Windows (WSL2) with an NVIDIA GPU:** you can render locally on
  the GPU if the NVIDIA drivers and NVIDIA Container Toolkit are installed, so
  Docker can pass the GPU through with `--gpus`. Use the `vistalab/pbrt-v4-gpu`
  image and the GPU device preferences instead of the CPU ones.
- **`sceneEye` (human-eye optics)** always renders on the CPU, regardless of
  device preferences — see [docs/sceneEye-gpu.md](https://github.com/ISET/iset3d/blob/master/docs/sceneEye-gpu.md)
  for why.

## Rendering On A Machine You Control, Remotely

If you have a separate GPU box that isn't a Stanford server, you have two
options: run MATLAB on that machine directly (then it's simply local
rendering on that box, as above), or keep MATLAB on your laptop and point the
remote rendering mechanism at your own host instead of Stanford's. The second
option uses the same code path documented on the
[Remote rendering](Remote-rendering) page — substitute your own host, user,
and work directory for the Stanford values.
