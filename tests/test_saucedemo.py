from playwright.sync_api import Page, expect
from pages.login_page import LoginPage


def test_login_success(page: Page):
    """정상 계정으로 로그인 시 상품 목록 페이지 이동 검증"""
    login_page = LoginPage(page)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator(".title")).to_have_text("Products")


def test_login_locked_out_user(page: Page):
    """잠금 계정 로그인 시 에러 메시지 노출 검증"""
    login_page = LoginPage(page)
    login_page.load()
    login_page.login("locked_out_user", "secret_sauce")

    expect(login_page.error_message).to_be_visible()
    assert "locked out" in login_page.get_error_text().lower()


def test_add_to_cart_and_checkout(page: Page):
    """로그인 -> 상품 장바구니 담기 -> 결제 완료 E2E 플로우 검증"""
    login_page = LoginPage(page)
    login_page.load()
    login_page.login("standard_user", "secret_sauce")

    # 장바구니에 첫 번째 상품 추가
    page.locator("[data-test='add-to-cart-sauce-labs-backpack']").click()
    expect(page.locator(".shopping_cart_badge")).to_have_text("1")

    # 장바구니 이동 및 체크아웃 진행
    page.locator(".shopping_cart_link").click()
    page.locator("[data-test='checkout']").click()
    page.locator("[data-test='firstName']").fill("Seongsu")
    page.locator("[data-test='lastName']").fill("Lim")
    page.locator("[data-test='postalCode']").fill("15588")
    page.locator("[data-test='continue']").click()
    page.locator("[data-test='finish']").click()

    expect(page.locator(".complete-header")).to_have_text("Thank you for your order!")
