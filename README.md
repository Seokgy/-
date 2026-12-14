# 한국인은 왜 힐링 게임에서도 열심히 살까?

## 교수님 제출용 데이터

[제출 데이터](Reward-EDA/data/) · [출처·변수·복원 목록](Reward-EDA/data/DATA_REGISTRY.csv) · [파일별 행 수와 해시](Reward-EDA/data/metadata/PUBLIC_FILES.csv) · [최종 결과 157행](Reward-EDA/data/processed/FINAL_VERIFIED_RESULTS.csv)

집단 뇌지도 원본, 게임 경제 분석 필드와 기존 집계표를 제공한다. 개인별 자료는 공식 출처에서 로컬로 복원한다. 상세 파일 구분과 절차는 [데이터 안내](Reward-EDA/data/README.md)를 참조한다.

탐색적데이터분석 · 3조 물음표 · 2026-12-14 고도화 분석 · [기존 GitHub](https://github.com/Seokgy/animal-crossing-eda) f705282 기반

동물의 숲에서 집을 넓히고 돈을 모으는 일이 즐거움과 어떻게 연결될까? 한국 이용자가 상환부터 한다는 인상에서 출발해 게임 구조, 국가별 응답, 실제 플레이 시간, 목표 달성 체감, 지연 선택, 보상 처리, 문화와 경쟁·협력의 맥락을 순서대로 살폈다. 각 자료의 표본은 다르다.

**최종 표 157행 · 자료 23항목 · 권장 그림 56종**　기존 검증 지표 107행에 50행을 추가했다. 35종은 기존 도표를 다시 출력했고 새 그림은 뇌과학 14종과 일반 분석 7종이다. graphs의 기본 PNG 35개는 대조용 중복본이다. 최신 결과는 아래 링크를 기준으로 읽는다.

- [수치·분모·신뢰구간 CSV](Reward-EDA/enhancements/documentation/FINAL_VERIFIED_RESULTS.csv) · [자료 등록표](Reward-EDA/enhancements/documentation/FINAL_DATA_REGISTRY.csv)
- [그림 목록](Reward-EDA/enhancements/documentation/FIGURE_CATALOG.csv)
- [출처·고지](Reward-EDA/enhancements/documentation/REFERENCES.md)

## 핵심 발견

640명 설문에서 목표를 빨리 달성했다고 느낀 정도와 즐거움이 양의 관계를 보였다. 빈도 보정 636명에서 순위 부분상관은 0.366이다. 별도의 미국 모집 자료에서 이용시간과 즐거움의 상관은 0.208이며 엄격 조건에서는 0.128이다. 61개국에서 한국 거주자와 그 외 참여자의 평균 시간할인 점수 차이 구간에는 0이 들어갔다.

![공통 44명의 행동과 ROI 차이](Reward-EDA/enhancements/neuroscience/figures/brain_behavior/linked_enhanced.png)

사회 조건 선택에 평균 0.223초가 더 걸렸으나 저자가 제공한 피드백 관련 ROI의 차이는 불확실했다. 공통 44명에서 두 차이의 ρ는 −0.010이다. [선택 시점의 뇌지도](Reward-EDA/enhancements/neuroscience/figures/fmri/triplanar_enhanced.png)와 [심리 설문](Reward-EDA/enhancements/visualization/figures/fun_enhanced.png)을 함께 읽는다. 게임 중 뇌 활동, 성취로 인한 회복과 국가별 상환 우선 행동은 확인하지 못했다.

## 실행

Windows Python 3.12와 한글 글꼴을 사용한다. 먼저 Reward-EDA 폴더에서 실행한다. 실행하면 이 사본의 생성 결과가 갱신되므로 출력 보존이 필요하면 별도 사본에서 진행한다.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r enhancements/requirements.txt
.\.venv\Scripts\python.exe run_all.py --source "D:\원본경로\Reward-EDA"
.\.venv\Scripts\python.exe enhancements/run_enhancements.py
```

세 번째 줄의 예시 경로는 허가받은 로컬 원본 트리로 바꾼다. 이미 `_private`가 복원된 통합 사본에서는 설치 후 `python enhancements/run_enhancements.py --all`로 기본 분석부터 보완 분석까지 실행할 수 있다. Python은 같은 환경의 실행 파일을 사용한다. 기본 분석은 `python run_all.py`로도 실행된다. analysis.ipynb와 enhancements/analysis_enhanced.ipynb는 같은 실행기를 사용하며 두 번째는 기본 그림 35종 재출력을 생략한다. 구조상 보완 폴더만으로는 실행되지 않는다.

### 원자료 복원

1. `code/inputs.json`의 원본 상대경로·해시, 최종 자료등록표와 원출처 이용 조건을 확인한다. `python run_all.py --download`는 공식 출처에서 필요한 입력을 요청한다. 원격 전체 복원은 미확인이다. 실패 시 승인된 로컬 트리를 --source로 지정한다. 파일 해시가 다르면 분석을 중단하고 해당 자료 판본을 확인한다.
2. 옥스퍼드 [OSF 원본](https://osf.io/fev95/)의 formr.rds와 telem_data (since Sep 2020).txt를 입력 목록의 동일 폴더에 둔다. [NeuroVault](https://neurovault.org/images/790566/) 직접 다운로드가 실패하면 [저자 동일 지도](https://raw.githubusercontent.com/DVS-Lab/istart-socdoors/fe3a4096a8d14b619e155f1844529bbe3baa80f6/derivatives/neurovault/Fig-2_ROIs/thresh_zstat1_model-1_socialdoors_act_cnum-3_cname-decision.nii.gz)를 data/raw/brain/map_790566.nii.gz로 준비한다. OpenNeuro 입력은 고정 버전의 두 과제 이벤트 118개다. 개인 T1과 건강표는 불필요하다.
3. 새 지도는 [세 가지 참조 입력](Reward-EDA/enhancements/neuroscience/references/templates.csv)이 없으면 HTTPS로 요청한다. 기관 인증서 오류 시 검증된 원본을 표의 파일명으로 `_private/atlas`에 둔다. GIN 자료의 초도 해시는 별도 기관 서명으로 검증하지 못했다. 지도용 파일은 원본 배포 묶음에서 데이터와 라벨만 읽는다.

## 자료와 공개 범위

기존 code, reference, graphs 및 기본 분석 표는 대조용이다. enhancements의 neuroscience와 visualization에 코드·그림·집계표가 있고 documentation에는 최종 결과와 발표 지침이 있다. 집계, 대응 비교, 순위상관, 부트스트랩, 순열, 회귀와 표준공간 좌표 변환에 Python을 썼다. LLM으로 응답이나 행동을 분류하지 않았다.

공개본에는 코드·집단 지도·선별 필드·집계·출처·그림을 제공한다. `_private` 전체와 이전 ZIP, 원자료 및 개인별 연결 그림은 로컬 전용이다.
