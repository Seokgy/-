# 데이터 출처와 관측 단위

| 입력 파일 | 출처 / 유형 | 분석 |
|---|---|---|
| published/nishimura_country.csv | Nishimura 2023, https://doi.org/10.57518/digrajproc.13.0_70, 표 3·4 정확한 값 / 그림 1의 평균은 눈금 판독 근사 | 국가별 표본 및 집계 비교. CC BY 4.0, 원응답 아님 |
| published/esa_korea_global.csv | ESA/AudienceNet 2025, Power of Play, pp.48–49, https://www.theesa.com/wp-content/uploads/2025/09/PoP-2025-v10-web-spreads.pdf | 공개 집계율의 한국-전체 차이, 전체에 한국 포함 |
| country_discount.csv | Ruggeri et al. 2022, https://doi.org/10.1038/s41562-022-01392-w / https://osf.io/download/bu6fd/ | 첨부 61개국 집계표 가중 재계산, 13,633과 논문 N=13,629 차이 미해결, 원응답 미포함 |
| published/kang_vmpfc.csv | Kang et al. 2013 Results, Fig.4, https://doi.org/10.1523/JNEUROSCI.5084-12.2013 | 공개 평균 및 p값의 재시각화 |
| acnh/*.json | https://github.com/alexislours/ACNHAPI 커밋 6df0d7318a97ab8d0e4a5646bff57180fde1eec5, CC BY 4.0 | 품목 변형과 기본 판매가 |
| turnips.csv, turnips.rda | https://github.com/svmiller/stevedata Miller 제공 RDA 및 첨부 CSV 변환본 | 가격 결측 제외, 완전 관측 주 |
| loans.csv | https://nookipedia.com/wiki/Home_loan 전사표 | 단계별 누적 벨 |
| survey/vuong_selected_source.csv | Vuong et al. 2021, https://doi.org/10.1162/dint_a_00111 / https://osf.io/download/7bysh/ 선택 원응답 10개 열, CC BY 4.0 | 코드북과 대조하여 순위상관, 교차표 |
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
- Vuong 외 연구는 기존 공개 이차 자료입니다. [데이터 논문](https://doi.org/10.1162/dint_a_00111), [자료 저장소](https://doi.org/10.11922/sciencedb.j00104.00098). 공개본에는 집계 수치, 그래프와 문항 대응표를 담았습니다. 보고서에 사용한 선택 응답 열은 로컬 ZIP에서 복원할 수 있습니다.
- OpenNeuro 선택 이벤트는 [ds004920 v1.1.3 데이터셋의 CC0 조건](https://github.com/OpenNeuroDatasets/ds004920/blob/1.1.3/dataset_description.json)을 적용합니다. 연구용 이벤트 파일만 포함했습니다. 참가자 인구통계 파일, 원시 MRI 및 별도 참가자 분석 CSV는 포함하지 않았습니다.
- Smith 외 ROI 표는 저자 [MIT 저장소](https://github.com/DVS-Lab/istart-socdoors)의 `code/zstat-data.csv`와 로컬 원본 ZIP에서 바이트 일치를 확인했습니다. 라이선스는 `licenses/DVS-Lab-MIT.txt`에서 확인할 수 있습니다.
- [NeuroVault 790566](https://identifiers.org/neurovault.image:790566)은 [공개 자료 CC0](https://neurovault.org/FAQ)입니다. [TemplateFlow 해부 배경](https://www.templateflow.org/templates/)은 해당 템플릿의 재배포 조건이 명확히 확인되지 않아 로컬용으로 두었습니다. 공개본은 같은 Z지도에서 배경 없이 그림을 생성합니다.
- 제3자 보고서·논문 PDF, 유튜브의 제목·댓글 원문, API 키, 원시 뇌 촬영 파일은 공개 ZIP에 들어 있지 않습니다. PISA 개인 응답과 WVS는 `DATA_REGISTRY.csv`의 출처를 통해 찾을 수 있습니다.
