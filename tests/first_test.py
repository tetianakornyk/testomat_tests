from playwright.sync_api import Page, expect
from requests.packages import target


def test_login_with_invalid_creds(page: Page):
    open_home_page(page)

    expect(page.locator("[href*='sign_in'].login-item")).to_be_visible()
    # expect(page.get_by_text("Log in", exact=True)).to_be_visible()

    page.get_by_text("Log in", exact=True).click()
    # page.get_by_role("textbox", nsme="name@email.com")

    login_user(page, "tanya.kornik8808@gmail.com", "_!05061jfwkdn39591!_")

    expect(page.locator("#content-desktop").get_by_text("Invalid Email or password.")).to_be_visible()
    expect(page.locator("#content-desktop .common-flash-info")).to_have_text("Invalid Email or password.")


def test_search_project_in_company(page: Page):
    page.goto("https://app.testomat.io/users/sign_in")

    login_user(page, "tanya.kornik8808@gmail.com", "_!0506139591!_")

    target_project = "python manufacture"

    search_for_project(page, target_project)

    expect(page.get_by_role("heading", name=target_project)).to_be_visible()


def test_should_be_posibble_to_open_free_project(page: Page):
    page.goto("https://app.testomat.io/users/sign_in")
    login_user(page, "tanya.kornik8808@gmail.com", "_!0506139591!_")
    page.locator("#company_id").click()
    page.locator("#company_id").select_option("Free Projects")

    target_project = "python manufacture"
    search_for_project(page, target_project)
    expect(page.get_by_role("heading", name=target_project)).to_be_hidden()

    expect(page.get_by_text("You have not created any projects yet")).to_be_visible(timeout=10000)


def search_for_project(page, target_project):
    expect(page.get_by_role("searchbox", name="Search")).to_be_visible()
    page.locator("#content-desktop #search").fill(target_project)


def login_user(page: Page, email: str, password: str):
    page.locator("#content-desktop  #user_email").fill(email)
    page.locator("#content-desktop #user_password").fill(password)
    page.get_by_role("button", name="Sign In").click()



def open_home_page(page):
    page.goto("https://testomat.io/")
