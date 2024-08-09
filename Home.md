# ISET3d-tiny

This repository is the next generation of [ISET3d](https://github.com/ISET/iset3d/wiki).  This version is smaller, simpler, and uses a different model for storing and managing assets.  

At the moment, the repository has many incomplete features.When it is more functional, we plan to rename this repository ISET3d-V2 and use it in place of ISET3d. 

There are several reasons for the new version.  When we originally designed ISET3 most work was done on local machines. With PBRT's GPU implementation, we have been increasingly using remote rendering and data management, largely because we do not have Nvidia GPUs on all of our local machines.  With this distributed computational environment, we needed new ways to control computation.  

Further, the size of our data (assets, textures, materials) has grown.  We have come to think most data should be stored remotely but made accessible through a data management system. It was very hard to layer this environment on the older environment, and in particular to do so in a way that other labs could easily copy and use. 

The goal of the re-write is to make the software reflect the new reality and to make it simpler to share our work with other people.







