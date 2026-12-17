"""
Mide tiempos de ejecucion de solucion1.py y solucion2.py sobre ejemplo_enunciado.txt
guarda tiempos_ejecucion.csv y genera las graficas.

Uso:  python3 medir.py
"""
import contextlib
import csv
import glob
import io
import os
import sys
import time
import matplotlib.pyplot as plt

import solucion1 as s1
import solucion2 as s2


def contar_encuestados(ruta):
    with open(ruta, "r", encoding="utf-8") as f:
        lineas = [l.strip() for l in f if l.strip()]
    K, M, _, _ = map(int, lineas[0].split())
    return len(lineas) - 1 - K * (1 + M)


def medir_y_capturar(modulo, nombre_funcion, ruta, reps):
    tiempos = []
    salida = ""
    for r in range(reps):
        temas, encuestados = modulo.leer_archivo(ruta)
        inicio = time.perf_counter()
        temas_ord, enc_ord = getattr(modulo, nombre_funcion)(temas, encuestados)
        fin = time.perf_counter()
        tiempos.append((fin - inicio) * 1000.0)  # milisegundos
        if r == 0:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                modulo.imprimir_resultados(temas_ord, enc_ord)
            salida = "\n".join(l.rstrip() for l in buf.getvalue().splitlines() if l.strip())
    return sum(tiempos) / len(tiempos), salida


def generar_graficas(resultados):
    P_vals = [r["P"] for r in resultados]
    t1_vals = [r["sol1_ms"] for r in resultados]
    t2_vals = [r["sol2_ms"] for r in resultados]

    # Grafica 1: Escala lineal
    plt.figure(figsize=(9.5, 5.5))
    plt.plot(P_vals, t1_vals, marker="o", linewidth=2.2, color="#1f77b4", label="Solución 1 (Arreglo estático + Merge Sort)")
    plt.plot(P_vals, t2_vals, marker="s", linewidth=2.2, color="#d62728", label="Solución 2 (Lista Enlazada + Árbol AVL)")
    plt.title("Tamaño de entrada (P) vs. Tiempo de ejecución (escala lineal)", fontsize=13, fontweight="bold")
    plt.xlabel("Número de encuestados (P)", fontsize=11)
    plt.ylabel("Tiempo de ejecución (ms)", fontsize=11)
    plt.grid(True, linestyle="--", alpha=0.5)
    plt.legend()
    plt.tight_layout()
    plt.savefig("grafica_tamano_vs_tiempo.png", dpi=220)
    plt.close()

    # Grafica 2: Escala log-log
    plt.figure(figsize=(9.5, 5.5))
    plt.loglog(P_vals, t1_vals, marker="o", linewidth=2.2, color="#1f77b4", label="Solución 1 (Arreglo estático + Merge Sort)")
    plt.loglog(P_vals, t2_vals, marker="s", linewidth=2.2, color="#d62728", label="Solución 2 (Lista Enlazada + Árbol AVL)")
    plt.title("Tamaño de entrada (P) vs. Tiempo de ejecución (escala log-log)", fontsize=13, fontweight="bold")
    plt.xlabel("Número de encuestados P (escala log)", fontsize=11)
    plt.ylabel("Tiempo de ejecución ms (escala log)", fontsize=11)
    plt.grid(True, which="both", linestyle="--", alpha=0.4)
    plt.legend()
    plt.tight_layout()
    plt.savefig("grafica_log_log.png", dpi=220)
    plt.close()


def main():
    archivos = []
    if os.path.exists("entrada.txt"):
        archivos.append("entrada.txt")
    archivos.extend(sorted(glob.glob("P*_*.txt")))

    if not archivos:
        print("No se encontraron archivos de prueba en esta carpeta. Ejecuta primero: python3 preubas.py")
        sys.exit(1)

    resultados = []
    for ruta in archivos:
        nombre = os.path.basename(ruta)
        P = contar_encuestados(ruta)
        reps = 3 if P <= 10000 else 1
        print(f"Evaluando {nombre} (P={P}, reps={reps})...")

        t1_ms, out1 = medir_y_capturar(s1, "ejecutar_solucion_1", ruta, reps)
        t2_ms, out2 = medir_y_capturar(s2, "ejecutar_solucion_2", ruta, reps)
        coinciden = (out1 == out2)
        ratio = (t2_ms / t1_ms) if t1_ms > 0 else 0.0
        print(f"  S1={t1_ms:.2f} ms | S2={t2_ms:.2f} ms | S2/S1={ratio:.2f} | match={coinciden}")

        resultados.append({
            "archivo": nombre,
            "P": P,
            "sol1_ms": t1_ms,
            "sol2_ms": t2_ms,
            "ratio_s2_s1": ratio,
            "coinciden": coinciden,
        })

    resultados.sort(key=lambda r: r["P"])
    with open("tiempos_ejecucion.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["archivo", "P", "sol1_ms", "sol2_ms", "ratio_s2_s1", "coinciden"])
        w.writeheader()
        w.writerows(resultados)

    generar_graficas(resultados)
    print("\nListo: tiempos_ejecucion.csv, grafica_tamano_vs_tiempo.png y grafica_log_log.png generados.")


if __name__ == "__main__":
    main()