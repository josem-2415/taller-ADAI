import time


# =====================================================================
# ESTRUCTURA DE DATOS 1: LISTA ENLAZADA SIMPLE (Para carga inicial)
# =====================================================================
class NodoLista:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None


class ListaEnlazada:
    def __init__(self):
        self.cabeza = None
        self.cola = None
        self.tamano = 0

    def agregar(self, dato):
        nuevo = NodoLista(dato)
        if self.cabeza is None:
            self.cabeza = nuevo
            self.cola = nuevo
        else:
            self.cola.siguiente = nuevo
            self.cola = nuevo
        self.tamano += 1

    def recorrer(self, accion):
        actual = self.cabeza
        while actual is not None:
            accion(actual.dato)
            actual = actual.siguiente

    def __len__(self):
        return self.tamano


# =====================================================================
# ESTRUCTURA DE DATOS 2: ÁRBOL AVL (Ordenamiento e indexación propios)
# =====================================================================
class NodoAVL:
    def __init__(self, dato):
        self.dato = dato
        self.izq = None
        self.der = None
        self.altura = 1


class ArbolAVL:
    def __init__(self, comparador):
        self.raiz = None
        self.tamano = 0
        # comparador(a, b) retorna True si 'a' va estrictamente antes que 'b'
        self.comparador = comparador

    def _altura(self, nodo):
        return nodo.altura if nodo is not None else 0

    def _actualizar_altura(self, nodo):
        h_izq = self._altura(nodo.izq)
        h_der = self._altura(nodo.der)
        nodo.altura = 1 + (h_izq if h_izq > h_der else h_der)

    def _factor_balance(self, nodo):
        if nodo is None:
            return 0
        return self._altura(nodo.izq) - self._altura(nodo.der)

    def _rotacion_derecha(self, y):
        x = y.izq
        t2 = x.der

        x.der = y
        y.izq = t2

        self._actualizar_altura(y)
        self._actualizar_altura(x)
        return x

    def _rotacion_izquierda(self, x):
        y = x.der
        t2 = y.izq

        y.izq = x
        x.der = t2

        self._actualizar_altura(x)
        self._actualizar_altura(y)
        return y

    def insertar(self, dato):
        self.raiz = self._insertar(self.raiz, dato)

    def _insertar(self, nodo, dato):
        if nodo is None:
            self.tamano += 1
            return NodoAVL(dato)

        # Si 'dato' va estrictamente antes, se inserta a la izquierda.
        # Si va después o hay empate absoluto, se inserta a la derecha
        # para preservar la estabilidad (orden original de entrada).
        if self.comparador(dato, nodo.dato):
            nodo.izq = self._insertar(nodo.izq, dato)
        else:
            nodo.der = self._insertar(nodo.der, dato)

        self._actualizar_altura(nodo)
        balance = self._factor_balance(nodo)

        # Caso Izquierda-Izquierda (LL)
        if balance > 1 and self._factor_balance(nodo.izq) >= 0:
            return self._rotacion_derecha(nodo)

        # Caso Izquierda-Derecha (LR)
        if balance > 1 and self._factor_balance(nodo.izq) < 0:
            nodo.izq = self._rotacion_izquierda(nodo.izq)
            return self._rotacion_derecha(nodo)

        # Caso Derecha-Derecha (RR)
        if balance < -1 and self._factor_balance(nodo.der) <= 0:
            return self._rotacion_izquierda(nodo)

        # Caso Derecha-Izquierda (RL)
        if balance < -1 and self._factor_balance(nodo.der) > 0:
            nodo.der = self._rotacion_derecha(nodo.der)
            return self._rotacion_izquierda(nodo)

        return nodo

    def buscar_por_id(self, id_objetivo):
        actual = self.raiz
        while actual is not None:
            if id_objetivo == actual.dato.id:
                return actual.dato
            elif id_objetivo < actual.dato.id:
                actual = actual.izq
            else:
                actual = actual.der
        return None

    def recorrer_inorden(self, accion):
        self._inorden(self.raiz, accion)

    def _inorden(self, nodo, accion):
        if nodo is not None:
            self._inorden(nodo.izq, accion)
            accion(nodo.dato)
            self._inorden(nodo.der, accion)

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
    def __init__(self, nombre):
        self.nombre = nombre
        self.encuestados_raw = ListaEnlazada()
        self.encuestados_avl = None
        self.num_encuestados = 0
        self.prom_opinion = 0.0
        self.prom_experticia = 0.0

    def ordenar_y_calcular(self):
        self.encuestados_avl = ArbolAVL(cmp_encuestado_pregunta)
        suma_op = 0
        suma_exp = 0

        def insertar_y_sumar(e):
            nonlocal suma_op, suma_exp
            self.encuestados_avl.insertar(e)
            suma_op += e.opinion
            suma_exp += e.experticia

        self.encuestados_raw.recorrer(insertar_y_sumar)
        self.num_encuestados = len(self.encuestados_avl)
        if self.num_encuestados > 0:
            self.prom_opinion = suma_op / self.num_encuestados
            self.prom_experticia = suma_exp / self.num_encuestados


class Tema:
    def __init__(self, nombre):
        self.nombre = nombre
        self.preguntas_raw = ListaEnlazada()
        self.preguntas_avl = None
        self.prom_opinion = 0.0
        self.prom_experticia = 0.0
        self.total_encuestados = 0

    def ordenar_y_calcular(self):
        self.preguntas_avl = ArbolAVL(cmp_pregunta)
        suma_prom_op = 0.0
        suma_prom_exp = 0.0
        total_enc = 0

        def procesar_pregunta(p):
            nonlocal suma_prom_op, suma_prom_exp, total_enc
            p.ordenar_y_calcular()
            self.preguntas_avl.insertar(p)
            suma_prom_op += p.prom_opinion
            suma_prom_exp += p.prom_experticia
            total_enc += p.num_encuestados

        self.preguntas_raw.recorrer(procesar_pregunta)
        m = len(self.preguntas_avl)
        if m > 0:
            self.prom_opinion = suma_prom_op / m
            self.prom_experticia = suma_prom_exp / m
            self.total_encuestados = total_enc


# =====================================================================
# FUNCIONES COMPARADORAS ESTRICTAS (REGLAS DEL ENUNCIADO)
# =====================================================================
def cmp_id_asc(a, b):
    return a.id < b.id


def cmp_encuestado_pregunta(a, b):
    # 1. Descendente por opinión; 2. Desempate por mayor experticia
    if a.opinion != b.opinion:
        return a.opinion > b.opinion
    return a.experticia > b.experticia


def cmp_pregunta(a, b):
    # 1. Descendente prom. opinión; 2. Mayor prom. experticia; 3. Mayor # encuestados
    if round(a.prom_opinion, 6) != round(b.prom_opinion, 6):
        return a.prom_opinion > b.prom_opinion
    if round(a.prom_experticia, 6) != round(b.prom_experticia, 6):
        return a.prom_experticia > b.prom_experticia
    return a.num_encuestados > b.num_encuestados


def cmp_tema(a, b):
    # 1. Descendente prom. opinión; 2. Mayor prom. experticia; 3. Mayor total encuestados
    if round(a.prom_opinion, 6) != round(b.prom_opinion, 6):
        return a.prom_opinion > b.prom_opinion
    if round(a.prom_experticia, 6) != round(b.prom_experticia, 6):
        return a.prom_experticia > b.prom_experticia
    return a.total_encuestados > b.total_encuestados


def cmp_encuestado_global(a, b):
    # 1. Descendente por experticia; 2. Desempate por mayor ID
    if a.experticia != b.experticia:
        return a.experticia > b.experticia
    return a.id > b.id


# =====================================================================
# PARSER / LECTURA DE ARCHIVO (Sin usar Arreglo)
# =====================================================================
def leer_archivo(ruta):
    # Carga de líneas no vacías en una ListaEnlazada
    lineas_validas = ListaEnlazada()
    with open(ruta, "r", encoding="utf-8") as f:
        for linea in f:
            limpia = linea.strip()
            if limpia != "":
                lineas_validas.agregar(limpia)

    actual = lineas_validas.cabeza

    # Línea 0: K M Nmin Nmax
    cabecera = actual.dato.split()
    K = int(cabecera[0])
    M = int(cabecera[1])
    actual = actual.siguiente

    # Cantidad de encuestados antes de los temas
    total_lineas_temas = K * (1 + M)
    num_encuestados = len(lineas_validas) - 1 - total_lineas_temas

    # Carga de encuestados en ListaEnlazada e indexación por ID en Árbol AVL
    todos_encuestados_raw = ListaEnlazada()
    indice_por_id = ArbolAVL(cmp_id_asc)

    for _ in range(num_encuestados):
        partes = actual.dato.split(";")
        actual = actual.siguiente
        enc = Encuestado(
            int(partes[0]),
            partes[1].strip(),
            int(partes[2]),
            int(partes[3]),
        )
        todos_encuestados_raw.agregar(enc)
        indice_por_id.insertar(enc)

    # Lectura de K temas y M preguntas por tema
    temas_raw = ListaEnlazada()
    for _ in range(K):
        nombre_tema = actual.dato
        actual = actual.siguiente
        tema = Tema(nombre_tema)

        for _ in range(M):
            partes_preg = actual.dato.split(";")
            actual = actual.siguiente
            nombre_preg = partes_preg[0].strip()
            ids_str = partes_preg[1].split(",")
            preg = Pregunta(nombre_preg)

            for id_s in ids_str:
                id_num = int(id_s.strip())
                encuestado = indice_por_id.buscar_por_id(id_num)
                preg.encuestados_raw.agregar(encuestado)

            tema.preguntas_raw.agregar(preg)

        temas_raw.agregar(tema)

    return temas_raw, todos_encuestados_raw


# =====================================================================
# PROCESAMIENTO DE LA SOLUCIÓN 2 (ORDENAMIENTO MEDIANTE ÁRBOLES AVL)
# =====================================================================
def ejecutar_solucion_2(temas_raw, todos_encuestados_raw):
    # 1, 2 y 3. Ordenar encuestados por pregunta, preguntas por tema y temas
    temas_avl = ArbolAVL(cmp_tema)

    def procesar_tema(t):
        t.ordenar_y_calcular()
        temas_avl.insertar(t)

    temas_raw.recorrer(procesar_tema)

    # 4. Ordenar lista global de encuestados en un Árbol AVL
    encuestados_avl = ArbolAVL(cmp_encuestado_global)
    todos_encuestados_raw.recorrer(encuestados_avl.insertar)

    return temas_avl, encuestados_avl


# =====================================================================
# IMPRESIÓN Y 10 CONSULTAS ESTADÍSTICAS (RECORRIDOS IN-ORDEN)
# =====================================================================
def imprimir_resultados(temas_avl, encuestados_avl):
    # Imprimir temas, preguntas y encuestados ordenados
    def imprimir_tema(t):
        print(f"[{t.prom_opinion:.2f}] {t.nombre}:")

        def imprimir_pregunta(p):
            ids_txt = ""
            contador = 0
            total = len(p.encuestados_avl)

            def acumular_id(e):
                nonlocal ids_txt, contador
                ids_txt += str(e.id)
                contador += 1
                if contador < total:
                    ids_txt += ", "

            p.encuestados_avl.recorrer_inorden(acumular_id)
            print(f"  [{p.prom_opinion:.2f}] {p.nombre}: ({ids_txt})")

        t.preguntas_avl.recorrer_inorden(imprimir_pregunta)

    temas_avl.recorrer_inorden(imprimir_tema)

    # Imprimir lista global de encuestados
    lista_global_txt = ""
    contador_global = 0
    total_e = len(encuestados_avl)

    def acumular_id_global(e):
        nonlocal lista_global_txt, contador_global
        lista_global_txt += str(e.id)
        contador_global += 1
        if contador_global < total_e:
            lista_global_txt += ", "

    encuestados_avl.recorrer_inorden(acumular_id_global)
    print(f"\nLista de encuestados:\n{{{lista_global_txt}}}\n")

    # 5. Las 10 consultas estadísticas mediante recorrido in-orden
    preg_max_op = None
    preg_min_op = None
    preg_max_exp = None
    preg_min_exp = None

    def evaluar_tema(t):
        def evaluar_pregunta(p):
            nonlocal preg_max_op, preg_min_op, preg_max_exp, preg_min_exp
            if preg_max_op is None or p.prom_opinion > preg_max_op.prom_opinion:
                preg_max_op = p
            if preg_min_op is None or p.prom_opinion < preg_min_op.prom_opinion:
                preg_min_op = p
            if preg_max_exp is None or p.prom_experticia > preg_max_exp.prom_experticia:
                preg_max_exp = p
            if preg_min_exp is None or p.prom_experticia < preg_min_exp.prom_experticia:
                preg_min_exp = p

        t.preguntas_avl.recorrer_inorden(evaluar_pregunta)

    temas_avl.recorrer_inorden(evaluar_tema)

    enc_max_exp = None
    enc_min_exp = None
    enc_max_op = None
    enc_min_op = None
    suma_exp_total = 0
    suma_op_total = 0

    def evaluar_encuestado(e):
        nonlocal enc_max_exp, enc_min_exp, enc_max_op, enc_min_op
        nonlocal suma_exp_total, suma_op_total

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

    encuestados_avl.recorrer_inorden(evaluar_encuestado)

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
    temas_raw, encuestados_raw = leer_archivo("entrada.txt")
    inicio = time.perf_counter()
    temas_ord, enc_ord = ejecutar_solucion_2(temas_raw, encuestados_raw)
    fin = time.perf_counter()

    imprimir_resultados(temas_ord, enc_ord)
    print(f"\nTiempo de ejecución Solución 2: {(fin - inicio) * 1000:.4f} ms")