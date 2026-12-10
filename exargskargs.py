
def somar_precos(*qtdPrecos):
    soma = 0

    for n in qtdPrecos:
        soma += n

    return soma


def exibir_detalhes(**data):
    for key, value in data.items():
        print(f"{key}: {value}")


# Programa principal
total = somar_precos(15.50, 8.90, 6.75)

print(f"Total: R$ {total:.2f}")

exibir_detalhes(
    cliente="Ana",
    pagamento="Pix",
    entrega="Retirada"
)
