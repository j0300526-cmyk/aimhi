# Circle of Willis — Atlas Registration Visualization

![Illustrative before and after alignment of vascular structures](../assets/registration-comparison.svg)

The figure is a newly created **synthetic 2-D schematic**. It is not a patient image, a recovered experiment result, or a claim that any registration method was successfully implemented. A translation is used to illustrate spatial alignment, while variant branches and missing connections remain mismatched.

## Interactive 3D viewer

[Open the GitHub Pages viewer](https://j0300526-cmyk.github.io/aimhi/) (requires Pages publishing from `main` / `/docs` to be enabled).

[Standalone HTML viewer](viewer/index.html) — download the raw HTML file and open it in a modern browser. GitHub's README does not execute interactive HTML/JavaScript.

Alternatively, from a local clone:

```bash
python -m http.server 8000 --directory registration/viewer
````

Open http://localhost:8000 in your browser. Both canvases use the same 3D camera; drag to rotate, scroll to zoom, or select a preset. Toggle atlas and patient layers, adjust opacity, and move the alignment slider to see an illustrative rigid correction. The underlying coordinates are synthetic and no registration algorithm is executed.

## Research context

- 3-D cerebrovascular skeletonization and an attempted atlas-based alignment were performed during undergraduate research.
- Anatomical variation between patients made stable vessel-level correspondence difficult.
- TopCoW, Voreen, VoxelMorph, NiftyReg and SyN were studied; the exact registration implementation and historical outputs are not verified.

## Visualize actual outputs locally

The new QA script accepts three de-identified 3-D NIfTI segmentation masks: fixed atlas, original moving patient and externally registered moving mask. It uses the NIfTI affine to resample onto the fixed grid with nearest-neighbor interpolation; it **does not run registration**. Use outputs that share a meaningful physical coordinate system and export the warped mask in the fixed atlas space. No patient images are included.

```bash
pip install numpy scipy nibabel matplotlib
python registration/visualize.py --fixed atlas.nii.gz --moving patient.nii.gz --warped patient_registered.nii.gz --output outputs/registration_comparison.png
```

The generated figure shows matched axial, coronal and sagittal slices with cyan atlas-only, magenta patient-only and white overlap. Whole-volume binary Dice is computed from the provided masks, not from the illustrative SVG. Dice alone cannot establish anatomical branch correspondence. This is a research QA utility, not a clinical tool.

## Next steps

Recover the original registration parameters and authorized anonymized results; evaluate vessel-level correspondence, centerline distances and graph connectivity in addition to binary overlap.
