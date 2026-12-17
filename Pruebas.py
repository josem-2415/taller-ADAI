"""
Se generan 16 archivos de prueba (4 pruebas x 4 instancias)
y el ejemplo del enunciado.

Uso:  python generador.py
"""

import os
import random

NOMBRES = ["Sofia", "Alejandro", "Valentina", "Juan", "Martina", "Sebastian",
           "Camila", "Mateo", "Isabella", "Daniel", "Luciana", "Lucas"]
APELLIDOS = ["Garcia", "Torres", "Rodriguez", "Lopez", "Martinez", "Perez",
             "Fernandez", "Gonzalez", "Diaz", "Ruiz", "Sanchez", "Vasquez"]

# (nombre prueba, [(K, M, Nmin, Nmax), x4 instancias])
PRUEBAS = {
    "P1_pequena":  [(2, 2, 2, 4), (2, 3, 2, 5), (3, 3, 2, 6), (3, 4, 3, 8)],
    "P2_mediana":  [(5, 5, 5, 15), (5, 10, 5, 20), (10, 10, 5, 20), (10, 15, 10, 30)],
    "P3_grande":   [(10, 20, 10, 40), (20, 20, 10, 50), (20, 40, 10, 60), (30, 50, 10, 60)],
    "P4_enorme":   [(30, 60, 20, 80), (40, 80, 20, 100), (50, 100, 20, 100), (60, 120, 30, 120)],
}


def escribir(path, K, M, nmin, nmax, rng):
    tam = [[rng.randint(nmin, nmax) for _ in range(M)] for _ in range(K)]
    P = sum(map(sum, tam))
    ids = list(range(1, P + 1))
    rng.shuffle(ids)
    with open(path, "w", encoding="utf-8") as f:
        f.write(f"{K} {M} {nmin} {nmax}\n{P}\n")
        for i in range(1, P + 1):
            nom = f"{rng.choice(NOMBRES)} {rng.choice(APELLIDOS)}"
            # rango corto de valores => muchos empates (prueba desempates)
            f.write(f"{i};{nom};{rng.randint(0, 10)};{rng.randint(0, 10)}\n")
        k = 0
        for t in range(K):
            f.write(f"TEMA;Tema {t + 1}\n")
            for q in range(M):
                n = tam[t][q]
                f.write(" ".join(map(str, ids[k:k + n])) + "\n")
                k += n
    return P


EJEMPLO = """2 2 2 4
12
1;Sofia Garcia;1;6
2;Alejandro Torres;7;10
3;Valentina Rodriguez;9;0
4;Juan Lopez;10;1
5;Martina Martinez;7;0
6;Sebastian Perez;8;9
7;Camila Fernandez;2;7
8;Mateo Gonzalez;4;7
9;Isabella Diaz;7;5
10;Daniel Ruiz;2;9
11;Luciana Sanchez;1;7
12;Lucas Vasquez;6;8
TEMA;Tema 1
10 2
1 9 12 6
TEMA;Tema 2
11 8 7
3 4 5
"""

if __name__ == "__main__":
    os.makedirs("pruebas", exist_ok=True)
    with open("pruebas/ejemplo_enunciado.txt", "w", encoding="utf-8") as f:
        f.write(EJEMPLO)
    rng = random.Random(2026)
    for nombre, insts in PRUEBAS.items():
        for j, (K, M, a, b) in enumerate(insts, 1):
            p = f"pruebas/{nombre}_inst{j}.txt"
            P = escribir(p, K, M, a, b, rng)
            print(f"{p}: K={K} M={M} Nmin={a} Nmax={b} -> {P} encuestados")