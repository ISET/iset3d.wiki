# iset3d.wiki update plan

Status: in progress. Steps 1-7 of the sequencing below are done
(uncommitted); see "Progress log" at the end for what changed and what's
next.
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
| `Home.md` | What ISET3d does, workflow summary, PBRT/ISETCam integration, naming convention, brief history | **Done.** Getting Started link added, `drivingScene.png` now served from `images/` in this repo, history section trimmed |
| `Getting-Started.md` | Renamed from `Installation.md` (git history preserved) and rewritten: what you need, five-minute local setup, first render (chessset), where to go next, when to move to remote, optional toolboxes | **Done.** Sourced from `docs/setting-up-iset3d.md` and `docs/iset3d-introduction.md`; no longer duplicates full Docker steps |
| `Recipe-Workflow.md` | Renamed from `Model.md` (git history preserved) and rewritten: the recipe object, the four-step create/edit/write/render loop, where files live, editing assets/materials, scene vs. `oi`, render types | **Done.** Merged in the still-valid concepts from the deprecated `ISET3d-Workflow`/`ISET3d-editing`/`ISET3d-rendering` pages, rewritten against current API (`piAssetSearch`, `piWRS`, `piRecipeCreate`) and the `iset3d-recipe-workflow` skill |
| `Local-rendering.md` | Was a 3-line stub | **Done.** Rewritten: how ISET3D decides local vs. remote (`ISETDocker.remoteHost`), getting scenes onto the machine, running the container locally, CPU vs. GPU platform notes |
| `Remote-rendering.md` | Short, high-level, Stanford-flavored (mux/orange/acorn) but thin | **Done.** Merged with `Remote-Rendering-(Stanford).md`: prerequisites, SSH key setup, `ISETDocker` remote preferences, shared resources/database overview, troubleshooting, closing note on other remote hosts |
| `Remote-Rendering-(Stanford).md` | Self-flagged `NEEDS A MASSIVE REWRITE`; uses retired `dockerWrapper`/`getpref('docker')` API | **Done.** Content merged into `Remote-rendering.md`; this page is now a one-line redirect stub |
| `SDR-Scenes.md` | Citations for Pharr/Bitterli scene sets | **Done.** Content merged into `Scenes-and-Assets.md`; this page is now a one-line redirect stub |
| `Tutorials.md` | Did not exist | **Done.** New landing page: the five-script opening path, links to the six topic pages |
| `Camera-and-Optics.md`, `Assets-and-Transforms.md`, `Materials-and-Textures.md`, `Lights-and-Skymaps.md`, `Human-Eye-sceneEye.md`, `Scenes-and-Assets.md` | Did not exist | **Done.** Curated tutorial indexes (not prose essays) — see step 7 below for the mapping |
| `_Sidebar.md` | 7-line nav | **Done for now.** `Installation` entry replaced with `Getting Started`; `Remote Stanford` sub-entry removed; new `Tutorials` entry added, nesting the six topic pages |

`Getting-Started.md` now exists (renamed from `Installation.md`) and is the
front door for new users, summarizing and linking to
`docs/setting-up-iset3d.md` and `docs/iset3d-introduction.md` rather than
duplicating them.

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
Tutorials                  <- new landing page, the five-script opening path
                               plus links to the six topic pages below
  Scenes and Assets        <- new (merge SDR-Scenes.md + scene-source deprecated pages)
  Camera and Optics        <- new (merge Camera*.md family)
  Assets and Transforms    <- new (merge Asset-trees/Asset-transforms/Asset-motion)
  Materials and Textures   <- new (merge Materials*.md family)
  Lights and Skymaps       <- new (rewrite Lights.md)
  Human Eye (sceneEye)     <- new (rewrite Human-eye.md)
Testing                    <- new (thin wrapper linking docs/testing.md)
Legacy Reference           <- new archival index page
```

**Revised (2026-08-22): the six topic pages are primarily curated tutorial
indexes, not prose essays.** Each is short: one or two sentences of
orientation, a link to the matching `.github/skills/<topic>/SKILL.md` for
the operational reference, then a **Tutorials** list — intro-level
tutorial(s) called out first, then deeper ones — each linked to its `.m`
source on GitHub. This replaced the original "conceptual overview + links"
framing after checking the actual tutorial inventory; see the per-topic
tutorial mapping worked out for step 7 below.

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

1. ~~**Home.md** — add Getting Started pointer, fix/verify the image link,
   trim history section.~~ Done.
2. ~~**Getting-Started.md** — new page per the outline above.~~ Done, as a
   rename of `Installation.md` rather than a separate new page (the target
   IA has no standalone `Installation` entry).
3. ~~**_Sidebar.md** — add the two new entries; nothing else changes yet.~~
   Done for `Getting Started`; the second new entry referred to in the
   original plan text doesn't apply since `Getting-Started` replaced
   `Installation` rather than adding alongside it. Remaining topic-page
   entries land with step 9.
4. ~~**Local-rendering.md** — replace stub with real content sourced from
   `docs/setting-up-iset3d.md`.~~ Done.
5. ~~**Remote-rendering.md** — merge with `Remote-Rendering-(Stanford).md`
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
   second full setup path.~~ Done; chose the redirect-stub option for
   `Remote-Rendering-(Stanford).md` so its edit history stays intact.
6. ~~**Recipe-Workflow.md** — new page consolidating `Model.md` plus the
   still-valid parts of `ISET3d-Workflow.md`/`ISET3d-editing.md`/
   `ISET3d-rendering.md`, aligned with the `iset3d-recipe-workflow`
   skill.~~ Done, as a rename of `Model.md` (same pattern as step 2),
   not a separate new page.
7. ~~`Tutorials.md` landing page, then the six topic pages one at a time:
   Camera and Optics → Assets and Transforms → Materials and Textures →
   Lights and Skymaps → Human Eye → Scenes and Assets.~~ Done. Each topic
   page links directly to `.m` tutorial source on GitHub (`blob/master`)
   rather than published HTML — see the "No published HTML tutorials"
   note under Decisions. All 41 linked files verified to exist with
   `find`/`test -f`, not just cited from memory. Final tutorial mapping,
   with `% SkipFile` tutorials (excluded from the automated smoke test,
   but still linked as "manual run") called out explicitly — an earlier
   pass of this table incorrectly implied everything below was routine:

   | Topic | Intro-level | Routine, deeper | Manual run (`% SkipFile`) |
   | --- | --- | --- | --- |
   | Camera and Optics | `t_piIntro_camera.m`, `t_piIntro_lens.m` | `camera/t_camera.m`, `t_cameraPosition.m`, `t_cameraParameters.m`; `lens/t_lensBasics.m`, `t_lensDiffractionBasics.m`, `t_lensAutofocus.m`, `t_lensRayTracePSF.m` | `t_cameraMotion.m`, `t_filmResize.m`, `t_lensMTF.m` |
   | Assets and Transforms | `assets/t_assets.m` | `t_assetsCopy.m`, `t_assetsMotion.m`, `t_assetsSubtree.m`, `t_assetsWorldTrans.m` | `t_assetsViewPoint.m`, `t_assetsWorldRot.m` |
   | Materials and Textures | `t_piIntro_material.m`, `t_piIntro_texture.m` | `materials/t_materials.m`, `t_material_white.m` | `t_material_presets.m` |
   | Lights and Skymaps | `t_piIntro_light.m`, `t_piIntro_illumination.m` | `lights/t_piLightSpectrum.m`, `t_arealight.m`, `t_arealightArray.m`, `t_arealightSize.m`, `t_arealightSpread.m`, `t_lightCube.m`, `skymap/t_skymapDaylight.m` | `t_lightGoniometric.m` |
   | Human Eye (sceneEye) | **none — real gap** | `sceneEye/analysis/t_retinaSamplingTest.m` (advanced, not intro-suitable) | — |
   | Scenes and Assets | `t_piIntro_chess.m` (scene download via `piRecipeDefault`) | `scene/t_piIntro_macbeth.m`, `t_piIntro_macbeth_zmap.m`, `t_piSceneInstances.m` | `t_piSceneRenderingParameters.m` |

   `SDR-Scenes.md` merged into `Scenes-and-Assets.md` (redirect stub, same
   pattern as `Remote-Rendering-(Stanford).md`).

   Opening path for `Tutorials.md` (already documented, verified runnable,
   in `docs/iset3d-introduction.md`): `t_piIntro_chess.m` →
   `t_piIntro_camera.m` → `t_piIntro_illumination.m` →
   `t_piIntro_material.m` → `t_piIntro_texture.m`.

   The Human Eye page names its tutorial gap honestly rather than
   force-fitting `t_retinaSamplingTest.m` or an `underDevelopment/` script
   as an intro; it leans on the `iset3d-sceneEye` skill and
   `docs/sceneEye-gpu.md` instead.
8. `Legacy-Reference.md` — archive index page, built last since it just
   needs the final list of what didn't get merged.
9. Final `_Sidebar.md` pass once the topic pages exist.

## Open Issues

Raised 2026-08-22, not yet scheduled into the sequencing above. Revisit
after student feedback on the Tutorials section.

- **(a) Examples.** ISET3D's `examples/` directory is distinct from
  `tutorials/` — applied/workflow scripts vs. short teaching scripts, per
  the `authoring-tutorials-examples` skill. No wiki page currently
  mentions `examples/` at all; `docs/iset3d-introduction.md` links a
  handful of them inline (e.g. `s_piMaterials.m`, `s_arealight.m`) but
  there's no wiki-level index. Open question: does this want its own
  "Examples" section parallel to "Tutorials" (same curated-index +
  HTML-preview treatment), or should relevant examples just be folded
  into the existing six topic pages as a secondary list under each
  "Tutorials" section? Decide after seeing how the Tutorials section
  lands with student reviewers.
- **(b) Testing documentation.** The target information architecture
  above lists a `Testing` page (thin wrapper linking `docs/testing.md`)
  but it never got a sequencing step and doesn't exist yet. Should cover
  `iset3dUnitTest` core vs. full, the area runners, the `_remote`/
  `FullOnly` filename conventions, and `ieTestReport`, aligned with the
  `iset3d-testing-workflow` skill — likely a short page, same shape as
  `Local-rendering.md`/`Remote-rendering.md`. Needs a slot in the
  sequencing list (after step 9, or folded in earlier — undecided).
- **(c) `iePublish` documentation.** We now have a working, tested
  pattern for publishing tutorials to self-contained HTML (see the
  "First HTML tutorials published" progress-log entry below), including
  a real gotcha not currently written down anywhere durable: publishing
  more than one file in the same MATLAB script or loop breaks, because
  `ieInit`/`iePublish` clear the calling workspace (including a
  function's own parameters) as part of their internal reset — each
  publish needs its own top-level script or `-batch` invocation. Two
  things worth doing:
  - Add that gotcha to ISET3D's `publishing-tutorials-examples` skill (it
    documents `iePublish`/`s_publishTutorials` but not this failure mode).
  - Track, somewhere durable, which tutorials have been published to HTML
    vs. which are still `.m`-only, so the wiki doesn't silently drift out
    of sync as more get published piecemeal. Currently: the five
    `t_piIntro_*` opening-path scripts are published; every other
    tutorial linked from the six topic pages is `.m`-only.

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
- **Superseded 2026-08-22.** No published HTML tutorials existed at the
  time step 7 was written (checked all 22 local branches and the GitHub
  Pages API — none). That's no longer true: the user tried `iePublish` on
  `t_piIntro_chess.m`, liked the result more than a plain `.m` link, and
  asked for the rest of the opening path published too. See the dated
  progress-log entry below — publishing is no longer fully deferred, just
  not yet done for every tutorial cited in the wiki.
- **`.mlx` tutorials are unwanted (per the user, 2026-08-22).**
  `tutorials/introduction/t_piIntro.mlx`, `tutorials/lens/t_lensFisheye.mlx`,
  and `tutorials/lens/t_lensesView.mlx` should be converted to `.m` or
  removed in the `iset3d` repo — GitHub doesn't render `.mlx` usefully as
  source or via htmlpreview either, so they're also excluded as Tutorials
  section link targets in the meantime. This is a `iset3d`-repo cleanup
  task, not something this wiki plan executes.

## Progress log

Nothing below is committed yet; all changes are in the working tree.

- **Home.md** (sequencing step 1): "Getting Started" pointer added,
  `drivingScene.png` confirmed to resolve locally (`images/` folder
  already present in this repo), history section trimmed to one short
  paragraph.
- **Getting-Started.md** (step 2): `git mv Installation.md
  Getting-Started.md`, then rewritten per the outline in this plan —
  what you need, five-minute local setup, first render (`chessset`),
  where to go next, when to move to remote rendering, optional
  toolboxes. Content checked against `docs/setting-up-iset3d.md` and
  `docs/iset3d-introduction.md`; cited tutorial filenames verified to
  exist under `tutorials/introduction/`.
- **_Sidebar.md** (step 3): `Installation` entry replaced with
  `Getting Started`.
- **Local-rendering.md** (step 4): stub replaced with a conceptual page
  (local vs. remote via `ISETDocker.remoteHost`, getting scenes via
  `ieWebGet`/SDR, running the container, CPU vs. GPU platform notes),
  linking out to `Getting-Started.md` for the walkthrough and to
  `docs/setting-up-iset3d.md` for full detail, per the "wiki page = map,
  doc = territory" rule in this plan.
- **Incidental fix**: `Model.md` linked to `Local_rendering` and
  `Remote_rendering` (underscores); the actual pages are
  `Local-rendering` and `Remote-rendering` (hyphens). GitHub does not
  treat underscores and hyphens as equivalent in wiki page names, so
  these were real dead links — fixed both to hyphens.
- **Tooling fix (not wiki content)**: `_Sidebar.md` was rendering on the
  left in the local preview; real GitHub wiki renders it on the right.
  Fixed in `.github/skills/iset3d-wiki-local-preview/build_preview.py`
  (`flex-direction: row-reverse`).
- **Remote-rendering.md** (step 5): rewritten and merged with
  `Remote-Rendering-(Stanford).md` — prerequisites, the still-good
  `ssh-keygen`/`ssh-copy-id` steps carried over from the old Stanford
  page, `ISETDocker` remote preferences (`remoteHost`, `renderContext`,
  `workDir`, `PBRTResources`), a short overview of the separate
  database/shared-resource mechanism linking to
  `iset3d-remote-resources-database` and `docs/rendering-database.md`
  for depth, a troubleshooting section, and a closing "Using Your Own
  Remote Host" section per the Decisions above. Dropped the retired
  `dockerWrapper`/`getpref('docker')` API entirely.
- **Remote-Rendering-(Stanford).md**: replaced with a one-line redirect
  stub pointing at `Remote-rendering.md`, rather than deleted, so its
  page history is preserved.
- **_Sidebar.md**: removed the now-redundant `Remote Stanford` sub-entry.
- Verified with the local preview build
  (`.github/skills/iset3d-wiki-local-preview/build_preview.py`): no
  unresolved links across any page after the above changes, including
  the in-page `#using-your-own-remote-host` anchor link.

- **Recipe-Workflow.md** (step 6): `git mv Model.md Recipe-Workflow.md`,
  then rewritten — the recipe object, the create/edit/write/render loop,
  where `piWrite` puts files, editing assets and materials (via
  `piAssetSearch`, not literal names), scene-vs-`oi`, and render types.
  Pulled the still-valid conceptual framing from the deprecated
  `ISET3d-Workflow`/`ISET3d-editing`/`ISET3d-rendering` pages but rewrote
  every code example against the current API and the
  `iset3d-recipe-workflow` skill — none of the old `piRender`-without-
  `piWRS`, `thisR.assets.print`, or literal `_O`-suffixed asset name
  examples survived. Updated the two pages that linked to `Model`
  (`Getting-Started.md`, `_Sidebar.md`).
- Verified with the local preview build: no unresolved links.
- **Bug fix (found by user review): broken GitHub source links.**
  `Getting-Started.md`, `Recipe-Workflow.md`, `Local-rendering.md`, and
  `Remote-rendering.md` linked to files in `ISET/iset3d` using
  `blob/main`/`tree/main`. `ISET/iset3d`'s actual default branch is
  `master` (confirmed with `git remote show origin` in the `../ISET3d`
  checkout), so every one of those 12 links 404'd on real GitHub — the
  local preview tool doesn't check external URLs, so this wasn't caught
  by the build script. Fixed all 12 to `blob/master`/`tree/master`.
  Root cause: the `github-wiki` skill itself said to use `blob/main`;
  fixed the skill (see below) so this doesn't recur.
- **github-wiki skill updated**
  (`.github/skills/github-wiki/SKILL.md`): the "reference source and
  assets correctly" guidance now says to confirm the actual default
  branch rather than assume `main`, and adds the `.m`-vs-`.html` linking
  rule below. Also fixed one other `main`-branch reference in the same
  file's "Start with the authorities" section.
- **htmlpreview guidance added** to the `github-wiki` skill: `.m` files
  render fine as plain `blob/<default-branch>` links (GitHub
  syntax-highlights them), but a published tutorial `.html` file does
  not — GitHub's `blob` view shows HTML source as text. Use
  `https://htmlpreview.github.io/?<blob-url>` for those, and only when
  the `.html` file actually exists (none are currently committed in
  `ISET/iset3d`; publishing is on-demand per the
  `publishing-tutorials-examples` skill). Kept this guidance in the wiki
  repo's skill folder, not ISET3D's, per the "wiki work belongs in
  `iset3d.wiki`" instruction — the ISET3D `publishing-tutorials-examples`
  skill already had its own compatible note and was left untouched.

- **Step 7 (Tutorials section), planned via `/plan` and approved
  2026-08-22.** User redirected the original "topic pages = conceptual
  overview + links" approach to "topic pages = curated tutorial index,
  grouped under a Tutorials section," after noting the tutorials are
  "already saved as HTML files" — checked and found that's not currently
  true (see below), which shaped the final approach. Full research and
  decisions are also preserved in the plan file
  `~/.claude/plans/stateless-forging-hammock.md`.
  - Checked all 22 local branches of `iset3d` plus the GitHub Pages API:
    **no tutorial has ever been published to HTML** in that repository.
    `iePublish` writes HTML on demand next to the source `.m`; nothing has
    been run and committed. Confirmed with the user: link to `.m` source
    now (renders fine as syntax-highlighted code via the already-fixed
    `blob/master` links), defer actual publishing to a separate follow-up.
  - Built and verified (existence + `% SkipFile` status via `grep`, not
    guessed) a full topic → tutorial mapping across `tutorials/camera`,
    `tutorials/lens`, `tutorials/assets`, `tutorials/materials`,
    `tutorials/lights`, `tutorials/skymap`, `tutorials/scene`, and
    `tutorials/sceneEye` — see the step 7 table above for the final,
    corrected version.
  - Found a real content gap: **no introductory `sceneEye` tutorial
    exists.** `Human-Eye-sceneEye.md` says so directly rather than
    force-fitting the one advanced analysis script or an
    `underDevelopment/` example into an "intro" slot.
  - Found and excluded three `.mlx` tutorials (`t_piIntro.mlx`,
    `t_lensFisheye.mlx`, `t_lensesView.mlx`) as link targets — binary
    format, GitHub doesn't render them usefully as source or via
    htmlpreview. Per the user, these are unwanted and should be converted
    to `.m` or removed in `iset3d` — logged under Decisions as an
    `iset3d`-repo cleanup task, out of scope here.
- **Created:** `Tutorials.md` (new landing page: five-script opening path,
  links to all six topic pages), `Camera-and-Optics.md`,
  `Assets-and-Transforms.md`, `Materials-and-Textures.md`,
  `Lights-and-Skymaps.md`, `Human-Eye-sceneEye.md`, `Scenes-and-Assets.md`
  (also absorbs `SDR-Scenes.md`'s Pharr/Bitterli citations).
- **Retired:** `SDR-Scenes.md` replaced with a one-line redirect stub
  pointing at `Scenes-and-Assets.md`, same pattern as
  `Remote-Rendering-(Stanford).md`.
- **_Sidebar.md**: added a `Tutorials` entry nesting the six new topic
  pages, matching the revised target IA.
- Verified all 41 `https://github.com/ISET/iset3d/blob/master/...` links
  across the seven new/changed pages resolve to real files on disk (batch
  `test -f` check, not spot-checked). Rebuilt the local preview: 14 pages,
  no unresolved internal links.

- **First HTML tutorials published (2026-08-22).** User asked to try
  `iePublish` on `t_piIntro_chess.m` to see how the output compares to a
  plain `.m` link. Published via `iePublish(fullfile(piRootPath,'tutorials',
  'introduction','t_piIntro_chess.m'))` — required setting up a MATLAB
  `-batch` session (ISETCam + ISET3D on path, `ieInit`), rendered remotely
  since this machine's `ISETDocker` prefs point at `orange.stanford.edu`
  (`remote-orange` context, GPU device). User approved the result as "more
  helpful than just the m-file" and committed the generated
  `tutorials/introduction/t_piIntro_chess.html` to `iset3d` themselves, then
  asked for the rest of the opening path. Published the remaining four the
  same way: `t_piIntro_camera.html`, `t_piIntro_illumination.html`,
  `t_piIntro_material.html`, `t_piIntro_texture.html` (all in
  `tutorials/introduction/`, committed to `iset3d` by the user — not by this
  session). One operational note for next time: publishing several files in
  one MATLAB script/loop breaks, because `ieInit`/`iePublish` clear the
  calling workspace (including a function's own parameters) as part of
  their reset — each publish needs its own top-level script or `-batch`
  invocation, not a loop.
- **Wiki pages updated to link the five published previews**, format
  `[name.m](htmlpreview-url) ([.m](blob-url))` per the user's requested
  `<HTML FILE LINK> (m-file link)` shape: `Tutorials.md` (all five, in the
  opening path), plus the one matching entry in each of
  `Camera-and-Optics.md` (`t_piIntro_camera.m`),
  `Materials-and-Textures.md` (`t_piIntro_material.m`,
  `t_piIntro_texture.m`), `Lights-and-Skymaps.md`
  (`t_piIntro_illumination.m`), and `Scenes-and-Assets.md`
  (`t_piIntro_chess.m`). Every other tutorial link on these pages is still
  `.m`-only — publishing the rest remains a follow-up, not blanket-applied.
- Rebuilt the local preview: still 14 pages, no unresolved internal links.

Next: step 8, `Legacy-Reference.md` archive index page. Separately, whether
to publish more tutorials to HTML (beyond the five-script opening path) is
now an open, ongoing choice rather than a deferred one — ask before doing
a batch of it, since each one costs a real remote GPU render.
