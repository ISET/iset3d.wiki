# Materials and Textures

Materials are stored in the recipe and assigned to assets; textures can be
procedural (e.g. checkerboard) or image-map based. For the full API —
`piMaterialCreate`/`piMaterialSet`, `piMaterialPresets`, and texture staging
— see the `iset3d-materials-and-textures` skill in the ISET3D repository.

## Tutorials

**Start here:**
- [t_piIntro_material.m](https://htmlpreview.github.io/?https://github.com/ISET/iset3d/blob/master/tutorials/introduction/t_piIntro_material.html) ([.m](https://github.com/ISET/iset3d/blob/master/tutorials/introduction/t_piIntro_material.m))
  — create a diffuse material from a spectral reflectance and assign it.
- [t_piIntro_texture.m](https://htmlpreview.github.io/?https://github.com/ISET/iset3d/blob/master/tutorials/introduction/t_piIntro_texture.html) ([.m](https://github.com/ISET/iset3d/blob/master/tutorials/introduction/t_piIntro_texture.m))
  — add a material preset with a texture and render.

**Going deeper:**
- [t_materials.m](https://github.com/ISET/iset3d/blob/master/tutorials/materials/t_materials.m)
  — inspect a material, edit a property, assign a new material, and render.
- [t_material_white.m](https://github.com/ISET/iset3d/blob/master/tutorials/materials/t_material_white.m)
  — set every material in a scene to diffuse white, useful for inspecting
  lighting in isolation.

**Manual run** (marked `% SkipFile` — excluded from the automated tutorial
smoke test, but still useful):
- [t_material_presets.m](https://github.com/ISET/iset3d/blob/master/tutorials/materials/t_material_presets.m)
  — the named material presets, including some that depend on optional
  external texture assets.
