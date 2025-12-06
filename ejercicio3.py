while True:
    try:
        N = int(input("Ingrese un número N (>= 3): "))
        if N >= 3:
            break
        else:
            print("Debe ser un número mayor o igual a 3.")
    except ValueError:
        print("Entrada no válida. Debe ser un número entero.")

# Crear matriz NxN llena de ceros
matriz = [[0] * N for _ in range(N)]

direcciones = [(0,1), (1,0), (0,-1), (-1,0)]
dir_actual = 0

fila, col = 0, 0  # posición inicial
for num in range(1, N*N + 1):
    matriz[fila][col] = num

    # Calcular la siguiente posición
    df, dc = direcciones[dir_actual]
    nf, nc = fila + df, col + dc

    # Si la siguiente posición es inválida o ya está ocupada, cambiar de dirección
    if not (0 <= nf < N and 0 <= nc < N and matriz[nf][nc] == 0):
        dir_actual = (dir_actual + 1) % 4  # cambiar dirección
        df, dc = direcciones[dir_actual]
        nf, nc = fila + df, col + dc

    # Actualizar posición
    fila, col = nf, nc

for fila in matriz:
    print(*fila)