import numpy as np

def normalizar_np(lista, modo):
    if modo not in ("minmax", "zscore", "unit"):
        raise ValueError("Modo no válido.")

    v = np.array(lista, dtype=float)

    if modo == "minmax":
        minimo = v.min()
        maximo = v.max()
        rango = maximo - minimo

        if rango == 0:
            raise ZeroDivisionError("max = min.")

        return ((v - minimo) / rango).tolist()

    elif modo == "zscore":
        media = v.mean()
        desv = v.std()   # desviación estándar poblacional

        if desv == 0:
            raise ZeroDivisionError("La desviación estándar es cero.")

        return ((v - media) / desv).tolist()

    elif modo == "unit":
        norma = np.linalg.norm(v)

        if norma == 0:
            raise ZeroDivisionError("La norma es cero.")

        return (v / norma).tolist()

valores = [10, 20, 30]

print(normalizar_np(valores, "minmax"))
print(normalizar_np(valores, "zscore"))
print(normalizar_np(valores, "unit"))
print("Original:", valores)