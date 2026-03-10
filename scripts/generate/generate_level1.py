import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.append(str(ROOT))

import yaml
import numpy as np

from python_generator.src.generation.heightfields.heightfield_generator import HeightFieldGenerator
from python_generator.src.generation.footprints.footprint_generator import FootprintGenerator
from python_generator.src.generation.warp.warp_model import WarpModel
from python_generator.src.io.exporters.intermediate_exporter import IntermediateExporter


config = yaml.safe_load(open("configs/level1_dataset.yaml"))

bed = config["bed"]["size_mm"]
res = config["heightmap"]["resolution"]

gen = HeightFieldGenerator(bed,res)

foot = FootprintGenerator(gen.X, gen.Y)

warp_model = WarpModel(
    config["warp"]["sigma_range"],
    config["warp"]["alpha_max_range"],
    config["warp"]["warp_start_range"]
)

exporter = IntermediateExporter(config["output"]["intermediate_dir"])

frames = config["dataset"]["frames_per_sequence"]

for seq in range(config["dataset"]["num_sequences"]):

    footprint, corners = foot.rectangle()

    sigma, alpha_max, t0 = warp_model.sample_parameters(frames)

    cx, cy = corners[0]

    for t in range(frames):

        nominal = gen.generate_nominal(footprint,t,config["printing"]["delta_h_mm"])

        alpha = warp_model.alpha(t,t0,frames,alpha_max)

        warp = gen.generate_warp(cx,cy,sigma,alpha)

        height_gt = gen.build_heightfield(footprint,warp,nominal)

        warp_mask = (height_gt-nominal)>0.05

        severity = float((height_gt-nominal).max())

        exporter.save_frame(seq,t,height_gt,warp_mask,severity)

    exporter.save_meta(seq,{"sigma":sigma,"alpha_max":alpha_max})