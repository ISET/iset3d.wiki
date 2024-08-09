# Overview

ISET3d software enables users to 

  * create and edit PBRT data to render spectral scenes, and 
  * control the parameters and execution of a docker container that renders scenes using PBRT. 
  * to integrate these renderings with ISETCam and ISETBio.

# PBRT scenes

Some ISET3d principles are the same, no matter whether you are rendering on a remote machine or a local machine. 

We assemble the data necessary to render a scene within a directory, identified by its **scenename**, such as **ChessSet**. When organized by ISET3d, the directory has three PBRT files.  One is called **scenename.pbrt**, and two others are **scenename.pbrt** and **scenename.pbrt**.  The **scenename.pbrt** file includes the geometry and materials files when PBRT executes.  These files contain the rendering instructions used by PBRT. 

Within Matlab, the information about the scenes is collected into a class that we call a 'recipe'. We edit the recipe parameters, which define the data files and rendering parameters, using recipe.set and recipe.get functions.  

Once we are satisfied with the parameter, we write PBRT files and collect up the necessary data files.  The code looks something like this

```
thisR = piRecipeCreate('mySceneName');
... edits in here ...
piWrite(thisR);
```

In addition to the main scene directory, piWrite() creates specific subdirectories as needed to contain the data files. The data files include assets (objects), textures, materials, skymaps, spds (spectral power distributions), and lenses. The files in these subdirectories are also referenced within the *.pbrt files.  

Finally, there is a subdirectory called 'renderings' which will contain an EXR file that is the output of the PBRT execution.

These files can be stored and the PBRT rendering can take place in two different ways:  using remote resources or local resources.

## Remote rendering model

Although Matlab and ISET3d runs on a person's local computer, we often use data and compute hardware (GPUs) on remote machines within the network. These pages on [remote rendering](Remote_rendering) describe the concepts and functions for remote rendering.  There are also example scripts.

## Local Rendering model

It is also possible to do the rendering on a person's local computer, without any remote resources.  These pages on [local rendering](Local_rendering) describe how to run using only local data and local hardware.


