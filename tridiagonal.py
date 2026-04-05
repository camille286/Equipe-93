import numpy as np

#1
def tridiagonal(n, D, I, S, b):

    D = np.array(D, dtype=float).copy()
    I = np.array(I, dtype=float).copy()
    S = np.array(S, dtype=float).copy()
    b = np.array(b, dtype=float).copy()

    y = np.zeros(n)
    x = np.zeros(n)

    #2
    y[0] = b[0] / D[0]

    #3
    for i in range(1, n):
        S[i-1] = S[i-1] / D[i-1]
        D[i] = D[i] - I[i-1] * S[i-1]
        y[i] = (b[i] - I[i-1] * y[i-1]) / D[i]

    #4
    x[n-1] = y[n-1]

    #5
    for i in range(n-2, -1, -1):
        x[i] = y[i] - S[i] * x[i+1]

    return x
