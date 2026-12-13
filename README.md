# Computación y criptografía cuántica

Simulaciones numéricas de sistemas cuánticos abiertos, decoherencia y ruido en el protocolo BB84 mediante Python.

## Simulaciones

- `canales_cuanticos.py`: aplica los operadores de Kraus de los canales de despolarización, desfase y amortiguamiento de amplitud al estado inicial (√3 |0⟩ + |1⟩)/2. Calcula la coherencia relativa, la pureza, la fidelidad y la entropía de von Neumann para 101 valores de p entre 0 y 1.
- `simulacion_bb84.py`: simula estadísticamente las medidas de BB84 con interceptación y reenvío y ruido despolarizante independiente. Utiliza 100 000 transmisiones por configuración, 21 valores de cada parámetro (441 configuraciones) y semilla 42. Compara el QBER simulado con la predicción Q(p,f) = p/2 + (1−p)f/4 mediante la raíz del error cuadrático medio (RMSE). No simula explícitamente vectores de estado ni demuestra la seguridad general del protocolo.

## Ejecución

Con Python 3, desde la carpeta que contiene los archivos:

```bash
python -m pip install -r requirements.txt
python canales_cuanticos.py
python simulacion_bb84.py
```

Los programas generan `canales_cuanticos.png` y `mapa_qber.png`, respectivamente. Se incluyen las figuras generadas por las simulaciones. El segundo programa también imprime el RMSE y varios casos de comparación con la teoría.
