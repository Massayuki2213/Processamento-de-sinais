import numpy as np
import matplotlib.pyplot as plt

# Dados
x = np.linspace(0, 10, 100)
y = np.sin(x)

# Criar gráfico
plt.plot(x, y, label="Seno", color='blue')
plt.title("Gráfico de Seno")
plt.xlabel("Eixo X")
plt.ylabel("Eixo Y")
plt.legend()
plt.grid(True)

# Mostrar gráfico
plt.show()
