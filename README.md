# 한국인은 왜 힐링 게임에서도 열심히 살까?

탐색적데이터분석 · 3조 물음표 · 2026년 12월 13일 제출용 코드와 데이터

『모여봐요 동물의 숲』의 무주식과 주택 대출에서 시작해 게임 동기, 미래·사회 보상, 뇌과학 실험, 한국 사회의 경쟁·협력 지표를 살펴봤습니다. 게임·뇌과학·사회 통계는 각각 별개 표본에서 나왔습니다. 공개 자료에는 한국 플레이어의 상환 시점과 이후 접속을 연결한 기록이 없습니다.

| 자료 | 내용 |
| --- | --- |
| [코드](Reward-EDA/code/) | [분석 노트북](Reward-EDA/code/최종통합_EDA.ipynb)과 [Python 실행 코드](Reward-EDA/code/run_local.py) |
| [데이터](Reward-EDA/data/) | [분석 입력](Reward-EDA/data/raw/), [가공 데이터](Reward-EDA/data/processed/), [출처 목록](Reward-EDA/DATA_REGISTRY.csv) |
| [그래프](Reward-EDA/results/graphs/) | 게임 경제, 보상 뇌과학, 현대사회 분석 시각화 |
| [결과 표](Reward-EDA/results/tables/) | 그래프 해석과 비교에 사용한 집계값 |
| [실행 방법](Reward-EDA/README.md) · [자료 이용 조건](Reward-EDA/DATA_SOURCES.md) | 재현 설명, 관측 단위, 공개 범위 |
| [전체 자료 ZIP](Reward-EDA-GitHub.zip) | 내려받아 사용하는 패키지 |

```sh
cd Reward-EDA
python -m pip install -r requirements.txt
python code/run_local.py
```

공개본으로 표 18개와 그래프 20개를 재계산할 수 있습니다. 기존 640명 공개 연구의 집계 결과는 결과 표와 그래프에서 확인할 수 있습니다.
