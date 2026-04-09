import numpy as np
import matplotlib.pyplot as plt
from problimite import problimite

L = 6
Ta = 20
T = 350
k = 1.2

a = 0
b = L
alpha = T
beta = Ta


A = np.array([[1, 1],[np.exp(k * L), np.exp(-k * L)]], dtype=float)

B = np.array([T - Ta, 0], dtype=float)

beta1, beta2 = np.linalg.solve(A, B)

def y_exacte(x):
    return Ta + beta1 * np.exp(k * x) + beta2 * np.exp(-k * x)

h_1 = 2
N_1 = int((b - a) / h_1 - 1)

x_1 = np.linspace(a, b, N_1 + 2)
Q_1 = np.ones(N_1) * k**2
R_1 = np.ones(N_1) * (-k**2 * Ta)

y_1 = problimite(N_1, Q_1, R_1, a, b, alpha, beta)


h_2 = 1
N_2 = int((b - a) / h_2 - 1)

x_2 = np.linspace(a, b, N_2 + 2)
Q_2 = np.ones(N_2) * k**2
R_2 = np.ones(N_2) * (-k**2 * Ta)

y_2 = problimite(N_2, Q_2, R_2, a, b, alpha, beta)


x_exact = np.linspace(a, b, 500)
y_ex = y_exacte(x_exact)


plt.figure(figsize=(8, 5))
plt.plot(x_1, y_1, 'o-', label='Approximation h = 2')
plt.plot(x_2, y_2, 's-', label='Approximation h = 1')
plt.plot(x_exact, y_ex, '-', label='Solution exacte')

plt.xlabel('x')
plt.ylabel('Température')
plt.title('Comparaison de la distribution stationnaire de la température')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.show()

print(f'beta1 = {beta1}, beta2 = {beta2}')

#2
h_values = np.array([L/3, L/6, L/100, L/10**3, L/10**4], dtype=float)
E_values = []

for h in h_values:
    N = int((b - a) / h - 1)

    x = np.linspace(a, b, N + 2)
    Q = np.ones(N) * k**2
    R = np.ones(N) * (-k**2 * Ta)

    y_num = problimite(N, Q, R, a, b, alpha, beta)
    y_ex_nodes = y_exacte(x)

    E = np.max(np.abs(y_num[1:-1] - y_ex_nodes[1:-1]))
    E_values.append(E)

E_values = np.array(E_values)

print("h =", h_values)
print("E(h) =", E_values)

plt.figure(figsize=(8, 5))
plt.loglog(h_values, E_values, 'o-', label='Erreur max E(h)')
plt.xlabel('h')
plt.ylabel('E(h)')
plt.title("Évolution de l'erreur maximale en fonction du pas h")
plt.grid(True, which='both')
plt.legend()
plt.tight_layout()
plt.show()
