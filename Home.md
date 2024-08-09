# ISET3d-tiny

This repository is the next generation of [ISET3d](https://github.com/ISET/iset3d/wiki).  This version is smaller, simpler, and uses a different model for storing and managing assets.  

At the moment, the repository has many incomplete features.When it is more functional, we plan to rename this repository ISET3d-V2 and use it in place of ISET3d. 

There are several reasons for the new version.  When we originally designed ISET3 most work was done on local machines. With PBRT's GPU implementation, we have been increasingly using remote rendering and data management, largely because we do not have Nvidia GPUs on all of our local machines.  With this distributed computational environment, we needed new ways to control computation.  

Further, the size of our data (assets, textures, materials) has grown.  We have come to think most data should be stored remotely but made accessible through a data management system. It was very hard to layer this environment on the older environment, and in particular to do so in a way that other labs could easily copy and use. 

The goal of the re-write is to make the software reflect the new reality and to make it simpler to share our work with other people.

# Overview

The purpose of the ISET3d software is to enable users to edit PBRT scenes and to control the execution of the docker container that renders PBRT scenes. This is a brief overview of the system.

When using PBRT within the ISET framework, we assemble scenes within a directory.  Suppose we call the directory sceneD.  Within the directory we have a set of PBRT files that define the scene.  One might be scene.pbrt, and two others would be scene_geometry.pbrt and scene_materials.pbrt.  The geometry and materials files are referenced by a command that includes them in the scene.pbrt file when PBRT executes.

In addition to these text files, which contain the PBRT instructions, the sceneD includes additional subdirectories that contain the data needed to render the image.  These data are the assets, textures, materials, skymaps, spds (spectral power distributions), and lenses.  These directories contain the files for these properties.  Finally, there is a subdirectory called 'renderings' which will contain an EXR file that is the output of the PBRT execution.

The purpose of the ISET3d software has two main functions.  The first is to manage the PBRT files and the data files, allowing the user to edit the lights, textures, materials, lenses, and assets.  The second is to control on which machine the rendering will take place.  At Stanford we have our GPUs on machines called 'mux' and 'orange', and these are shared by all users.  Often (usually) we render the PBRT files remotely on, say, 'orange' rather than on our desktop machines.  

Also, we have a large collection of assets, skymaps, textures and lenses that are shared.  Rather than every user having a copy on their own computer, we maintain these data files on a network attached storage ('acorn').  When users want to change a skymap or add a new asset or lens, they can access them from 'acorn'.  

In summary, the ISET3d software 

 * assembles the PBRT scene files, including data needed to render the scenes. The data might be local to the user, or they might be stored remotely on 'acorn'.
 * enables the user to set the rendering parameters used by PBRT. 
 * manages whether the rendering will be done remotely (e.g., 'orange') or perhaps locally on the user's own computer.







