Você tem dados de 3 escolas que enviaram alunos para um concurso de dança. A cada mês, o número de alunos inscritos muda.

Exemplo dos dados:

Eixos X = Meses: Janeiro, Fevereiro, Março, Abril, Maio.

Eixo Y = Número de alunos inscritos.

Três escolas: Escola A, Escola B, Escola C.

import matplotlib.pyplot as plt
import numpy as np

plt.style.use('_mpl-gallery')  # mantém o estilo

# Dados
meses = ['Jan', 'Fev', 'Mar', 'Abr', 'Mai']
x = np.arange(len(meses))  # transforma os meses em valores numéricos: [0, 1, 2, 3, 4]

# Número de alunos inscritos por escola
escola_a = [5, 8, 10, 7, 6]
escola_b = [3, 4, 5, 4, 3]
escola_c = [2, 3, 2, 3, 5]

# Junta os dados em uma matriz para o gráfico
y = np.vstack([escola_a, escola_b, escola_c])


fig, ax = plt.subplots()

ax.stackplot(x, y, labels=['Escola A', 'Escola B', 'Escola C'])

# Configurações dos eixos
ax.set(
    xlim=(0, 4),
    xticks=x,
    xticklabels=meses,  # nomes dos meses no eixo x
    ylim=(0, 25),
    yticks=np.arange(0, 26, 5)
)

# Legenda
ax.legend(loc='upper left')

# Exibe o gráfico
plt.title('Inscrições no Concurso de Dança por Escola')
plt.show()

