# appium

- 진행 인원 : 1명
- 목적 : SauceDemo 모바일 앱(Android/iOS) 대상으로 POM(Page Object Model) 구조를 설계하고 자동화 테스트 시나리오 생성
- 테스트 대상 : SauceDemo App
- 언어 및 프레임워크 : Appium(Python)
- 인프라 및 AI : 추가 예정 (Generative AI(GPT Chat model), GitHub Actions, Slack Webhook)
- 결함 관리 : GitHub Issues

[진행 상황]
- Python 및 Appium 초기 환경 세팅 및 Git 연결
- 테스트 케이스, 페이지 클래스, 테스트 데이터 파일을 나누어 POM 구조로 설계
- 구현된 기능의 동작을 바탕으로 초기 Regression test에 적합한 케이스로 자동화 테스트 시나리오 생성
- Gen AI를 활용하여 GitHub Actions CI 기본 파이프라인 연동 및 Slack Webhook을 통한 테스트 결과 전송 (추가 예정)

[주요 파일 구조]
.
├── apps/           # Android / iOS 테스트 대상 앱
├── data/           # 테스트 데이터 관리
├── pages/          # Page Object 및 페이지별 UI 요소와 액션 관리
│   └── components/ # 여러 페이지에서 재사용하는 공통 UI 컴포넌트
├── tests/          # 테스트 시나리오 및 Fixture 관리
├── test_artifacts/ # 이미지 비교 테스트 실패 시 산출물 보관
└── .gitignore
