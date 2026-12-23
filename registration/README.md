# Circle of Willis — Atlas Registration Visualization

![Illustrative before and after alignment of vascular structures](../assets/registration-comparison.svg)

The figure is a newly created **synthetic 2-D schematic**. It is not a patient image, a recovered experiment result, or a claim that any registration method was successfully implemented. A translation is used to illustrate spatial alignment, while variant branches and missing connections remain mismatched.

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
