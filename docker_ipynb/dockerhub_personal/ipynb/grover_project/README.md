# Grover Project

Progetto iniziale sull'algoritmo di Grover basato sui notebook presenti in questa cartella.

## Contenuto

- `grover.py`: costruzione riutilizzabile di oracolo, diffusore e circuito completo.
- `grover_demo.ipynb`: esempio interattivo con 3 qubit e stato cercato `101`.
- `test_grover.py`: verifica automatica del risultato.

## Esecuzione

Aprire `grover_demo.ipynb` da Jupyter su http://localhost:8084/tree.

Da terminale nel contenitore:

```bash
cd /app/ipynb/archive/grover_project
python test_grover.py
```
