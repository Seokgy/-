# 데이터 출처와 관측 단위

| 입력 파일 | 출처 / 유형 | 분석 |
|---|---|---|
| published/nishimura_country.csv | Nishimura 2023, https://doi.org/10.57518/digrajproc.13.0_70, 표 3·4 정확한 값 / 그림 1의 평균은 눈금 판독 근사 | 국가별 표본 및 집계 비교. CC BY 4.0, 원응답 아님 |
| published/esa_korea_global.csv | ESA/AudienceNet 2025, Power of Play, pp.48–49, https://www.theesa.com/wp-content/uploads/2025/09/PoP-2025-v10-web-spreads.pdf | 공개 집계율의 한국-전체 차이, 전체에 한국 포함 |
| country_discount.csv | Ruggeri et al. 2022, https://doi.org/10.1038/s41562-022-01392-w / https://osf.io/download/bu6fd/ | 첨부 61개국 집계표 가중 재계산, 13,633과 논문 N=13,629 차이 미해결, 개인 자료 위치는 아래 참고 |
| published/kang_vmpfc.csv | Kang et al. 2013 Results, Fig.4, https://doi.org/10.1523/JNEUROSCI.5084-12.2013 | 공개 평균 및 p값의 재시각화 |
| acnh/*.json | https://github.com/alexislours/ACNHAPI 커밋 6df0d7318a97ab8d0e4a5646bff57180fde1eec5, CC BY 4.0 | 품목 변형과 기본 판매가 |
| turnips.csv, turnips.rda | https://github.com/svmiller/stevedata Miller 제공 RDA 및 첨부 CSV 변환본 | 가격 결측 제외, 완전 관측 주 |
| loans.csv | https://nookipedia.com/wiki/Home_loan 전사표 | 단계별 누적 벨 |
| ② 동물의 숲 글로벌 이용자 행동 데이터/data_640_validated.csv | Vuong et al. 2021, https://doi.org/10.1162/dint_a_00111 / https://doi.org/10.11922/sciencedb.j00104.00098 검증본 640명과 코드북에서 선택한 10문항 | 코드북과 대조하여 순위상관, 교차표 |
| reward/* | OpenNeuro ds004920 v1.1.3, https://doi.org/10.18112/openneuro.ds004920.v1.1.3, CC0 | 두 과제 이벤트 TSV, 참가자별 중앙값 |
| brain/zstat-data.csv | Smith et al. 2024, https://doi.org/10.1093/scan/nsae033 / https://github.com/DVS-Lab/istart-socdoors | 저자 공개 ROI 수치 대응 재분석 |
| brain/map_790566.nii.gz | https://neurovault.org/images/790566/ CC0 공개 역치 집단 지도. 로컬 ZIP에서만 제공하는 배경은 TemplateFlow MNI152NLin6Asym | 복셀·sform 좌표·절편 시각화, 원시 영상 적합 아님 |

Kim et al. 2012 https://doi.org/10.1098/rstb.2011.0292 는 문헌 근거. YouTube 지역 검색은 국적과 다름. 제공받은 자료의 공개 및 재배포 조건을 제출 전에 다시 확인해야 하며 개인 식별 및 API 키는 공유하지 않는다. `source_hashes.json` 및 snapshot.json은 첨부 자료의 기존 출처 기록이다. 신규 문헌 집계 CSV의 숫자는 출처에 표기된 값을 전사했으며 Nishimura 그림 1의 근삿값은 별도 열로만 사용한다.

## 현대사회 보완 (공개 집계 전사, 개인 원자료 아님)
- PISA 2018: https://www.oecd.org/content/dam/oecd/en/about/programmes/edu/pisa/publications/national-reports/pisa-2018/featured-country-specific-overviews/PISA2018_CN_KOR.pdf pp.7–9; 한국 6,650명(전체 조사), OECD 평균에 한국 포함.
- PISA 2022: https://www.oecd.org/en/publications/pisa-2022-results-volume-i-and-ii-country-notes_ed6fbcc5-en/korea_4e0cc43a-en.html; 별도 조사.
- Moon et al. (2018): https://doi.org/10.3389/fpsyg.2018.02262; 모집자와 미분류를 포함한 공개 인원수.
- 국가데이터처·교육부: https://mods.go.kr/board.es?act=view&bid=245&list_no=435485&mid=a10301010000 및 https://mods.go.kr/board.es?act=view&bid=245&list_no=443953&mid=a10301010000&tag=; 공개 사교육비 조사 집계.
- 문항별 원자료와 가중치 없음. 신규 비교는 기술통계, 인과 추정 아님.

## 제출본 재배포 범위

- ACNHAPI JSON은 [제공자 문서](https://github.com/alexislours/ACNHAPI)의 데이터 CC BY 4.0을 적용합니다. 출처 Alexis Lours / ACNHAPI, 커밋과 원본 SHA-256은 `data/raw/source_hashes.json`에 표기했습니다. JSON은 원본이며 PNG/JPG·음원 파일은 패키지에 포함하지 않았습니다. 소프트웨어 라이선스 사본은 `licenses/ACNHAPI-MIT.txt`입니다.
- Miller `stevedata`의 `turnips.rda`에서 변환한 시세 CSV를 포함합니다. [원 배포처 및 GPL-2 라이선스](https://cran.r-project.org/package=stevedata). 제공 시세와 규칙을 사용했으며, 개인별 매매 수익을 추정하지 않았습니다.
- Vuong 외 연구는 기존 공개 이차 자료입니다. [데이터 논문](https://doi.org/10.1162/dint_a_00111), [자료 저장소](https://doi.org/10.11922/sciencedb.j00104.00098). 공개 검증본, 코드북과 기존 선택 입력 간 열 대응은 `data/raw/survey/codebook.csv`에 기록했습니다. 두 판의 10문항을 같은 척도로 변환하면 640개 응답 행의 값과 중복 횟수가 일치합니다. 행 순서가 달라 같은 난수 시드로 재표집한 신뢰구간 끝값은 소폭 달라집니다. 게시 표와 그림은 검증본 순서로 다시 계산했습니다. 기본 실행은 검증본의 10개 문항을 읽고, 검증본이 없는 이전 자료 구성에서는 복원된 선택 입력을 사용합니다.
- OpenNeuro 선택 이벤트는 [ds004920 v1.1.3 데이터셋의 CC0 조건](https://github.com/OpenNeuroDatasets/ds004920/blob/1.1.3/dataset_description.json)을 적용합니다. 반응시간 계산에는 두 과제의 이벤트 TSV를 사용합니다. 저장소의 `data/participants.tsv`에는 59행이 있습니다. 추가 참가자 폴더 6개 중 5개에는 T1 구조영상 NIfTI가 있습니다. 해당 폴더의 기능영상 관련 JSON은 설정 정보이며 과제 BOLD 시계열 본체는 없습니다.
- Smith 외 ROI 표는 저자 [MIT 저장소](https://github.com/DVS-Lab/istart-socdoors)의 `code/zstat-data.csv`와 로컬 원본 ZIP에서 바이트 일치를 확인했습니다. 라이선스는 `licenses/DVS-Lab-MIT.txt`에서 확인할 수 있습니다.
- [NeuroVault 790566](https://identifiers.org/neurovault.image:790566)은 [공개 자료 CC0](https://neurovault.org/FAQ)입니다. [TemplateFlow 해부 배경](https://www.templateflow.org/templates/)은 해당 템플릿의 재배포 조건이 명확히 확인되지 않아 로컬용으로 두었습니다. 공개본은 같은 Z지도에서 배경 없이 그림을 생성합니다.
- 배포 ZIP에는 코드·데이터·표·그래프를 담습니다. 팀 보고서와 논문 PDF는 제외합니다. 기존 Git 트리에 있는 Kim 외 2012 논문은 DOI로도 열 수 있습니다. PISA 개인 응답과 WVS는 `DATA_REGISTRY.csv`의 출처를 통해 찾을 수 있습니다.

## 추가 자료와 분석 범위

- 61개국 미래 보상 심화 노트북은 `data/raw/society/기존 61개국 미래 보상 연구 원본.csv`의 13,667행을 읽습니다. 0~19 범위의 유효 점수는 13,633명입니다. [원 논문](https://doi.org/10.1038/s41562-022-01392-w)
- 옥스퍼드 자료의 `telem_data (since Sep 2020).txt`와 `formr.rds`는 세션 및 설문 보관 파일입니다. 세션 191,498행에서 고유 ID 3,669개를 확인했습니다. 미국 모집 표본에서 원 논문의 설문 전 2주 로그 보유자는 2,756명입니다. 두 기록 시각의 범위가 다르므로 접속 간격을 계산할 때 시각 정의와 관찰 종료일을 명시해야 합니다. 세션 표에는 무 거래·집 꾸미기·대출 상환 열이 없습니다. [원 자료](https://osf.io/cjd6z/)
- 팀이 확인한 유튜브 장면 10개는 원본 영상에서 읽은 행동·시각과 그 근거를 기록한 사례 자료입니다. CSV의 시각 링크에서 화면을 직접 확인할 수 있습니다. 익명 세션 자료와 영상 채널 사이에 공통 식별자는 없습니다.
