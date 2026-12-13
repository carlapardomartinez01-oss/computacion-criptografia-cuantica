import numpy as np
import matplotlib.pyplot as plt

rng = np.random.default_rng(42)
N = 100_000
valores = np.linspace(0, 1, 21)


def simular_bb84(p, f):
    # 0 = base Z, 1 = base X
    bits_A = rng.integers(0, 2, N)
    bases_A = rng.integers(0, 2, N)
    bases_B = rng.integers(0, 2, N)
    bases_E = rng.integers(0, 2, N)

    # Eve mide y reenvia una fraccion f de los qubits.
    interceptados = rng.random(N) < f
    bits_E = np.where(bases_E == bases_A, bits_A,
                      rng.integers(0, 2, N))
    bits = np.where(interceptados, bits_E, bits_A)
    bases = np.where(interceptados, bases_E, bases_A)

    # Medida de Bob: si cambia la base, resultado aleatorio.
    bits_B = np.where(bases_B == bases, bits,
                      rng.integers(0, 2, N))

    # Despolarizacion: con probabilidad p el estado es I/2.
    ruido = rng.random(N) < p
    bits_B[ruido] = rng.integers(0, 2, np.sum(ruido))

    # Filtrado de la clave y calculo del QBER.
    validos = bases_A == bases_B
    return np.mean(bits_A[validos] != bits_B[validos])


# Una fila por valor de p y una columna por valor de f.
Q = np.zeros((len(valores), len(valores)))
for i, p in enumerate(valores):
    for j, f in enumerate(valores):
        Q[i, j] = simular_bb84(p, f)

# Prediccion analitica (solo para comparar).
F, P = np.meshgrid(valores, valores)
Q_teorico = P/2 + (1-P)*F/4
rmse = np.sqrt(np.mean((Q-Q_teorico)**2))
print(f'Error RMS: {100*rmse:.3f} puntos porcentuales')
for i, j in [(0,0), (0,20), (4,0), (4,8), (20,20)]:
    print(f'p={valores[i]:.2f}, f={valores[j]:.2f}: '
          f'Q_sim={100*Q[i,j]:.3f}%, Q_teo={100*Q_teorico[i,j]:.3f}%')

# Mapa numerico y curvas de nivel teoricas.
plt.figure(figsize=(5.0, 3.8))
mapa = plt.contourf(100*F, 100*P, 100*Q,
                   levels=np.linspace(0, 50, 26),
                   cmap='viridis', extend='max')
plt.colorbar(mapa, label='QBER simulado (%)')
curvas = plt.contour(100*F, 100*P, 100*Q_teorico,
                     levels=[10, 20, 30, 40], colors='white',
                     linewidths=0.8)
plt.clabel(curvas, fmt='%d%%', fontsize=8)
plt.xlabel('Interceptación, f (%)')
plt.ylabel('Despolarización, p (%)')
plt.tight_layout()
plt.savefig('mapa_qber.png', dpi=300, bbox_inches='tight')
plt.show()
