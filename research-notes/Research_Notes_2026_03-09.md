# 의료영상 분할 및 뇌혈관 정합 연구 보고서

**연구 기간:** 2026년 3월–9월  
**구분:** 의료 AI 학부연구생  
**연구 분야:** Medical Image Segmentation · Atlas Registration · Cerebrovascular Analysis

## 1. 연구 개요

의료영상에서 병변의 경계를 정확하게 분할하고, 환자별 해부학적 차이가 큰 혈관 구조를 공통 좌표계에서 비교하는 방법을 연구했다. 피부 병변 분할 실험과 뇌혈관 스켈레톤 및 Atlas 정합 시도를 중심으로, 정량 지표와 해부학적 타당성을 함께 검토했다.

| 기간 | 연구 내용 |
|---|---|
| 3월 | 의료영상 분석 및 관련 논문 조사 |
| 5월 | U-Net 기반 피부 병변 분할, 경계 가중 손실 함수 실험 및 원고 정리 |
| 7월 | Atlas 기반 분할 및 변형 정합 방법 검토 |
| 8월 | 뇌혈관 Skeletonization, Atlas 정합 시도, TopCoW 및 Centerline Graph 검토 |
| 9월 | 연구 활동 종료 |

## 2. 피부 병변 분할 (Skin Lesion Segmentation)

### 연구 목적

기존 픽셀 단위 손실 함수는 병변 내부와 배경을 구분하는 데 효과적이지만 불명확한 병변 경계를 세밀하게 학습하는 데 한계가 있다. 경계 영역의 학습 비중을 조절하여 분할 결과의 경계 정확도를 개선하는 방법을 검토했다.

### 실험 방법

- 데이터: ISIC 2018 Task 1, 학습 2,335장 및 검증 259장.
- 모델: U-Net, Adam optimizer, learning rate 1e-4, batch size 8, 30 epochs.
- Ground truth mask의 팽창·침식 차이를 이용해 경계 영역을 구성했다.
- Boundary Weighted BCE + Dice Loss와 학습 진행에 따라 경계 가중치를 높이는 방식(Curriculum)을 비교했다.
- BCE, BCE+Dice, Focal+Dice, BCE+Tversky, Kervadec Boundary Loss 등을 비교군으로 사용하고 Dice, IoU, Boundary Dice, Boundary IoU, HD95로 평가했다.

### 결과 및 해석

연구 원고에는 24개 통제 실험과 3개 랜덤 시드 비교가 기록되어 있다. 다중 시드 결과에서 Boundary IoU 0.319 및 HD95 10.24를 기록했으며 BCE 기준 각각 9.6% 개선 및 10.3% 감소했다. Kervadec 구현 대비 약 150배의 속도 차이는 **손실 함수 forward 연산 시간** 비교이며 전체 추론 속도는 아니다.

[연구 원고 PDF](../Progressive_Boundary_Weighted_Loss_UNet_Skin_Lesion.pdf)

## 3. Circle of Willis — 뇌혈관 구조 분석 및 Atlas Registration

### 연구 목적

윌리스 동맥륜의 환자별 혈관 형태와 분기 구조 차이를 고려하여 기준 Atlas와 개별 혈관 구조 간 대응 관계를 확인하고자 했다. 단순히 혈관 마스크를 겹치는 것뿐 아니라 혈관 중심선과 연결 구조를 분석하는 것이 중요하다.

### 수행 내용

- 3차원 뇌혈관 구조를 얇은 중심 구조로 표현하는 Skeletonization 작업을 수행했다.
- 기준 Atlas와 개별 혈관 구조의 정합을 시도했다.
- 환자별 혈관 형태와 분기·연결 구조의 차이로 인해 안정적인 해부학적 대응 관계를 얻는 데 어려움을 경험했다.

![정합 전후 혈관 비교 개념도](../assets/registration-comparison.svg)

**[3D 인터랙티브 정합 뷰어](../registration/viewer/index.html)** · [시각화 실행 방법](../registration/README.md)

위 그림과 뷰어는 연구 과정에서 확인한 문제를 설명하기 위해 사후 제작한 합성 예시이며 당시 환자 영상 또는 실험 결과가 아니다.

### 기술적 한계

영상의 공간적 위치를 맞추는 것과 동일한 혈관 분기를 대응시키는 것은 서로 다른 문제다. 환자별 혈관 연결 구조가 다른 경우 정합을 통해 위치 차이를 줄여도 해부학적 불일치가 남을 수 있다. 정합 시도는 목표로 한 대응 정확도에 도달하지 못했다. 당시의 정확한 변환 파라미터 및 정량 결과는 보존된 자료에서 확인되지 않아 별도 수치로 제시하지 않는다.

## 4. 관련 방법 및 논문 검토

| 주제 | 검토 내용 |
|---|---|
| VoxelMorph | Fixed/Moving image, deformation field, spatial warping 및 segmentation-assisted registration |
| NiftyReg / SyN | 전통적 비선형 정합, B-spline 및 변형장의 folding 문제 |
| TopCoW | 윌리스 동맥륜 혈관 분할·라벨링과 해부학적 변이 |
| Voreen | 중심선 추출, node-edge graph 표현, self-loop 및 잘못된 분기 연결 |
| 혈관 형태 특징 | 중심선 반지름, 길이, 곡률, 굴곡도 및 분기각 |
| 동맥류 위치 분석 | 52개 위치 분류 체계 검토; TopCoW 혈관 라벨과는 별도 체계 |
| SwinCross | 모달리티 간 feature fusion과 공간 정합의 차이 |

이 항목들은 논문 및 기술 검토에 해당한다. 각 도구의 직접 구현, 52-class 분류기 학습 또는 대회 참가 성과를 의미하지 않는다.

## 5. 후속 평가 방향

- 마스크 Dice와 함께 혈관 중심선 거리, 혈관별 대응 및 그래프 연결성 평가.
- 누락 혈관 및 잘못된 연결을 별도로 분석하는 topology-aware 평가.
- 실제 정합 결과가 확보되면 NIfTI 기반 단면 오버레이로 정합 전후 비교.

[정합 결과 시각화 도구 및 실행 안내](../registration/README.md)

## 6. 연구를 통해 얻은 점

피부 병변 분할에서는 영역 단위 지표뿐 아니라 경계 평가가 중요하다는 점을 확인했다. 뇌혈관 연구에서는 영상 좌표의 정렬만으로 해부학적 구조의 일치가 보장되지 않는다는 한계를 경험했다. 이후 의료영상 분석에서 정량 지표와 실제 구조의 타당성을 함께 판단하는 관점을 갖게 되었다.

본 보고서는 수행 경험과 연구 원고를 바탕으로 정리한 포트폴리오 문서다. 환자 영상이나 미확인 실험 수치는 공개하지 않으며, 원고의 학술 게재 여부는 별도로 확인이 필요하다.
