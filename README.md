# QA Playwright E2E Test Automation

글로벌 테스트용 이커머스 사이트([SauceDemo](https://www.saucedemo.com/))를 대상으로 **Python + pytest + Playwright** 기반의 웹 UI E2E 테스트 자동화 및 **GitHub Actions CI 파이프라인**을 구축한 포트폴리오입니다.

## 🛠 Tech Stack
- **Language:** Python 3.11
- **Framework:** pytest, pytest-playwright
- **Design Pattern:** Page Object Model (POM)
- **CI/CD:** GitHub Actions

## 📂 Project Structure
```text
qa-playwright-e2e/
├── pages/
│   └── login_page.py          # 로그인 페이지 로케이터 및 액션 캡슐화 (POM)
├── tests/
│   └── test_saucedemo.py      # 로그인/잠금계정/장바구니/결제 E2E 시나리오
├── .github/workflows/
│   └── playwright.yml         # Push/PR 시 자동 테스트 실행 및 실패 스크린샷 저장
├── requirements.txt
└── README.md
