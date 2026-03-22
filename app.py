# Programa de cálculo de média de notas
# Autor: Rodrigo
# Entrada
nome = input("Digite seu produto: ")
potencia = float(input("Digite a potência em (W): "))
horasDia = float(input("Digite o tempo médio de uso diário em (horas): "))
# Processamento
consumoMensal = (potencia * horasDia * 30) / 1000
# Saída
print("-"*30)
print(f"\nProduto: {nome}")
print(f"ConsumoMensal: {consumoMensal:.2f}kWh")
print("-"*30)
