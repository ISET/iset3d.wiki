
Specific to local case


The purpose of the ISET3d software has two main functions.  The first is to manage the PBRT files and the data files, allowing the user to edit the lights, textures, materials, lenses, and assets.  The second is to control on which machine the rendering will take place.  At Stanford we have our GPUs on machines called 'mux' and 'orange', and these are shared by all users.  Often (usually) we render the PBRT files remotely on, say, 'orange' rather than on our desktop machines.  

Also, we have a large collection of assets, skymaps, textures and lenses that are shared.  Rather than every user having a copy on their own computer, we maintain these data files on a network attached storage ('acorn').  When users want to change a skymap or add a new asset or lens, they can access them from 'acorn'.  

In summary, the ISET3d software 

 * assembles the PBRT scene files, including data needed to render the scenes. The data might be local to the user, or they might be stored remotely on 'acorn'.
 * enables the user to set the rendering parameters used by PBRT. 
 * manages whether the rendering will be done remotely (e.g., 'orange') or perhaps locally on the user's own computer.
