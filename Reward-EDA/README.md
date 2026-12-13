# 한국인은 왜 힐링 게임에서도 열심히 살까?

탐색적데이터분석 · 3조 물음표 · 2026년 12월 13일 통합최종보고서 재현 자료

『모여봐요 동물의 숲』의 무주식과 대출을 출발점으로 게임 동기, 미래·사회 보상, 보상 관련 뇌 반응, 한국의 경쟁·협력 환경을 살펴봤습니다. 게임·뇌과학·사회 통계의 참여자는 서로 다릅니다. 게임 선택의 설명은 가설 수준이며, 공개 자료에는 한국 플레이어의 대출 상환과 접속 여부를 연결한 기록이 없습니다.

| 경로 | 내용 |
| --- | --- |
| [분석 노트북](code/최종통합_EDA.ipynb), [실행 코드](code/run_local.py) | 동일한 15개 분석 셀의 노트북과 실행 스크립트 |
| `data/raw/` | 게임 규칙·시세·품목, 나라별 집계, OpenNeuro 이벤트, 저자 ROI, NeuroVault 통계 지도, 사회 지표 |
| `results/` | 보고서 기준 집계 결과와 그래프. 뇌 지도는 공개 그림에서 해부 배경을 뺀 버전 |
| `DATA_REGISTRY.csv`, `DATA_SOURCES.md` | 보고서 참고번호, 자료 형태, 공개 경로, 추가 후보 자료 |
| `SHA256SUMS.txt` | 공개 패키지 파일 체크섬 |

## 실행

Python 3.12 환경에서 터미널을 열어 이 폴더로 이동한 뒤 실행합니다.

```powershell
python -m pip install -r requirements.txt
python code/run_local.py
```

노트북에서 실행하려면 `python -m notebook`을 실행하고 `code/최종통합_EDA.ipynb`에서 커널 재시작 후 전체 셀을 실행합니다. 새 산출물은 `rerun/`에 저장합니다. 한글 그래프는 Windows의 맑은 고딕이나 Noto Sans CJK KR을 사용합니다.

공개본만으로 게임 경제, 국가별 집계, 반응시간·ROI·뇌 지도 수치, 사회 지표를 다시 계산할 수 있습니다. 기존 공개 설문의 집계표와 그래프는 `results/`에서 읽을 수 있습니다. 설문 선택 응답과 TemplateFlow 해부 배경까지 사용하려면 팀이 보관하는 로컬 ZIP에서 두 파일을 복원합니다. 복원 파일 및 재실행 출력은 `.gitignore`에 등록되어 있습니다.

```powershell
python code/restore_inputs.py ..\Reward-EDA-Local-Reproduction.zip
python code/run_local.py
```

OpenNeuro 이벤트는 선택 반응시간을, 저자 ROI와 NeuroVault 통계 지도는 각각 별도의 fMRI 대비를 다룹니다. 현대사회 부분은 OECD PISA와 사교육비 등 공개 집계를 사용했습니다. PISA 학생별 원자료와 WVS 개인 응답은 후속 후보입니다. 신규 설문은 실시하지 않았습니다.
