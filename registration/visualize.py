"""Visualize existing NIfTI vessel-mask registration outputs (new QA utility).

This script does NOT estimate a registration transform. It compares masks
in the fixed atlas physical coordinate system using nearest-neighbor resampling.
Use only de-identified, authorized data.
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import nibabel as nib
from nibabel.processing import resample_from_to
import numpy as np


def load_mask(path):
    image = nib.as_closest_canonical(nib.load(str(path)))
    if len(image.shape) != 3:
        raise ValueError(f"Expected a 3-D vessel mask: {path}")
    data = image.get_fdata()
    if not np.all(np.isfinite(data)) or np.any(data < 0):
        raise ValueError(f"Expected finite nonnegative mask labels: {path}")
    return nib.Nifti1Image((data > 0).astype(np.uint8), image.affine)


def on_grid(image, fixed):
    return np.asarray(resample_from_to(
        image, (fixed.shape, fixed.affine), order=0, mode="constant", cval=0
    ).dataobj) > 0


def dice(a, b):
    n = int(a.sum()) + int(b.sum())
    return 2 * int(np.count_nonzero(a & b)) / n if n else float("nan")


def overlay(a, b):
    # Atlas cyan, patient magenta, intersection white.
    rgb = np.zeros((*a.shape, 3), dtype=np.float32)
    rgb[a & ~b] = (0.15, 0.78, 1.0)
    rgb[b & ~a] = (1.0, 0.32, 0.65)
    rgb[a & b] = (1.0, 1.0, 1.0)
    return rgb


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixed", type=Path, required=True)
    parser.add_argument("--moving", type=Path, required=True)
    parser.add_argument("--warped", type=Path, required=True,
                        help="Moving mask after external registration, in fixed physical space")
    parser.add_argument("--output", type=Path, default=Path("registration_comparison.png"))
    args = parser.parse_args()
    fixed = load_mask(args.fixed)
    a = np.asarray(fixed.dataobj) > 0
    if not a.any():
        raise ValueError("The fixed mask is empty.")
    moving = on_grid(load_mask(args.moving), fixed)
    warped = on_grid(load_mask(args.warped), fixed)
    if not moving.any():
        print("Warning: moving mask has no foreground on the fixed grid.")
    if not warped.any():
        print("Warning: warped mask has no foreground on the fixed grid.")
    spacing = nib.affines.voxel_sizes(fixed.affine)
    fig, axes = plt.subplots(3, 3, figsize=(11, 11), facecolor="#101820")
    titles = ["Fixed atlas", "Before registration", "After registration"]
    for ax, title in zip(axes[0], titles):
        ax.set_title(title, color="white", fontsize=13)
    for row, (axis, name) in enumerate([(2, "Axial"), (1, "Coronal"), (0, "Sagittal")]):
        others = tuple(i for i in range(3) if i != axis)
        idx = int(a.sum(axis=others).argmax())
        slices = [np.take(v, idx, axis=axis).T for v in (a, moving, warped)]
        atlas, before, after = slices
        ratio = spacing[others[1]] / spacing[others[0]]
        for col, img in enumerate([overlay(atlas, np.zeros_like(atlas)),
                                   overlay(atlas, before), overlay(atlas, after)]):
            ax = axes[row, col]
            ax.imshow(img, origin="lower", interpolation="nearest", aspect=ratio)
            ax.set_xticks([])
            ax.set_yticks([])
            for spine in ax.spines.values():
                spine.set_visible(False)
            if col == 0:
                ax.set_ylabel(f"{name} | index {idx}", color="white")
    fig.suptitle("Vessel atlas registration | mask overlap QA", color="white", fontsize=17)
    fig.text(.5, .055, "Cyan: atlas only   |   Magenta: patient only   |   White: overlap",
             ha="center", color="white")
    fig.text(.5, .028, f"Whole-volume binary Dice: before {dice(a, moving):.3f} / after {dice(a, warped):.3f}  |  Not a topology metric",
             ha="center", color="white", fontsize=10)
    fig.tight_layout(rect=(0, .075, 1, .95))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(args.output, dpi=180, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Saved {args.output}")


if __name__ == "__main__":
    main()
