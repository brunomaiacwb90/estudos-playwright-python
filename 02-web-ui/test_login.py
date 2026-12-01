from playwright.sync_api import Page, expect

def test_login_com_sucesso(page: Page):
    # Dado que acesso a pagina de login SauceDemo
    page.goto("https://www.saucedemo.com/")

    # Quando preencho o usuário e a senha válidos e clico em login
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button",  name="Login").click()

    # Então sou redirecionado para o cátalogo de produtos
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
