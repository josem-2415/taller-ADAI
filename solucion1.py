import ctypes
import time

# =====================================================================
# ESTRUCTURA DE DATOS PROPIA: ARREGLO ESTÁTICO (Sin usar list/dict)
# =====================================================================
class Arreglo:
    def __init__(self, capacidad):
        self.capacidad = capacidad
        self.tamano = 0
        # Reserva memoria contigua de objetos Python (arreglo estático real)
        self.datos = (capacidad * ctypes.py_object)()

    def agregar(self, elemento):
        if self.tamano < self.capacidad:
            self.datos[self.tamano] = elemento
            self.tamano += 1

    def obtener(self, indice):
        if 0 <= indice < self.tamano:
            return self.datos[indice]
        raise IndexError("Índice fuera de rango")

    def asignar(self, indice, elemento):
        if 0 <= indice < self.tamano:
            self.datos[indice] = elemento
        else:
            raise IndexError("Índice fuera de rango")

    def __len__(self):
        return self.tamano


# =====================================================================
# MODELOS DE DATOS DE LA ENCUESTA
# =====================================================================
class Encuestado:
    def __init__(self, id_enc, nombre, experticia, opinion):
        self.id = id_enc
        self.nombre = nombre
        self.experticia = experticia
        self.opinion = opinion


class Pregunta:
    def __init__(self, nombre, capacidad_encuestados):
        self.nombre = nombre
        self.encuestados = Arreglo(capacidad_encuestados)
        self.prom_opinion = 0.0
        self.prom_experticia = 0.0

    def calcular_promedios(self):
        n = len(self.encuestados)
        if n == 0:
            return
        suma_op = 0
        suma_exp = 0
        for i in range(n):
            e = self.encuestados.obtener(i)
            suma_op += e.opinion
            suma_exp += e.experticia
        self.prom_opinion = suma_op / n
        self.prom_experticia = suma_exp / n


class Tema:
    def __init__(self, nombre, num_preguntas):
        self.nombre = nombre
        self.preguntas = Arreglo(num_preguntas)
        self.prom_opinion = 0.0
        self.prom_experticia = 0.0
        self.total_encuestados = 0

    def calcular_metricas(self):
        m = len(self.preguntas)
        if m == 0:
            return
        suma_prom_op = 0.0
        suma_prom_exp = 0.0
        total_enc = 0
        for i in range(m):
            p = self.preguntas.obtener(i)
            suma_prom_op += p.prom_opinion
            suma_prom_exp += p.prom_experticia
            total_enc += len(p.encuestados)
        self.prom_opinion = suma_prom_op / m
        self.prom_experticia = suma_prom_exp / m
        self.total_encuestados = total_enc


# =====================================================================
# ALGORITMO DE ORDENAMIENTO PROPIO: MERGE SORT GENÉRICO
# =====================================================================
def merge_sort(arr, comparador):
    n = len(arr)
    if n <= 1:
        return arr

    medio = n // 2
    izq = Arreglo(medio)
    der = Arreglo(n - medio)

    for i in range(medio):
        izq.agregar(arr.obtener(i))
    for i in range(medio, n):
        der.agregar(arr.obtener(i))

    izq_ord = merge_sort(izq, comparador)
    der_ord = merge_sort(der, comparador)

    return merge(izq_ord, der_ord, comparador)


def merge(izq, der, comparador):
    resultado = Arreglo(len(izq) + len(der))
    i = 0
    j = 0

    while i < len(izq) and j < len(der):
        # Si comparador(a, b) es True, 'a' va antes que 'b'
        if comparador(izq.obtener(i), der.obtener(j)):
            resultado.agregar(izq.obtener(i))
            i += 1
        else:
            resultado.agregar(der.obtener(j))
            j += 1

    while i < len(izq):
        resultado.agregar(izq.obtener(i))
        i += 1

    while j < len(der):
        resultado.agregar(der.obtener(j))
        j += 1

    return resultado


# =====================================================================
# FUNCIONES COMPARADORAS (REGLAS DEL ENUNCIADO)
# =====================================================================
def cmp_encuestado_pregunta(a, b):
    # 1. Descendente por opinión; 2. Desempate por mayor experticia
    if a.opinion != b.opinion:
        return a.opinion > b.opinion
    return a.experticia >= b.experticia


def cmp_pregunta(a, b):
    # 1. Descendente prom. opinión; 2. Mayor prom. experticia; 3. Mayor # encuestados
    if round(a.prom_opinion, 6) != round(b.prom_opinion, 6):
        return a.prom_opinion > b.prom_opinion
    if round(a.prom_experticia, 6) != round(b.prom_experticia, 6):
        return a.prom_experticia > b.prom_experticia
    return len(a.encuestados) >= len(b.encuestados)


def cmp_tema(a, b):
    # 1. Descendente prom. opinión; 2. Mayor prom. experticia; 3. Mayor total encuestados
    if round(a.prom_opinion, 6) != round(b.prom_opinion, 6):
        return a.prom_opinion > b.prom_opinion
    if round(a.prom_experticia, 6) != round(b.prom_experticia, 6):
        return a.prom_experticia > b.prom_experticia
    return a.total_encuestados >= b.total_encuestados


def cmp_encuestado_global(a, b):
    # 1. Descendente por experticia; 2. Desempate por mayor ID
    if a.experticia != b.experticia:
        return a.experticia > b.experticia
    return a.id >= b.id


# =====================================================================
# PARSER / LECTURA DE ARCHIVO (Módulo compartido con el grupo)
# =====================================================================
def leer_archivo(ruta):
    with open(ruta, "r", encoding="utf-8") as f:
        # Leer líneas no vacías usando nuestro Arreglo
        lineas_raw = f.read().splitlines()

    # Filtrar vacías
    validas = Arreglo(len(lineas_raw))
    for linea in lineas_raw:
        limpia = linea.strip()
        if limpia != "":
            validas.agregar(limpia)

    # Línea 0: K M Nmin Nmax
    cabecera = validas.obtener(0).split()
    K = int(cabecera[0])
    M = int(cabecera[1])
    Nmin = int(cabecera[2])
    Nmax = int(cabecera[3])

    # Calcular cuántos encuestados hay antes de los temas
    total_lineas_temas = K * (1 + M)
    num_encuestados = len(validas) - 1 - total_lineas_temas

    # Arreglo de encuestados y arreglo indexado por ID para búsqueda O(1)
    todos_encuestados = Arreglo(num_encuestados)
    max_id = 0
    for i in range(1, 1 + num_encuestados):
        partes = validas.obtener(i).split(";")
        id_e = int(partes[0])
        if id_e > max_id:
            max_id = id_e
        enc = Encuestado(id_e, partes[1].strip(), int(partes[2]), int(partes[3]))
        todos_encuestados.agregar(enc)

    indice_por_id = Arreglo(max_id + 1)
    for _ in range(max_id + 1):
        indice_por_id.agregar(None)
    for i in range(len(todos_encuestados)):
        enc = todos_encuestados.obtener(i)
        indice_por_id.asignar(enc.id, enc)

    # Leer K temas y M preguntas por tema
    temas = Arreglo(K)
    cursor = 1 + num_encuestados
    for _ in range(K):
        nombre_tema = validas.obtener(cursor)
        cursor += 1
        tema = Tema(nombre_tema, M)
        for _ in range(M):
            partes_preg = validas.obtener(cursor).split(";")
            cursor += 1
            nombre_preg = partes_preg[0].strip()
            ids_str = partes_preg[1].split(",")
            preg = Pregunta(nombre_preg, len(ids_str))
            for id_s in ids_str:
                id_num = int(id_s.strip())
                preg.encuestados.agregar(indice_por_id.obtener(id_num))
            tema.preguntas.agregar(preg)
        temas.agregar(tema)

    return temas, todos_encuestados


# =====================================================================
# PROCESAMIENTO Y CONSULTAS DE LA SOLUCIÓN 1
# =====================================================================
def ejecutar_solucion_1(temas, todos_encuestados):
    # 1. Ordenar encuestados dentro de cada pregunta y calcular promedios
    for i in range(len(temas)):
        t = temas.obtener(i)
        for j in range(len(t.preguntas)):
            p = t.preguntas.obtener(j)
            p.encuestados = merge_sort(p.encuestados, cmp_encuestado_pregunta)
            p.calcular_promedios()
        # 2. Ordenar preguntas dentro del tema
        t.preguntas = merge_sort(t.preguntas, cmp_pregunta)
        t.calcular_metricas()

    # 3. Ordenar temas
    temas = merge_sort(temas, cmp_tema)

    # 4. Ordenar lista global de encuestados
    todos_encuestados = merge_sort(todos_encuestados, cmp_encuestado_global)

    return temas, todos_encuestados


def imprimir_resultados(temas, todos_encuestados):
    # Imprimir temas, preguntas y encuestados
    for i in range(len(temas)):
        t = temas.obtener(i)
        print(f"[{t.prom_opinion:.2f}] {t.nombre}:")
        for j in range(len(t.preguntas)):
            p = t.preguntas.obtener(j)
            ids_txt = ""
            for k in range(len(p.encuestados)):
                ids_txt += str(p.encuestados.obtener(k).id)
                if k < len(p.encuestados) - 1:
                    ids_txt += ", "
            print(f"  [{p.prom_opinion:.2f}] {p.nombre}: ({ids_txt})")

    # Lista global de encuestados
    lista_global_txt = ""
    for i in range(len(todos_encuestados)):
        lista_global_txt += str(todos_encuestados.obtener(i).id)
        if i < len(todos_encuestados) - 1:
            lista_global_txt += ", "
    print(f"\nLista de encuestados:\n{{{lista_global_txt}}}\n")

    # 5. Las 10 consultas estadísticas
    preg_max_op = None
    preg_min_op = None
    preg_max_exp = None
    preg_min_exp = None

    for i in range(len(temas)):
        t = temas.obtener(i)
        for j in range(len(t.preguntas)):
            p = t.preguntas.obtener(j)
            if preg_max_op is None or p.prom_opinion > preg_max_op.prom_opinion:
                preg_max_op = p
            if preg_min_op is None or p.prom_opinion < preg_min_op.prom_opinion:
                preg_min_op = p
            if preg_max_exp is None or p.prom_experticia > preg_max_exp.prom_experticia:
                preg_max_exp = p
            if preg_min_exp is None or p.prom_experticia < preg_min_exp.prom_experticia:
                preg_min_exp = p

    enc_max_exp = None
    enc_min_exp = None
    enc_max_op = None
    enc_min_op = None
    suma_exp_total = 0
    suma_op_total = 0
    total_e = len(todos_encuestados)

    for i in range(total_e):
        e = todos_encuestados.obtener(i)
        suma_exp_total += e.experticia
        suma_op_total += e.opinion

        if enc_max_exp is None or e.experticia > enc_max_exp.experticia:
            enc_max_exp = e
        if enc_min_exp is None or e.experticia < enc_min_exp.experticia:
            enc_min_exp = e
        if enc_max_op is None or e.opinion > enc_max_op.opinion:
            enc_max_op = e
        if enc_min_op is None or e.opinion < enc_min_op.opinion:
            enc_min_op = e

    print("--- CONSULTAS ESTADÍSTICAS ---")
    print(f"Pregunta con mayor promedio de opiniones: {preg_max_op.nombre} ({preg_max_op.prom_opinion:.2f})")
    print(f"Pregunta con menor promedio de opiniones: {preg_min_op.nombre} ({preg_min_op.prom_opinion:.2f})")
    print(f"Pregunta con mayor promedio de experticia: {preg_max_exp.nombre} ({preg_max_exp.prom_experticia:.2f})")
    print(f"Pregunta con menor promedio de experticia: {preg_min_exp.nombre} ({preg_min_exp.prom_experticia:.2f})")
    print(f"Encuestado con el mayor nivel de experticia: {enc_max_exp.nombre} (ID: {enc_max_exp.id}, Exp: {enc_max_exp.experticia})")
    print(f"Encuestado con el menor nivel de experticia: {enc_min_exp.nombre} (ID: {enc_min_exp.id}, Exp: {enc_min_exp.experticia})")
    print(f"Encuestado con el menor valor de opinión: {enc_min_op.nombre} (ID: {enc_min_op.id}, Op: {enc_min_op.opinion})")
    print(f"Encuestado con el mayor valor de opinión: {enc_max_op.nombre} (ID: {enc_max_op.id}, Op: {enc_max_op.opinion})")
    print(f"Promedio de experticia de los encuestados: {suma_exp_total / total_e:.2f}")
    print(f"Promedio del valor de opinión de los encuestados: {suma_op_total / total_e:.2f}")


if __name__ == "__main__":
    temas, encuestados = leer_archivo("entrada.txt")
    inicio = time.perf_counter()
    temas_ord, enc_ord = ejecutar_solucion_1(temas, encuestados)
    fin = time.perf_counter()

    imprimir_resultados(temas_ord, enc_ord)
    print(f"\nTiempo de ejecución Solución 1: {(fin - inicio) * 1000:.4f} ms")