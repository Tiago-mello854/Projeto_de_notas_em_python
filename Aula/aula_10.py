def soma(num1, num2):
    total = num1 + num2
    totaltotal = total + num2
    print("função sobre camada")
    print(totaltotal)
    return total
totaltotal= 0
totaltotal = soma(2, 3) * 3.14
print(totaltotal)

def calcular_desconto(preco, pct):
    return preco * (pct / 100)
def calcular_preco_final(preco, pct):
    return preco - calcular_desconto(preco, pct)
def processar_encomenda(items, socio=False):
    subtotal = sum(...)
    pct = 20 if socio else 10
    return calcular_preco_final(subtotal, pct)