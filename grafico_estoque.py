import matplotlib.pyplot as plt

produtos = ["Mouse", "Teclado", "Monitor", "Cadeira"]
quantidades = [3, 10, 1, 7]

plt.bar(produtos, quantidades)
plt.title("Níveis de Estoque")
plt.xlabel("Produtos")
plt.ylabel("Quantidade")
plt.savefig("grafico_estoque.png")
plt.show()
