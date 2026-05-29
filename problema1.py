import random
import sys
sys.setrecursionlimit(10000)

def Llenar_fila(Fila, Inicio, Fin):
    if Inicio == Fin:
        Fila[Inicio] = random.randint(99, 999)
        return
    Mid = (Inicio + Fin) // 2
    Llenar_fila(Fila, Inicio, Mid)
    Llenar_fila(Fila, Mid + 1, Fin)

def Llenar_matriz(Matriz, Inicio, Fin, n):
    if Inicio == Fin:
        Llenar_fila(Matriz[Inicio], 0, n - 1)
        return
    Mid = (Inicio + Fin) // 2
    Llenar_matriz(Matriz, Inicio, Mid, n)
    Llenar_matriz(Matriz, Mid + 1, Fin, n)

def Contar_en_fila(Fila, Inicio, Fin):
    if Inicio == Fin:
        return 1 if (Fila[Inicio] % 5 == 0 or Fila[Inicio] % 7 == 0) else 0
    Mid = (Inicio + Fin) // 2
    return Contar_en_fila(Fila, Inicio, Mid) + Contar_en_fila(Fila, Mid + 1, Fin)

def Contar_múltiplos(Matriz, Inicio, Fin, n):
    if Inicio == Fin:
        return Contar_en_fila(Matriz[Inicio], 0, n - 1)
    Mid = (Inicio + Fin) // 2
    return (Contar_múltiplos(Matriz, Inicio, Mid, n) +
            Contar_múltiplos(Matriz, Mid + 1, Fin, n))

def Mostrar_matriz(Matriz, n):
    Ancho = 5
    sep = "+" + ("-" * Ancho + "+") * n
    print(sep)
    for fila in Matriz:
        print("|" + "|".join(str(v).center(Ancho) for v in fila) + "|")
        print(sep)

def main():
    while True:
        try:
            n = int(input("Ingrese el número de elementos por lado (N x N): "))
            if n >= 1:
                break
            print("Debe ser un entero positivo.")
        except ValueError:
            print("Ingrese un número entero válido.")

    Matriz = [[0] * n for _ in range(n)]

    Llenar_matriz(Matriz, 0, n - 1, n)

    print(f"\nMatriz {n}x{n} generada:\n")
    Mostrar_matriz(Matriz, n)

    Cantidad = Contar_múltiplos(Matriz, 0, n - 1, n)
    Total = n * n
    print(f"\nCantidad de números múltiplos de 5 o 7: {Cantidad} / {Total}")
    print(f"Porcentaje: {Cantidad / Total * 100:.2f}%")

if __name__ == "__main__":
    main()