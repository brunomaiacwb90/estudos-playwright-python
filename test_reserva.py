from playwright.sync_api import Playwright, expect

def test_requisicao_veiculo_sem_cor_modelo (page:Page):
    # Dado que tenho uma requisição de compra de veículo preenchida apenas com o ano sem informar cor e modelo
    page.goto("https://sistema-exemplo.com/requisições")
    page.get_by_label("Ano").fill("2024")

    # Quando enviar a solicitação
    page.get_by_role("button", name="Enviar solicitação").click()

    # Então o sistema retorna a mensagem informando que cor e modelo são obrigatórios
    expect(page.get_by_text("Cor e modelo são obrigatórios")).to_be_visible()