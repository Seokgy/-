# 한국인은 왜 힐링 게임에서도 열심히 살까?

탐색적데이터분석 · 3조 물음표 · 2026년 12월 14일 제출용 코드와 데이터

『모여봐요 동물의 숲』의 무주식과 주택 대출에서 시작해 게임 동기, 미래·사회 보상, 뇌과학 실험, 한국 사회의 경쟁·협력 지표를 살펴봤습니다. 게임·뇌과학·사회 통계는 각각 별개 표본에서 나왔습니다. 공개 자료에는 한국 플레이어의 상환 시점과 이후 접속을 연결한 기록이 없습니다.

| 자료 | 내용 |
| --- | --- |
| [코드](Reward-EDA/code/) | [분석 노트북](Reward-EDA/code/최종통합_EDA.ipynb)과 [Python 실행 코드](Reward-EDA/code/run_local.py) |
| [데이터](Reward-EDA/data/) | [분석 입력](Reward-EDA/data/raw/), [가공 데이터](Reward-EDA/data/processed/), [출처 목록](Reward-EDA/DATA_REGISTRY.csv) |
| [그래프](Reward-EDA/results/graphs/) | 게임 경제, 보상 뇌과학, 현대사회 분석 시각화 |
| [결과 표](Reward-EDA/results/tables/) | 그래프 해석과 비교에 사용한 집계값 |
| [실행 방법](Reward-EDA/README.md) · [자료 이용 조건](Reward-EDA/DATA_SOURCES.md) | 재현 설명, 관측 단위, 공개 범위 |
| [한국어·영어 영상 비교](Reward-EDA/results/tables/video_scenes/) | [장면 근거 CSV](Reward-EDA/data/processed/video_scenes/장면근거.csv) · [순서 그래프](Reward-EDA/results/graphs/video_scenes/플레이어별_행동순서.png) · 영상 4편, 시각 10개 |
| [61개국 미래 보상](Reward-EDA/code/02_future_reward_advanced.ipynb) | [심화 분석 표 8개와 그래프 6개](Reward-EDA/results/future_reward_advanced/) |
| [최신 코드·데이터 ZIP](Reward-EDA-GitHub.zip) | 분석 폴더의 코드·데이터·시각화 및 SHA-256 체크섬. 논문 PDF 제외 |

```sh
cd Reward-EDA
python -m pip install -r requirements.txt
python code/run_local.py
```

기본 실행으로 640명 공개 설문의 표 6개·그래프 4개를 포함해 표 24개와 그래프 24개를 재계산할 수 있습니다. 영상 사례와 61개국 심화 노트북의 결과는 위 표에서 따로 열 수 있습니다. 파일명에 20261210이 들어간 ZIP은 보관용 이전 판입니다.

## 심화 분석

[실행 노트북](Reward-EDA/code/extension.ipynb) · [Python 코드](Reward-EDA/code/extension.py) · [결과표 19개와 그래프 4개](Reward-EDA/results/extension/) · [분석 방법과 검증 기록](Reward-EDA/IMPLEMENTATION_LOG.md)

Reward-EDA 폴더에서 아래 명령으로 옥스퍼드 플레이 시간과 심리 응답, 목표 달성과 재미·즐거움, 한국과 해외의 시간할인 점수 차이를 계산합니다.

```sh
python -m pip install -r requirements.txt
python code/extension.py
```

세 연구의 참여자는 서로 다릅니다. 개인별 파생 자료는 로컬의 rerun/extension에만 생성됩니다.
