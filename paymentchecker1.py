PRODUTO_BASE = "Curso em Vídeo - Python para Iniciantes"
VALOR_BASE = 150.0


FORMAS_PAGAMENTO = {
    "1": {
        "descricao": "Dinheiro",
        "desconto": 10,
        "juros": 0
    },
    "2": {
        "descricao": "Cheque",
        "desconto": 10,
        "juros": 0
    },
    "3": {
        "descricao": "Pix",
        "desconto": 15,
        "juros": 0
    },
    "4": {
        "descricao": "Cartão à vista",
        "desconto": 5,
        "juros": 0
    },
    "5": {
        "descricao": "Cartão 2x",
        "desconto": 0,
        "juros": 0
    },
    "6": {
        "descricao": "Cartão 3x",
        "desconto": 0,
        "juros": 20
    }
}


def calcular_valor(valor_base, desconto=0, juros=0):
    valor = valor_base

    if desconto > 0:
        valor -= valor * desconto / 100

    if juros > 0:
        valor += valor * juros / 100

    return round(valor, 2)


def confirmar_compra(produto, valor, forma_pagamento):
    while True:
        resposta = input(
            f"\nProduto: {produto}"
            f"\nValor final: R${valor:.2f}"
            f"\nForma de pagamento: {forma_pagamento}"
            f"\nConfirmar compra? (sim/não): "
        ).strip().lower()

        if resposta in ("sim", "s"):
            print("\n✅ Compra concluída com sucesso!")
            return True
        elif resposta in ("nao", "não", "n"):
            print("\n🔄 Compra cancelada. Voltando ao menu.\n")
            return False
        else:
            print("⚠️ Responda apenas com sim ou não.")


def mostrar_menu():
    print("\nEscolha a forma de pagamento:\n")
    for codigo, dados in FORMAS_PAGAMENTO.items():
        print(f"{codigo} - {dados['descricao']}")
    print()


while True:
    mostrar_menu()
    escolha = input("Digite a opção desejada: ").strip()

    if escolha not in FORMAS_PAGAMENTO:
        print("\n❌ Opção inválida. Tente novamente.")
        continue

    forma = FORMAS_PAGAMENTO[escolha]

    valor_final = calcular_valor(
        VALOR_BASE,
        desconto=forma["desconto"],
        juros=forma["juros"]
    )

    if confirmar_compra(PRODUTO_BASE, valor_final, forma["descricao"]):
        break