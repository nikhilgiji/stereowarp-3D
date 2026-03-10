import os
import json
import numpy as np
from PIL import Image
from tqdm import tqdm

SOURCE_ROOT = "intermediate_data/level1"

MAX_HEIGHT_MM = 50.0


def height_to_png(height, path):
    """
    Convert float heightmap (mm) to normalized 16-bit PNG
    """

    normalized = np.clip(height / MAX_HEIGHT_MM, 0, 1)

    img16 = (normalized * 65535).astype(np.uint16)

    image = Image.fromarray(img16)

    image.save(path)


def mask_to_png(mask, path):

    mask8 = (mask.astype(np.uint8)) * 255

    image = Image.fromarray(mask8)

    image.save(path)


def convert_sequence(seq_path):

    heightmap_dir = os.path.join(seq_path, "heightmaps")

    mask_dir = os.path.join(seq_path, "masks")
    meta_dir = os.path.join(seq_path, "meta")

    os.makedirs(mask_dir, exist_ok=True)
    os.makedirs(meta_dir, exist_ok=True)

    files = sorted(
        [f for f in os.listdir(heightmap_dir) if f.endswith(".npz")]
    )

    sequence_meta = {
        "max_height_mm": MAX_HEIGHT_MM,
        "frames": len(files)
    }

    for f in tqdm(files):

        frame_id = f.replace(".npz", "")

        frame_index = frame_id.split("_")[-1]

        npz_path = os.path.join(heightmap_dir, f)

        data = np.load(npz_path)

        height_gt = data["height_gt"]
        warp_mask = data["warp_mask"]
        severity = float(data["severity"])

        height_png = os.path.join(
            heightmap_dir,
            f"frame_{frame_index}_height.png"
        )

        mask_png = os.path.join(
            mask_dir,
            f"frame_{frame_index}_warp_mask.png"
        )

        meta_json = os.path.join(
            meta_dir,
            f"frame_{frame_index}_meta.json"
        )

        height_to_png(height_gt, height_png)

        mask_to_png(warp_mask, mask_png)

        frame_meta = {
            "frame_index": int(frame_index),
            "warp_severity_mm": severity
        }

        with open(meta_json, "w") as f:
            json.dump(frame_meta, f, indent=2)

        os.remove(npz_path)

    seq_meta_path = os.path.join(meta_dir, "sequence_meta.json")

    with open(seq_meta_path, "w") as f:
        json.dump(sequence_meta, f, indent=2)


def main():

    sequences = sorted(os.listdir(SOURCE_ROOT))

    for seq in sequences:

        seq_path = os.path.join(SOURCE_ROOT, seq)

        if not os.path.isdir(seq_path):
            continue

        print(f"Converting {seq}")

        convert_sequence(seq_path)


if __name__ == "__main__":
    main()