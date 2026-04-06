import numpy as np
from tridiagonal import tridiagonal

def problimite(N, Q, R, a, b, alpha, beta):

    Q = np.array(Q, dtype=float)
    R = np.array(R, dtype=float)

    h = (b - a) / (N + 1)

    D = -2.0 - Q * h**2
    I = np.ones(N - 1)
    S = np.ones(N - 1)

    B = R * h**2
    B[0] = B[0] - alpha
    B[-1] = B[-1] - beta

    y_interieur = tridiagonal(N, D, I, S, B)

    y = np.zeros(N + 2)
    y[0] = alpha
    y[-1] = beta
    y[1:-1] = y_interieur

    return y
