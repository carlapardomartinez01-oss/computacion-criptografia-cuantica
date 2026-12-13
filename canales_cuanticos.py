import numpy as np
import matplotlib.pyplot as plt

# Estado inicial y matriz densidad
psi = np.array([np.sqrt(3)/2, 1/2])
rho0 = np.outer(psi, psi.conj())
I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.array([[1, 0], [0, -1]])

p_val = np.linspace(0, 1, 101)
nombres = ['Despolarización', 'Desfase', 'Amortiguamiento']
resultados = np.zeros((3, len(p_val), 4))

for i, p in enumerate(p_val):
    canales = [
        [np.sqrt(1-3*p/4)*I, np.sqrt(p/4)*X,
         np.sqrt(p/4)*Y, np.sqrt(p/4)*Z],
        [np.sqrt(1-p/2)*I, np.sqrt(p/2)*Z],
        [np.diag([1, np.sqrt(1-p)]),
         np.array([[0, np.sqrt(p)], [0, 0]])]
    ]

    for j, K in enumerate(canales):
        rho = sum(k @ rho0 @ k.conj().T for k in K)
        C = abs(rho[0, 1])/abs(rho0[0, 1])
        P = np.trace(rho @ rho).real
        F = (psi.conj() @ rho @ psi).real
        lam = np.linalg.eigvalsh(rho)
        lam = lam[lam > 1e-12]
        S = -np.sum(lam*np.log2(lam))
        resultados[j, i] = [C, P, F, S]

fig, ax = plt.subplots(2, 2, figsize=(7, 5.5))
titulos = ['Coherencia relativa', 'Pureza',
           'Fidelidad', 'Entropía (bits)']
for k, eje in enumerate(ax.flat):
    for j, nombre in enumerate(nombres):
        eje.plot(p_val, resultados[j, :, k],
                 label=nombre, linestyle=['-', '--', ':'][j])
    eje.set_xlabel('Parámetro de ruido, p')
    eje.set_ylabel(titulos[k])
    eje.grid(alpha=0.25)

fig.legend(*ax[0, 0].get_legend_handles_labels(),
           loc='upper center', ncol=3, fontsize=8)
fig.tight_layout(rect=[0, 0, 1, 0.93])
plt.savefig('canales_cuanticos.png', dpi=300, bbox_inches='tight')
plt.show()
