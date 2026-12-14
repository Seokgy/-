# 한국인은 왜 힐링 게임에서도 열심히 살까?

탐색적데이터분석 · 3조 물음표 · 2026년 12월 14일 통합최종보고서 재현 자료

『모여봐요 동물의 숲』의 무주식과 대출을 출발점으로 게임 동기, 미래·사회 보상, 보상 관련 뇌 반응, 한국의 경쟁·협력 환경을 살펴봤습니다. 게임·뇌과학·사회 통계의 참여자는 서로 다릅니다. 게임 선택의 설명은 가설 수준이며, 공개 자료에는 한국 플레이어의 대출 상환과 접속 여부를 연결한 기록이 없습니다.

| 경로 | 내용 |
| --- | --- |
| [분석 노트북](code/최종통합_EDA.ipynb), [실행 코드](code/run_local.py) | 동일한 15개 분석 셀의 노트북과 실행 스크립트 |
| `data/raw/` | 게임 규칙·시세·품목, 나라별 집계, OpenNeuro 이벤트, 저자 ROI, NeuroVault 통계 지도, 사회 지표 |
| `results/` | 보고서 기준 집계 결과와 그래프. 뇌 지도는 공개 그림에서 해부 배경을 뺀 버전 |
| `DATA_REGISTRY.csv`, `DATA_SOURCES.md` | 보고서 참고번호, 자료 형태, 공개 경로, 추가 후보 자료 |
| `SHA256SUMS.txt` | 공개 패키지 파일 체크섬 |

[640명 설문 문항 대응표](data/raw/survey/codebook.csv) · [61개국 심화 노트북](code/02_future_reward_advanced.ipynb) · [심화 결과](results/future_reward_advanced/) · [영상 장면 비교표와 그래프](results/tables/video_scenes/)

## 실행

Python 3.12 환경에서 터미널을 열어 이 폴더로 이동한 뒤 실행합니다.

```powershell
python -m pip install -r requirements.txt
python code/run_local.py
```

노트북에서 실행하려면 `python -m notebook`을 실행하고 `code/최종통합_EDA.ipynb`에서 커널 재시작 후 전체 셀을 실행합니다. 새 산출물은 `rerun/`에 저장합니다. 한글 그래프는 Windows의 맑은 고딕이나 Noto Sans CJK KR을 사용합니다.

기본 실행은 공개 검증본 640명의 응답에서 문항 10개를 읽어 설문 표 6개와 그래프 4개를 포함한 총 표 24개와 그래프 24개를 생성합니다. 플레이 빈도와 목표 달성의 상관에는 유효 응답 636명이 들어갑니다. 별도 복원은 선택 사항입니다. 아래 명령은 팀 보관 ZIP에서 기존 선택 응답과 뇌 지도용 해부 배경을 복원합니다. 두 설문판이 모두 있으면 검증본을 사용합니다.

```powershell
python code/restore_inputs.py ..\Reward-EDA-Local-Reproduction.zip
python code/run_local.py
```

OpenNeuro 이벤트는 선택 반응시간을, 저자 ROI와 NeuroVault 통계 지도는 각각 별도의 fMRI 대비를 다룹니다. 현대사회 부분은 OECD PISA와 사교육비 등 공개 집계를 사용했습니다. PISA 학생별 원자료와 WVS 개인 응답은 후속 후보입니다. 신규 설문은 실시하지 않았습니다.

## 심화 분석

[실행 노트북](code/extension.ipynb) · [Python 코드](code/extension.py) · [결과표 19개와 그래프 4개](results/extension/) · [분석 방법과 검증 기록](IMPLEMENTATION_LOG.md)

Reward-EDA 폴더에서 아래 명령으로 옥스퍼드 플레이 시간과 심리 응답, 목표 달성과 재미·즐거움, 한국과 해외의 시간할인 점수 차이를 계산합니다.

```sh
python -m pip install -r requirements.txt
python code/extension.py
```

세 연구의 참여자는 서로 다릅니다. 개인별 파생 자료는 로컬의 rerun/extension에만 생성됩니다.
