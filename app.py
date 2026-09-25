# Calculadora de consumo elétrico

#Solicitar os dados do aparelho
aparelho = input("Digite o nome do aparelho: ")
potencia = float(input("Digite a potência do aparelho em watts (w): "))
horas_dia = float(input("Digite o tempo médio de uso diário em horas: "))

#Calcular o consumo mensal
consumo_mensal = (potencia * horas_dia * 30) / 1000

#Exibe o Resultado
print()
print("aparelho:",aparelho)
print(f"Consumo estimado: {consumo_mensal:.2f}kwh/mês")