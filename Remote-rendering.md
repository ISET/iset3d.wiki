# Remote Rendering

Remote rendering means MATLAB stays on your own computer, but the Docker
daemon and PBRT run on another machine — usually one with a shared Nvidia
GPU. ISET3D writes the scene locally, uploads it over SSH/rsync, renders it
remotely, and downloads the result. See [Getting Started](Getting-Started)
and [Local rendering](Local-rendering) first; move here once local CPU
rendering works and you need a GPU, a much larger scene, or shared remote
resources.

Stanford's shared servers (`orange.stanford.edu`) are the only remote setup
in active use today, so this page is written Stanford-first. The same
mechanism works against any other host you control — see
[Using Your Own Remote Host](#using-your-own-remote-host) at the end.

## Prerequisites

- An account on `orange.stanford.edu`. Ask a maintainer (Brian, Dave, or
  Doug) for access.
- The Stanford VPN active, if you are off-campus.
- Membership in the `docker` group on the remote host.
- Key-validated SSH access from your computer to the remote host — you must
  be able to `ssh <user>@orange.stanford.edu` without being prompted for a
  password. If Docker or rsync end up prompting for a password, the key
  setup isn't working yet.

## Setting Up SSH Keys

If you can already `ssh` into the remote host without a password prompt,
skip this section.

Generate a key pair if you don't already have one. Do not overwrite an
existing key:

```bash
ssh-keygen
# Enter file in which to save the key (~/.ssh/id_rsa): <press Enter>
# If asked to overwrite an existing key, answer "n"
# When asked for a passphrase, press Enter for none
```

Copy the public key to the remote host:

```bash
ssh-copy-id <username>@orange.stanford.edu
```

If you regenerate your key, you'll need to run `ssh-copy-id` again.

**Windows** has no built-in `ssh-copy-id`. Use:

```bash
cat ~/.ssh/id_rsa.pub | ssh <username>@orange.stanford.edu "mkdir -p ~/.ssh; cat >> ~/.ssh/authorized_keys"
```

## Configuring ISETDocker Preferences

Remote rendering, like local rendering, is controlled entirely by the
`ISETDocker` MATLAB preference group. The key difference is `remoteHost`:
empty means local, set means remote. A typical GPU configuration for
`orange`:

```matlab
setpref('ISETDocker','device','gpu');
setpref('ISETDocker','deviceID','0');
setpref('ISETDocker','dockerImage','vistalab/pbrt-v4-gpu');
setpref('ISETDocker','remoteHost','orange.stanford.edu');
setpref('ISETDocker','remoteUser','<your_username>');
setpref('ISETDocker','renderContext','remote-orange');
setpref('ISETDocker','workDir','/home/<your_username>/ISETRemoteRender');
setpref('ISETDocker','PBRTResources','/acorn/data/iset/PBRTResources');
```

`workDir` is your per-user render directory on the remote host — if it
doesn't already exist, `ssh` in and create it. `PBRTResources` is the shared,
network-attached asset tree (`acorn`), mounted at the same absolute path
inside the remote PBRT container; leave it unset for local rendering.

Confirm and render:

```matlab
piDockerDiagnose('render',false);   % checks Docker, rsync, SSH, and the context

thisR = piRecipeCreate('chess set');
scene = piWRS(thisR);
```

`piWRS` writes the scene locally, uploads it with rsync, runs PBRT remotely,
and downloads the rendered result — the same call you'd use for local
rendering; only the preferences differ.

## Shared Resources And The Database

Beyond ordinary remote rendering, ISET3D can also read large, reusable assets
(meshes, skymaps, textures, lenses) directly from the shared `acorn` resource
tree instead of copying them into every scene folder — controlled by
`thisR.useDB`. This is a separate mechanism from ordinary upload-and-render,
with its own Mongo-backed metadata (`isetdb`) and its own failure modes (a
resource existing in the database but not on disk, or vice versa). It's
usually only relevant once your scenes are large enough that per-scene
copying is slow.

Full detail — the database record format, `piTextureResourcesUpload`, and SSH
tunnels to the Mongo service — is in the `iset3d-remote-resources-database`
skill and [docs/rendering-database.md](https://github.com/ISET/iset3d/blob/master/docs/rendering-database.md)
in the ISET3D repository.

## Troubleshooting

- **Render fails before PBRT starts:** run
  `piDockerDiagnose('render',false)` and read `report.repairHints` — it
  names the specific command to run next.
- **`no CUDA-capable device is detected`:** usually a stale `PBRTContainer`
  preference. Run `piDockerDiagnose('resetStaleContainer',true)` rather than
  removing containers by hand.
- **`textures/<file>: file not found` on the remote side:** PBRT reached the
  scene, but a referenced file wasn't staged into the local output folder
  before upload (or wasn't found via a shared resource path). This is a
  resource-staging problem, not a Docker problem — see the
  `iset3d-materials-and-textures` and `iset3d-remote-resources-database`
  skills.
- **GPU status:** check what's currently loaded on the remote GPU with
  `nvidia-smi`. More than one render can share a GPU, but Nvidia doesn't page
  out idle containers, so the combined memory of simultaneous renders can't
  exceed the GPU's RAM.

For the full mechanics of what gets uploaded, when, and why a texture might
go missing, see [docs/remote-rendering.md](https://github.com/ISET/iset3d/blob/master/docs/remote-rendering.md)
and the `iset3d-remote-resources-database` skill in the ISET3D repository.

## Using Your Own Remote Host

None of this is Stanford-specific in principle — it's just an SSH-reachable
Docker host. If you have a GPU box in your own environment, you have two
options: run MATLAB on that machine directly (then it's simply local
rendering there — see [Local rendering](Local-rendering)), or keep MATLAB on
your laptop and point the preferences above at your own host, user, and work
directory instead of Stanford's values. It needs SSH key access, Docker (and,
for GPU rendering, the NVIDIA Container Toolkit) on the remote machine — no
Stanford VPN or `orange` account involved.
