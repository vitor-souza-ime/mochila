import matplotlib.pyplot as plt

# Lista de itens: (nome, valor, peso)
itens = [
    ("Notebook", 3000, 3),
    ("Smartphone", 1500, 1),
    ("Tablet", 2000, 2),
    ("Câmera", 2500, 2),
    ("Fones", 500, 0.5),
    ("Relógio", 700, 0.3),
    ("Livro", 300, 0.8)
]

# Capacidade da mochila
capacidade = 5  # kg

# Número de itens
n = len(itens)

# Programação dinâmica
dp = [[0]*(int(capacidade*10)+1) for _ in range(n+1)]  # multiplicando por 10 para permitir decimais

# Preencher matriz
for i in range(1, n+1):
    nome, valor, peso = itens[i-1]
    peso_int = int(peso*10)
    for w in range(int(capacidade*10)+1):
        if peso_int <= w:
            dp[i][w] = max(valor + dp[i-1][w-peso_int], dp[i-1][w])
        else:
            dp[i][w] = dp[i-1][w]

# Reconstruir itens selecionados
w = int(capacidade*10)
selecionados = []
nao_selecionados = []
for i in range(n, 0, -1):
    peso_int = int(itens[i-1][2]*10)
    if dp[i][w] != dp[i-1][w]:
        selecionados.append(itens[i-1])
        w -= peso_int
    else:
        nao_selecionados.append(itens[i-1])

# Estatísticas
valor_total = sum(item[1] for item in selecionados)
peso_total = sum(item[2] for item in selecionados)
eficiencia = valor_total / peso_total

# Resultados
print("Itens selecionados:")
for item in selecionados:
    print(f"- {item[0]} (Valor: {item[1]}, Peso: {item[2]} kg)")
print(f"Valor total: {valor_total}")
print(f"Peso total: {peso_total} kg")
print(f"Eficiência (valor/peso): {eficiencia:.2f}")

print("\nItens não selecionados:")
for item in nao_selecionados:
    print(f"- {item[0]} (Valor: {item[1]}, Peso: {item[2]} kg)")

# Gráfico
plt.figure(figsize=(10,6))
# Itens selecionados em azul
plt.barh([item[0] for item in selecionados], [item[2] for item in selecionados],
         color='skyblue', edgecolor='black', label='Selecionados')
# Itens não selecionados em vermelho
plt.barh([item[0] for item in nao_selecionados], [item[2] for item in nao_selecionados],
         color='salmon', edgecolor='black', label='Não selecionados')

# Anotação de valores
for i, item in enumerate(selecionados + nao_selecionados):
    plt.text(item[2]+0.05, i, f"R${item[1]}", va='center')

plt.xlabel("Peso (kg)")
plt.title("Distribuição de itens na Mochila - Problema da Mochila 0-1")
plt.legend()
plt.show()
