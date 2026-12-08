# Apresentação
print()
print("Programa para calcular o valor final de uma compra")
print()

# Entrada de dados
valor = float(input("Informe o valor da compra: "))
print()
print("Para à vista em dinheiro ou PIX, digite 1, para à vista no cartão, digite 2, para pagamento parcelado em até 3 vezes, digite 3 e para pagamento parcelado em 4 vezes ou mais, digite 4.")
pagamento = float(input("Informe a forma de pagamento: "))
print()

# Processamento
if pagamento == 1:
    valor_final = valor * 0.90
    print(f"O valor final da compra é R$ {valor_final:.2f}")
elif pagamento == 2:
    valor_final = valor * 0.95
    print(f"O valor final da compra é R$ {valor_final:.2f}")
elif pagamento == 3:
    valor_final = valor * 1
    print(f"O valor final da compra é R$ {valor_final:.2f}")
elif pagamento == 4:
    valor_final = valor * 1.15
    print(f"O valor final da compra é R$ {valor_final:.2f}")
else:
    print("Forma de pagamento inválida.")

# Saída de dados
print(f"O valor final da compra é R$ {valor_final:.2f}")
print()