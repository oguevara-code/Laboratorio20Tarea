ingreso_mensual = float(input("Ingrese ingreso mensual: "))

ingreso_anual = ingreso_mensual * 12 * 2
print(f"\nIngreso anual: {ingreso_anual}\n")

impuesto_total = 0

# ----- TRAMO 1 -----
if ingreso_anual > 20000:
    tramo1 = 20000
else:
    tramo1 = ingreso_anual

impuesto1 = tramo1 * 0
impuesto_total += impuesto1
print(f"Tramo [0 - 20000]: {tramo1} * 0% = {impuesto1}")

# ----- TRAMO 2 -----
if ingreso_anual > 20000:
    if ingreso_anual > 50000:
        tramo2 = 50000 - 20000
    else:
        tramo2 = ingreso_anual - 20000
else:
    tramo2 = 0

impuesto2 = tramo2 * 0.10
impuesto_total += impuesto2
print(f"Tramo (20000 - 50000]: {tramo2} * 10% = {impuesto2}")

# ----- TRAMO 3 -----
if ingreso_anual > 50000:
    if ingreso_anual > 100000:
        tramo3 = 100000 - 50000
    else:
        tramo3 = ingreso_anual - 50000
else:
    tramo3 = 0

impuesto3 = tramo3 * 0.20
impuesto_total += impuesto3
print(f"Tramo (50000 - 100000]: {tramo3} * 20% = {impuesto3}")

# ----- TRAMO 4 -----
if ingreso_anual > 100000:
    tramo4 = ingreso_anual - 100000
else:
    tramo4 = 0

impuesto4 = tramo4 * 0.30
impuesto_total += impuesto4
print(f"Tramo >100000: {tramo4} * 30% = {impuesto4}")

# ----- RESULTADOS FINALES -----
print("\nTotal impuesto:", impuesto_total)

tasa_efectiva = (impuesto_total / ingreso_anual) * 100
print(f"Tasa efectiva real: {tasa_efectiva:.2f}%")