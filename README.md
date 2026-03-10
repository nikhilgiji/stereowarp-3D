# StereoWarp3D — Synthetic Stereo Warping Detection Dataset for Anomaly Detection

SWD3D is a synthetic stereo dataset designed to study **3D printing failure detection**, particularly **corner warping** in FDM printing.

The dataset is generated using a hybrid pipeline:

Python → geometry simulation → Unity → stereo rendering → benchmark dataset.

It provides **precise ground truth geometry** including height fields, warping masks, and stereo depth.

# Motivation

3D printing failures such as **corner warping** can ruin long prints. Early detection enables:

- automatic print cancellation
- parameter adjustment
- closed-loop printer control

However, real datasets are limited.

SWD3D addresses this by generating **large-scale synthetic stereo data** with full ground truth.

---

# Dataset Overview

SWD3D is released in **three progressive levels**.

| Level | Goal | Complexity |
|-----|-----|-----|
| Level 1 | clean geometry benchmark | low |
| Level 2 | realistic appearance | medium |
| Level 3 | full printing process simulation | high |

---

# Repository Structure

SWD3D/
configs/
datasets/
docs/
experiments/
intermediate_data/
logs/
models/
python_generator/
scripts/
tools/
unity_project/

Key directories:

| Folder | Purpose |
|------|------|
| python_generator | synthetic geometry generator |
| unity_project | Unity rendering pipeline |
| intermediate_data | Python → Unity transfer data |
| datasets | final dataset export |
| scripts | generation / rendering / validation |
| experiments | benchmark tasks |

---

# Pipeline Overview

The dataset is generated in **two stages**.

Python
│
│ generate footprints + height fields
│
▼
intermediate_data
│
│ Unity loads heightmaps
│ builds meshes
│ renders stereo
│
▼
datasets/dataset_levelX

---

# Level 1 — Basic Geometry Dataset

Level-1 focuses purely on **geometry correctness**.

No photorealism is used.

This level allows research on:

- stereo depth
- height reconstruction
- warp detection

---

## Geometry Model

The printed object is represented as a **height field** over the bed.

Nominal height:

H_nom(x,y,t) = h_t * 1[(x,y) ∈ footprint]

Warp deformation:

ΔH_warp(x,y,t) =
α(t) * exp( -||[x,y] - c||² / (2σ²) )

Total height:

H_gt = H_nom + ΔH_warp

---

## Level 1 Pipeline

scripts/generate/generate_level1.py
│
▼
python_generator
│
▼
intermediate_data/level1
│
▼
Unity rendering
│
▼
datasets/dataset_level1

---

## Level 1 Outputs

Each frame exports:

rgb_left.png
rgb_right.png

depth_left.exr
depth_right.exr

bed_mask.png
part_mask.png

height_gt.npy
warp_mask.npy

metadata.json

---

## Dataset Size

Typical Level-1 configuration:

| Parameter | Value |
|------|------|
Sequences | 200 |
Frames per sequence | 100 |
Stereo pairs | 20k |

---

# Level 2 — Vision Realism Dataset

Level-2 introduces **domain randomization**.

This improves **synthetic → real transfer**.

Randomized parameters include:

Lighting
- HDR environments
- directional lights
- shadows

Materials
- bed textures
- filament reflectance
- surface roughness

Camera
- sensor noise
- exposure
- lens distortion

Scene elements
- printer frame
- gantry
- partial occlusions

---

## Level 2 Goal

Train models robust to **real camera conditions**.

---

# Level 3 — Full Printing Simulation

Level-3 simulates the **printing process over time**.

New features include:

- layer-by-layer growth
- moving toolhead
- extrusion paths
- temporal failure onset

Warp progression:

α(t) = α_max * sigmoid(β(t - t0))

This mimics real prints where warping gradually increases.

---

# Dataset Tasks

SWD3D supports multiple tasks.

---

## Stereo Depth Estimation

Input:

I_L, I_R

Target:

Depth

Metrics:

- RMSE
- AbsRel
- δ < 1.25

---

## Height Field Reconstruction

Predict:

H(x,y)

Metrics:

- MAE (mm)
- RMSE (mm)

---

## Warping Detection

Predict:

warp_mask

Metrics:

- IoU
- F1 score

---

## Warp Severity Regression

Predict scalar:

w_t = max(H_gt - H_nom)

Metric:

- MAE (mm)

---

# Running the Pipeline

## 1 Generate geometry

python scripts/generate/generate_level1.py

Outputs:

intermediate_data/level1

---

## 2 Copy intermediate data

intermediate_data/level1
→
unity_project/Assets/StreamingAssets/intermediate_data

---

## 3 Render dataset

Open Unity project:

unity_project/

Run the rendering scene.

Outputs:

datasets/dataset_level1

---

## 4 Validate dataset

python scripts/validate/validate_level1.py

---

# Visualization

Limited use of notebooks is recommended.

Available notebooks:

python_generator/notebooks

Examples:

- height field visualization
- warp distribution statistics
- dataset sanity checks

Libraries used:

- Plotly
- Seaborn
- Matplotlib

---

# Future Work

Possible extensions:

- 4D Gaussian splatting reconstruction
- domain adaptation methods
- real printer dataset alignment
- reinforcement learning print control

---

# Citation

If you use this dataset please cite:

@dataset{swd3d2026,
title={SWD3D: Stereo Warping Detection Dataset for Additive Manufacturing},
year={2026}
}

---

# License

MIT License

---

# Acknowledgments

Developed for research in

**AI for Context and Activity Recognition Lab**