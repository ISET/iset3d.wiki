# iset3d.wiki update plan

Status: draft for review. Nothing has been changed in `iset3d.wiki` yet.
Scope: reorganize `Home` and add a `Getting-Started` page, then work
through the rest of the wiki, merging in still-useful material from
`iset3d-v4-deprecated.wiki`.

Working assumption, per `iset3d.wiki/.github/copilot-instructions.md`:
the wiki carries durable, task-oriented **user** guidance, and links out
to `iset3d/docs/` and `iset3d/.github/skills/*/SKILL.md` for
implementation detail rather than duplicating it. Anything that would
just restate a skill or doc belongs as a link, not as prose.

## Current state

`iset3d.wiki` (7 real pages, current):

| Page | Content | Assessment |
| --- | --- | --- |
| `Home.md` | What ISET3d does, workflow summary, PBRT/ISETCam integration, naming convention, brief history | Reasonable but a little history-heavy; needs a "Getting Started" link and an image-link check (see Issues below) |
| `Installation.md` | OS notes, MATLAB/Docker/ISETCam prereqs, remote GPU note, ISETLens/Lightfield toolbox | Solid, but overlaps `docs/setting-up-iset3d.md` (which is more current and detailed). Should point to it rather than duplicate Docker steps |
| `Model.md` | Recipe/scene-directory concepts, remote vs. local rendering model | Good conceptual page, reusable |
| `Local-rendering.md` | 3-line stub | Needs real content — this is exactly what `docs/setting-up-iset3d.md` already covers well |
| `Remote-rendering.md` | Short, high-level, Stanford-flavored (mux/orange/acorn) but thin | Needs a rewrite distinguishing "your own remote box" vs. "Stanford" (see `Remote-Rendering-(Stanford).md`) |
| `Remote-Rendering-(Stanford).md` | Self-flagged `NEEDS A MASSIVE REWRITE`; uses retired `dockerWrapper`/`getpref('docker')` API | Rewrite from `docs/remote-rendering.md`, which already documents the current `ISETDocker` preference model |
| `SDR-Scenes.md` | Citations for Pharr/Bitterli scene sets | Fine as-is, small |
| `_Sidebar.md` | 7-line nav | Needs a `Getting Started` entry and eventually the new topic pages |

There is no `Getting-Started` page. New users currently land on `Home`,
then have to find `Installation`, then discover `docs/setting-up-iset3d.md`
and `docs/iset3d-introduction.md` in the code repo on their own — those two
docs are actually the best current onboarding material, but they live
outside the wiki.

## Target information architecture

Keep the wiki flat (per GitHub Wiki convention, per the skill), but give
it a clear learning path via `_Sidebar.md`:

```
Home
Getting Started            <- new
Recipe Workflow            <- new (merge Model.md + old workflow pages)
Local Rendering            <- rewrite of the current stub
Remote Rendering           <- rewrite from docs/remote-rendering.md; Stanford-focused,
                               with a short "another remote host" note
Scenes and Assets          <- new (merge SDR-Scenes.md + scene-source deprecated pages)
Camera and Optics          <- new (merge Camera*.md family)
Assets and Transforms      <- new (merge Asset-trees/Asset-transforms/Asset-motion)
Materials and Textures     <- new (merge Materials*.md family)
Lights and Skymaps         <- new (rewrite Lights.md)
Human Eye (sceneEye)       <- new (rewrite Human-eye.md)
Testing                    <- new (thin wrapper linking docs/testing.md)
Legacy Reference           <- new archival index page
```

Each new topic page should be short: a conceptual overview plus links to
the matching `.github/skills/<topic>/SKILL.md` and to specific tutorials
under `tutorials/`. The skill files already contain the accurate,
current operational detail — the wiki page's job is orientation, not a
second copy of the API reference.

## Home page plan

Keep most of the current `Home.md` — it is accurate and reasonably
current (matches the `Recipe Workflow` skill's description of
`piRead`/`piWRS`). Proposed changes:

1. Add a prominent "**New to ISET3D? Start with [Getting Started].**"
   line near the top, above the Workflow section.
2. Verify the `drivingScene.png` image link. It currently points to
   `https://github.com/isetcam/iset3d/wiki/images/drivingScene.png` —
   note the org is `isetcam`, not `ISET`/`iset3d`. The deprecated wiki
   has an `images/` folder with this file (and many others); the
   current `iset3d.wiki` has no `images/` folder at all. Confirm whether
   that URL actually resolves; if not, copy the needed images into
   `iset3d.wiki/images/` and fix the link.
3. Trim the "Ongoing activities" / dated-history section at the bottom
   (currently short bullet points about ISET3d-tiny, replacing the old
   ISET3d-v4, etc.) into a single short "History" paragraph, or move it
   to the new Legacy Reference page. Keep only what helps a newcomer
   understand why the repo is named/organized as it is.
4. Confirm the PBRT fork link (`https://github.com/ISET/pbrt-v4`) is
   still the correct upstream reference.

## Getting Started page plan

New page, `Getting-Started.md`. This should be the single front door for
a new user, built mostly by summarizing and linking (not duplicating)
`iset3d/docs/setting-up-iset3d.md` and `iset3d/docs/iset3d-introduction.md`,
which are already well-written and current. Proposed outline:

1. **What you need** — MATLAB + toolboxes, ISETCam on the path, Docker.
   Link to `Installation.md` for the toolbox list and to
   `docs/setting-up-iset3d.md` for the full local-rendering setup.
2. **Five-minute local setup** — the short `setpref('ISETDocker', ...)`
   CPU block and `piDockerDiagnose('render',false)` check, lifted
   directly from `docs/setting-up-iset3d.md` Steps 2–4, condensed.
3. **Your first render** — the `chessset` example from
   `docs/setting-up-iset3d.md` / `t_piIntro_chess.m`.
4. **Where to go next** — link to the first-tutorial path in
   `docs/iset3d-introduction.md` (the five `t_piIntro_*` scripts), and
   to the topic pages (Camera, Assets, Materials, Lights) once they
   exist.
5. **When you outgrow local rendering** — one paragraph pointing to
   Remote Rendering / Remote Rendering (Stanford), framed as "later,
   not first."

This page should stay thin on Docker mechanics — that content changes
with the code and already has one canonical source
(`docs/setting-up-iset3d.md`). Wiki page = map, doc = territory.

## Deprecated wiki triage

`iset3d-v4-deprecated.wiki` has ~75 pages. Almost all code samples in it
use the retired API surface — `piRead` without `piRecipeCreate`/
`piRecipeDefault`, asset access by literal `_O`/`_B` name instead of
`piAssetSearch`, `thisR.assets.print`, `getpref('docker')` /
`dockerWrapper.preset(...)` instead of `ISETDocker` prefs, PBRT v2/v3
assumptions, and a Cinema4D/Blender/Flywheel/Archiva production pipeline
that is no longer part of the primary workflow. So very little can be
copied verbatim — the concepts are frequently still correct, but the
code needs to be rewritten against the current skills before merging.

Sampled representative pages to gauge quality (word counts and content
checked): `Home`, `ISET3d-Quick-Start`, `ISET3d-Workflow`,
`ISET3d-editing`, `ISET3d-rendering`, `ISET3d-V4`, `Camera`,
`Materials-Overview`, `Lights`, `Asset-trees`, `Human-eye`,
`Rendering-pixel-labels`, `San-Miguel-example`, `Database-ISET3d`,
`Scene-Data-overview`, `Performance-Considerations`,
`Lens-Chromatic-Aberration`, `Database-Stanford`, `Textures`,
`Running-ISET3d-on-Windows`.

### A. Concepts worth merging (rewrite against current API/skills)

| Deprecated page(s) | Target new/updated wiki page | Notes |
| --- | --- | --- |
| `Camera.md`, `Camera-position.md`, `Camera-lens.md`, `Camera-lightfield.md` | `Camera-and-Optics.md` | Camera subtype list (pinhole/omni/realistic/human-eye) and workflow concept are still valid; code needs rewriting against `iset3d-camera-and-optics` skill |
| `Asset-trees.md`, `Asset-transforms.md`, `Asset-motion.md`, `Assets.md` | `Assets-and-Transforms.md` | Node-type concepts (object/branch/instance/light/marker) and naming convention are still accurate and well explained; examples must switch from literal `_O` names to `piAssetSearch` |
| `Materials-Overview.md`, `Materials.md`, `Materials-wavelength.md` | `Materials-and-Textures.md` | Overview framing is fine; needs rewrite against `iset3d-materials-and-textures` skill and `piMaterialPresets` |
| `Lights.md` | `Lights-and-Skymaps.md` | Short but correctly scoped; expand using `iset3d-lights-and-skymaps` skill |
| `Rendering-pixel-labels.md` | Fold into `Recipe-Workflow.md` or a `Rendering.md` page | Render-type/label concept (`piRender`, material/depth/mesh labels) likely still valid — verify current `render type` options against `piRender`/`piWRS` before merging |
| `Human-eye.md` | `Human-Eye-sceneEye.md` | Short; rewrite against `iset3d-sceneEye` skill (Navarro/Arizona/LeGrand, CPU-only rendering, `docs/sceneEye-gpu.md`) |
| `Scene-Data-overview.md`, `Database-ISET3d.md` | Merge into `SDR-Scenes.md` → rename `Scenes-and-Assets.md` | PBRT coordinate-frame note (Z-up, left-handed) is a useful standalone fact; `ieWebGet` description should defer to `docs/setting-up-iset3d.md` and `iset3d-scene-sources` skill, which already document current downloads |
| `Lens-Chromatic-Aberration.md` | Fold into `Camera-and-Optics.md` or `iset3d-lens-toolbox`-linked section | Explains *why* 8–16 wavelength bands approximate CA well — good scientific rationale, worth keeping; verify `thisR.set('chromatic aberration', val)` syntax still matches current recipe API before merging |
| `Remote-Rendering-with-PBRT-v4.md`, `Building-a-pbrt-v4-Docker-Image-for-your-GPU-Architecture.md`, `Dockerized-PBRT-as-a-Service.md`, `Using-Remote-Resources.md` | Fold into rewritten `Remote-Rendering.md` (single merged page, see below) | Source content for the rewrite should be `docs/remote-rendering.md` and `docs/rendering-database.md`, not these pages directly — but skim them for any Stanford-specific operational detail (GPU image names, `mux`/`orange` account setup) not already captured in the docs |
| `Running-ISET3d-on-Windows.md` | Short subsection in `Getting-Started.md` | Thin page; confirm current Windows/WSL guidance against `matlab-environment-setup` skill before adding even a short note |

### B. Archive only — do not migrate into the main learning path

These describe retired infrastructure (Cinema4D/Blender export pipeline,
Flywheel, Archiva, GCP replication) or PBRT v2/v3-era examples. They have
real historical/scientific value (e.g., explaining how assets used to be
authored) but would mislead a current user if presented as supported
workflow. Proposed handling: one new `Legacy-Reference.md` page in
`iset3d.wiki` that briefly explains what each retired system was and
links to the specific page in `iset3d-v4-deprecated.wiki` (which stays
put, unedited, as the archive) rather than copying content over.

Candidates for the archive index: `Blender.md` and the `Blender-*.md`
family (6 pages), `Cinema4d.md` and the `Cinema4d-*.md` family (6 pages,
including the two-part `MaterialPropertiesTutorial.mp4`/poster),
`Database-Flywheel.md`, `Flywheel-*.md` (3 pages), `Database-Archiva.md`,
`Database-driving-scenes.md`, `Cloud-overview.md`,
`Cloud-replication-(Advanced).md`, `Docker-functions.md` (old
`dockerWrapper` API), `Read-Write-functions.md`, `PLY-Reformating.md`
(empty), `San-Miguel-example.md` (PBRT v2 example), `Database-Stanford.md`
(superseded by `ieWebGet` docs), `Materials-livescript-test.md`,
`Materials-fluorescence.md` (1-line stub).

Do not port `MaterialPropertiesTutorial.mp4` (99 MB) into the new wiki
repo as a binary asset — video assets bloat a git-backed wiki. Decision:
move it off the wiki entirely, to YouTube or the Stanford Digital
Repository (undecided which, see Decisions below); once it has a stable
URL, link to it from `Materials-and-Textures.md` instead of hosting it.

### C. Drop — no migration value

Empty or near-empty stub pages with no content to preserve:
`Camera-lens-omni.md`, `Cinema4d-cornell-box.md`, `PLY-Reformating.md`,
`_Footer.md`, `pbrt-v4-Resources.md`, `Asset_tree_examples.md`,
`Rendering-advanced.md`, `Validation-Script.md`, `Wavelength.md`,
`Textures.md` (9-line stub, superseded by
`iset3d-materials-and-textures` skill), `Notes.md`, `TODO.md` (the
deprecated repo's own todo list, not applicable here).

These simply won't have a corresponding page in `iset3d.wiki`; no
archive entry needed since they carry no content.

## Suggested sequencing

Small, reviewable steps, since you want to work through this over the
next few days:

1. **Home.md** — add Getting Started pointer, fix/verify the image link,
   trim history section.
2. **Getting-Started.md** — new page per the outline above.
3. **_Sidebar.md** — add the two new entries; nothing else changes yet.
4. **Local-rendering.md** — replace stub with real content sourced from
   `docs/setting-up-iset3d.md`.
5. **Remote-rendering.md** — merge with `Remote-Rendering-(Stanford).md`
   into one page (delete the `(Stanford)` page, or turn it into a
   redirect stub pointing at `Remote-rendering.md` — GitHub Wiki has no
   native redirect, so a one-line "moved to [Remote rendering]" page is
   the usual pattern). Full rewrite from `docs/remote-rendering.md` +
   `docs/rendering-database.md`, dropping the retired
   `dockerWrapper`/`getpref('docker')` examples. Content is Stanford-
   focused (mux/orange/acorn, VPN, ssh keys) since that's the only remote
   setup in active use; close with a short paragraph noting the same
   mechanism works against any other remote Docker host by substituting
   your own host/user/work-directory values, without spelling out a
   second full setup path.
6. **Recipe-Workflow.md** — new page consolidating `Model.md` plus the
   still-valid parts of `ISET3d-Workflow.md`/`ISET3d-editing.md`/
   `ISET3d-rendering.md`, aligned with the `iset3d-recipe-workflow`
   skill.
7. Topic pages, one at a time: Camera and Optics → Assets and Transforms
   → Materials and Textures → Lights and Skymaps → Human Eye → Scenes
   and Assets.
8. `Legacy-Reference.md` — archive index page, built last since it just
   needs the final list of what didn't get merged.
9. Final `_Sidebar.md` pass once the topic pages exist.

## Decisions

- **Remote rendering pages**: merge `Remote-rendering.md` and
  `Remote-Rendering-(Stanford).md` into a single `Remote-rendering.md`.
  No non-Stanford remote users to support today, so the page is written
  Stanford-first with one short closing note on pointing the same
  mechanism at another host. Do not build out a parallel generic-remote
  workflow.
- **Deprecated wiki**: `iset3d-v4-deprecated.wiki` stays exactly as-is,
  indefinitely, as a frozen archive. Nothing there gets edited, moved, or
  deleted; the new `Legacy-Reference.md` page only links into it.
- **`MaterialPropertiesTutorial.mp4`**: move off the wiki, to either
  YouTube or the Stanford Digital Repository (not yet decided which).
  This connects to a broader idea, raised by users, of building a proper
  YouTube tutorial series for ISET3D — worth keeping in mind as a
  separate, larger initiative beyond this wiki cleanup, and a natural
  home for this video once that series exists.
