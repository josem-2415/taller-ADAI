"""
Genera 16 archivos de prueba (4 pruebas x 4 instancias)

Formato de salida:
  K M Nmin Nmax
  id;nombre;experticia;opinion
  ...
  Nombre Tema
  Pregunta t.q;id1,id2,...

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
        f.write(f"{K} {M} {nmin} {nmax}\n")
        for i in range(1, P + 1):
            nom = f"{rng.choice(NOMBRES)} {rng.choice(APELLIDOS)}"
            # rango corto de valores [0, 10] => multiples empates (prueba desempates)
            f.write(f"{i};{nom};{rng.randint(0, 10)};{rng.randint(0, 10)}\n")
        k = 0
        for t in range(K):
            f.write(f"Tema {t + 1}\n")
            for q in range(M):
                n = tam[t][q]
                ids_preg = ",".join(map(str, ids[k:k + n]))
                f.write(f"Pregunta {t + 1}.{q + 1};{ids_preg}\n")
                k += n
    return P


if __name__ == "__main__":
    rng = random.Random(2026)
    for nombre, insts in PRUEBAS.items():
        for j, (K, M, a, b) in enumerate(insts, 1):
            p = f"{nombre}_inst{j}.txt"
            P = escribir(p, K, M, a, b, rng)
            print(f"{p}: K={K} M={M} Nmin={a} Nmax={b} -> {P} encuestados")