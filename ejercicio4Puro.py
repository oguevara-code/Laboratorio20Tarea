import math

def normalizar(lista, modo):
    
    if modo not in ("minmax", "zscore", "unit"):
        raise ValueError("Modo no válido. Use: 'minmax', 'zscore' o 'unit'.")

    # Copia para no modificar la original
    datos = lista[:]

    if modo == "minmax":
        minimo = min(datos)
        maximo = max(datos)
        rango = maximo - minimo

        if rango == 0:
            raise ZeroDivisionError("No se puede aplicar minmax: max = min.")

        return [(x - minimo) / rango for x in datos]

    elif modo == "zscore":
        media = sum(datos) / len(datos)
        # desviación estándar poblacional
        var = sum((x - media)**2 for x in datos) / len(datos)
        desv = math.sqrt(var)

        if desv == 0:
            raise ZeroDivisionError("La desviación estándar es cero.")

        return [(x - media) / desv for x in datos]

    elif modo == "unit":
        # norma del vector
        norma = math.sqrt(sum(x*x for x in datos))

        if norma == 0:
            raise ZeroDivisionError("La norma del vector es cero.")

        return [x / norma for x in datos]


valores = [10, 20, 30]

print(normalizar(valores, "minmax"))
print(normalizar(valores, "zscore"))
print(normalizar(valores, "unit"))
print("Original:", valores)