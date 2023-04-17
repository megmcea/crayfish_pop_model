# Simulations for comparing neo-female and YY-male release and direct mortality for the control of aqutic invasive species

#### Authors:          Richard A. Erickson and Hannah M. Thompson
#### Point of contact: Richard A. Erickson (rerickson@usgs.gov)
#### Repository Type:  _Jupyter Notebooks_ supporting publication
#### Year of Origin:   2023 (original publication)
#### Year of Version:  2023
#### Digital Object Identifier (DOI): https://doi.org/10.5066/P9F10VL8
#### USGS Information Product Data System (IPDS) no.: IP-149337 (internal agency tracking)

***

_Suggested Citation:_

Erickson RA and HM Thompson
2023.
Simulations for comparing YY-male release and direct mortality for the control of aqutic invasive species.
U.S. Geological Survey software release. Reston, Va.
https://doi.org/10.5066/P9F10VL8.

_Authors' [ORCID](https://orcid.org) nos.:_

- Richard A. Erickson,
  [0000-0003-4649-482X](https://orcid.org/0000-0003-4649-482X)
- Hannah M. Thompson, [0000-0001-8316-3232](https://orcid.org/0000-0001-8316-3232)


***
***

This repository contains code to simulate the use of YY-males and direct mortality such as harvest or pesticide applicaion as a
control tools for different aquatic invasive species.

# Repository organization

This repository contains one Jupyter Notebook for each species as well as standard USGS reposity files:

* `README.md`, which is this file.
* `.gitignore` is a Git ignore files for the repository.
* `LICENSE.md` is the Official USGS License. 
* `Contributing.md` describes how to contribute to this project.
* `DISCLAIMER.md` is the standard USGS disclaimer.
* `code.json` is the required meta-data about the code in a machine readable file.
* `crayfish.ipynb` contains code for the crayfish simulations.
* `lake_trout.ipynb` contains code for the lake trout simulations.
* `nile_tilapia.ipynb` contains code for the nile tilapia simulations.
* `silver_carp.ipynb` contains code for the silver carp simulations.

# Programming, math, and biology background

This code assumes the user is familiar with basic Jupyter Notebooks
and Python.
The models assumes the users are familair with ordinary differnetical quations (ODEs) and numerical methods for ODEs.
The models also assume the reader understand YY-male and neo-females.

# Code run time

Each Jupyter file takes <2 minutes to run on a standard 2022 laptop.

# Acknowledgments 

Funding for the coding portion of this study was provided by the USGS
Biothreats and Invasive Species Program.
