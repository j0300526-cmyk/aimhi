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

Open http://localhost:8000 in your browser. The atlas is drawn as a transparent tube and the patient vessel as a solid red one, so an aligned vessel sits inside the tube while a missing connection leaves the tube empty. Drag to rotate, scroll or pinch to zoom, or select a preset. Toggle layers, adjust opacity, compare before/after side by side, and move the alignment slider to see an illustrative rigid correction. `docs/index.html` and `registration/viewer/index.html` are identical copies; update both. The underlying coordinates are synthetic and no registration algorithm is executed.

### 뷰어 사용법

| 기능 | 설명 |
|---|---|
| 위치 보정 | 0–100% 예시 위치 보정 비율 (정합 정확도 아님) |
| 사선 / 위 / 정면 / 측면 | 관찰 방향 선택 |
| 기준 혈관 / 비교 혈관 | 투명한 유리관(기준)과 빨간 혈관(비교)의 표시 여부 |
| 불일치 표시 | 분기 및 연결 구조가 다른 곳 표시 |
| 나란히 비교 | 정합 전과 현재 보정 상태를 함께 표시 |
| 불투명도 / 확대 | 비교 혈관의 투명도와 확대 배율 조절 |
| 시점 초기화 | 관찰 방향과 확대 배율 초기화 |

혈관을 드래그하면 회전하고, 나란히 비교할 때는 두 화면이 함께 회전합니다. 위치 보정을 0%에서 100%로 움직인 뒤 파란 원의 분기 차이와 연결 누락을 관찰해 보세요. 위치 정렬과 해부학적 대응이 다른 문제라는 점을 확인할 수 있습니다. 합성 모델 시연이며 실제 환자 데이터나 과거 실험 결과가 아닙니다.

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
