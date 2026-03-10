import numpy as np
import os
import json

class IntermediateExporter:

    def __init__(self, base_dir):

        self.base_dir = base_dir

    def save_frame(self, seq_id, frame_id, height_gt, warp_mask, severity):

        path = f"{self.base_dir}/seq_{seq_id:03d}/heightmaps"

        os.makedirs(path, exist_ok=True)

        np.savez(
            f"{path}/frame_{frame_id:03d}.npz",
            height_gt=height_gt,
            warp_mask=warp_mask,
            severity=severity
        )

    def save_meta(self, seq_id, meta):

        path = f"{self.base_dir}/seq_{seq_id:03d}/meta"

        os.makedirs(path, exist_ok=True)

        with open(f"{path}/meta.json","w") as f:

            json.dump(meta,f,indent=2)