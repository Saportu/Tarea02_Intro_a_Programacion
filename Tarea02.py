import time    # para medir tiempos con perf_counter()
import random  # para generar listas desordenadas con shuffle()
import sys     # para aumentar el límite de recursión con setrecursionlimit()
sys.setrecursionlimit(50000)  # Python por defecto solo permite ~1000 llamadas recursivas, esto lo sube a 50000
 
# FUNCIONES PARA GENERAR LAS LISTAS DE PRUEBA con range 
 
def lista_ordenada(n):
    return list(range(n))              # range(n) genera 0,1,2,...,n-1 y list() lo convierte en lista
 
def lista_invertida(n):
    return list(range(n - 1, -1, -1)) # range(inicio, fin, paso): empieza en n-1, baja de 1 en 1 hasta llegar a 0
 
def lista_desordenada(n):
    lst = list(range(n))               # crea la lista ordenada primero
    random.shuffle(lst)                # shuffle() mezcla los elementos aleatoriamente (modifica la lista en sitio)
    return lst
 
# BÚSQUEDA SECUENCIAL

def busq_sec_iterativa(lista, objetivo):
    """ Entradas: lista (cualquier orden), objetivo (valor a buscar)
    Salidas: índice donde se encontró, o -1 si no existe
    Restricciones: el objetivo debe ser del mismo tipo que los elementos
    Funcionamiento: recorre elemento por elemento hasta encontrar el objetivo """
    for i in range(len(lista)):        # recorre cada índice de la lista: 0, 1, 2, ..., n-1
        if lista[i] == objetivo:       # compara el elemento en la posición i con el objetivo
            return i                   # si coinciden, retorna la posición y termina
    return -1                          # si terminó el for sin encontrarlo, retorna -1 (no encontrado)
 
def busq_sec_recursiva(lista, objetivo, i=0):
    """ Entradas: lista (cualquier orden), objetivo, i=posición actual (inicio en 0)
    Salidas: índice donde se encontró, o -1 si no existe
    Restricciones: no modificar i al llamar la función
    Funcionamiento: avanza posición por posición llamándose a sí misma en lugar de usar un for """
    if i >= len(lista):                # caso base 1: i llegó al final → el elemento no existe
        return -1
    if lista[i] == objetivo:           # caso base 2: el elemento en posición i es el buscado
        return i
    return busq_sec_recursiva(lista, objetivo, i + 1)  # caso recursivo: se llama a sí misma con la siguiente posición
 

# BÚSQUEDA BINARIA (solo funciona con lista ORDENADA)
 
def busq_bin_iterativa(lista, objetivo):
    """ Entradas: lista ORDENADA ascendentemente, objetivo (valor a buscar)
    Salidas: índice donde se encontró, o -1 si no existe
    Restricciones: la lista DEBE estar ordenada, si no los resultados son incorrectos
    Funcionamiento: divide el rango a la mitad en cada paso, descartando la mitad que no puede contener el objetivo """
    izq, der = 0, len(lista) - 1      # izq=límite izquierdo del rango, der=límite derecho
    while izq <= der:                  # mientras el rango sea válido (no esté vacío)
        mid = (izq + der) // 2         # calcula el índice del medio (// es división entera, sin decimales)
        if lista[mid] == objetivo:     # si el elemento del medio es el buscado
            return mid                 # retorna su posición
        elif lista[mid] < objetivo:    # si el medio es menor que el objetivo, el objetivo está a la derecha
            izq = mid + 1              # descarta la mitad izquierda moviendo el límite izquierdo
        else:                          # si el medio es mayor, el objetivo está a la izquierda
            der = mid - 1              # descarta la mitad derecha moviendo el límite derecho
    return -1                          # rango vacío: el elemento no existe en la lista
 
def busq_bin_recursiva(lista, objetivo, izq=None, der=None):
    """ Entradas: lista ORDENADA, objetivo, izq/der=límites del rango (uso interno)
    Salidas: índice donde se encontró, o -1 si no existe
    Restricciones: la lista DEBE estar ordenada; no modificar izq/der al llamar la función
    Funcionamiento: misma lógica que la iterativa pero usando llamadas recursivas en lugar de while """
    if izq is None: izq = 0           # primera llamada: inicializa el límite izquierdo en 0
    if der is None: der = len(lista) - 1  # primera llamada: inicializa el límite derecho al final
    if izq > der:                      # caso base: rango vacío, el elemento no existe
        return -1
    mid = (izq + der) // 2            # calcula el índice del medio
    if lista[mid] == objetivo:         # caso base: encontró el elemento
        return mid
    elif lista[mid] < objetivo:        # caso recursivo: busca en la mitad derecha
        return busq_bin_recursiva(lista, objetivo, mid + 1, der)
    else:                              # caso recursivo: busca en la mitad izquierda
        return busq_bin_recursiva(lista, objetivo, izq, mid - 1)
 

# ORDENAMIENTO BURBUJA

def burbuja_iterativa(lista):
    """ Entradas: lista de elementos comparables
    Salidas: nueva lista ordenada ascendentemente
    Restricciones: los elementos deben ser comparables entre sí
    Funcionamiento: compara pares adyacentes e intercambia si están en orden incorrecto; el elemento más grande "burbujea" al final en cada pasada """
    lst = lista[:]                     # lst[:] crea una copia para no modificar la lista original
    n = len(lst)                       # len() devuelve la cantidad de elementos
    for i in range(n - 1):            # pasada i: después de cada una, los últimos i elementos ya están ordenados
        cambio = False                 # si no hubo intercambios, la lista ya está ordenada
        for j in range(n - 1 - i):   # compara hasta el elemento n-1-i (los últimos i ya están en su lugar)
            if lst[j] > lst[j + 1]:  # si el elemento actual es mayor que el siguiente, están en orden incorrecto
                lst[j], lst[j + 1] = lst[j + 1], lst[j]  # intercambia ambos (Python permite esto sin variable temporal)
                cambio = True         # hubo al menos un intercambio en esta pasada
        if not cambio:                # optimización: si no hubo intercambios, la lista ya estaba ordenada
            break                     # sale del for antes de tiempo
    return lst
 
def burbuja_recursiva(lst, n=None):
    """ Entradas: lista de elementos comparables, n=tamaño activo (uso interno)
    Salidas: lista ordenada ascendentemente
    Restricciones: no modificar n al llamar la función
    Funcionamiento: hace una pasada de burbuja sobre los primeros n elementos y se llama a sí misma con n-1 (el último ya quedó en su lugar) """
    if n is None:                      # primera llamada: n no fue definido
        lst = lst[:]                   # crea copia de la lista
        n = len(lst)                   # inicializa n con el tamaño completo
    if n == 1:                         # caso base: solo queda un elemento, ya está ordenado
        return lst
    for j in range(n - 1):            # hace una pasada de burbuja sobre los primeros n elementos
        if lst[j] > lst[j + 1]:       # si el par está en orden incorrecto
            lst[j], lst[j + 1] = lst[j + 1], lst[j]  # los intercambia
    return burbuja_recursiva(lst, n - 1)  # caso recursivo: el último elemento ya está en su lugar, ordena los n-1 restantes
 
# ORDENAMIENTO POR SELECCIÓN
 
def seleccion_iterativa(lista):
    """ Entradas: lista de elementos comparables
    Salidas: nueva lista ordenada ascendentemente
    Restricciones: los elementos deben ser comparables entre sí
    Funcionamiento: en cada pasada encuentra el mínimo de la parte sin ordenar y lo coloca al inicio de esa parte """
    lst = lista[:]                     # copia la lista original
    n = len(lst)
    for i in range(n - 1):            # i es la posición donde se colocará el mínimo encontrado
        imin = i                       # asume que el mínimo está en la posición i
        for j in range(i + 1, n):     # busca el mínimo real en el resto de la lista
            if lst[j] < lst[imin]:    # si encontró un elemento más pequeño
                imin = j              # actualiza el índice del mínimo
        if imin != i:                 # si el mínimo no estaba ya en la posición correcta
            lst[i], lst[imin] = lst[imin], lst[i]  # intercambia el mínimo a la posición i
    return lst
 
def seleccion_recursiva(lst, i=None):
    """ Entradas: lista de elementos comparables, i=posición actual (uso interno)
    Salidas: lista ordenada ascendentemente
    Restricciones: no modificar i al llamar la función
    Funcionamiento: misma lógica que la iterativa pero usando llamadas recursivas """
    if i is None:                      # primera llamada
        lst = lst[:]                   # copia la lista
        i = 0                          # empieza desde la posición 0
    n = len(lst)
    if i >= n - 1:                     # caso base: llegó al final, la lista está ordenada
        return lst
    imin = i                           # asume que el mínimo está en la posición i
    for j in range(i + 1, n):         # busca el mínimo en el resto
        if lst[j] < lst[imin]:
            imin = j
    if imin != i:
        lst[i], lst[imin] = lst[imin], lst[i]  # pone el mínimo en la posición i
    return seleccion_recursiva(lst, i + 1)     # caso recursivo: la posición i ya está lista, avanza a i+1
 
# ORDENAMIENTO RÁPIDO 
 
def rapido_iterativo(lista):
    """ Entradas: lista de elementos comparables
    Salidas: nueva lista ordenada ascendentemente
    Restricciones: los elementos deben ser comparables entre sí
    Funcionamiento: usa una pila para simular la recursión; elige un pivote, coloca los menores a su izquierda y los mayores a su derecha, repite en cada mitad """
    lst = lista[:]                     # copia la lista
    n = len(lst)
    if n <= 1: return lst             # lista de 0 o 1 elementos ya está ordenada
    pila = [(0, n - 1)]               # pila de rangos pendientes; empieza con el rango completo (0 a n-1)
    while pila:                        # mientras haya rangos sin ordenar
        izq, der = pila.pop()         # saca el último rango de la pila (pop() quita y retorna el último elemento)
        if izq >= der: continue       # rango de 0 o 1 elementos, ya está ordenado; continúa con el siguiente
        pivote = lst[der]             # elige el último elemento del rango como pivote
        i = izq - 1                   # i es la frontera entre elementos menores y mayores al pivote
        for j in range(izq, der):     # recorre el rango sin incluir el pivote
            if lst[j] <= pivote:      # si el elemento es menor o igual al pivote
                i += 1                # avanza la frontera
                lst[i], lst[j] = lst[j], lst[i]  # mueve el elemento al área de menores
        lst[i + 1], lst[der] = lst[der], lst[i + 1]  # coloca el pivote en su posición final correcta
        p = i + 1                     # posición definitiva del pivote
        pila.append((izq, p - 1))    # agrega el sub-rango izquierdo (menores al pivote) a la pila
        pila.append((p + 1, der))    # agrega el sub-rango derecho (mayores al pivote) a la pila
    return lst
 
def rapido_recursivo(lista):
    """ Entradas: lista de elementos comparables
    Salidas: nueva lista ordenada ascendentemente
    Restricciones: los elementos deben ser comparables entre sí
    Funcionamiento: elige el último elemento como pivote, separa en menores e iguales/mayores, aplica Quick Sort recursivamente a cada grupo y los une """
    if len(lista) <= 1:                # caso base: 0 o 1 elementos ya están ordenados
        return lista
    pivote = lista[-1]                 # lista[-1] accede al último elemento (el pivote)
    menores = [x for x in lista[:-1] if x <= pivote]  # lista de comprensión: filtra elementos ≤ pivote
                                                        # lista[:-1] = todos menos el último
    mayores = [x for x in lista[:-1] if x > pivote]   # filtra elementos > pivote
    return rapido_recursivo(menores) + [pivote] + rapido_recursivo(mayores)
    # une: [menores ordenados] + [pivote] + [mayores ordenados]
 
# ANÁLISIS DE TIEMPO

 
def medir(fn, *args):
    t0 = time.perf_counter()          # captura el tiempo antes de ejecutar la función
    fn(*args)                          # ejecuta la función con sus argumentos (*args los desempaqueta)
    return time.perf_counter() - t0   # retorna el tiempo transcurrido en segundos
 
SIZE = [10, 100, 1000, 10000]    # tamaños a probar 
 
print("\n BÚSQUEDA ")
print(f"{'Algoritmo':<40} {'n=10':>10} {'n=100':>10} {'n=1000':>10} {'n=10000':>12}")
print("-" * 75)
 
# Para cada algoritmo de búsqueda se prueba con cada tamaño y se imprime la fila de tiempos
for nombre, fn, tipo in [
    ("Secuencial iterativa - Ordenada",    busq_sec_iterativa,  "ord"),
    ("Secuencial iterativa - Desordenada", busq_sec_iterativa,  "des"),
    ("Secuencial recursiva - Ordenada",    busq_sec_recursiva,  "ord"),
    ("Secuencial recursiva - Desordenada", busq_sec_recursiva,  "des"),
    ("Binaria iterativa   - Ordenada",     busq_bin_iterativa,  "ord"),
    ("Binaria recursiva   - Ordenada",     busq_bin_recursiva,  "ord"),
]:
    tiempos = []                       # lista vacía donde se acumulan los tiempos de cada n
    for n in SIZE:
        lst = lista_ordenada(n) if tipo == "ord" else lista_desordenada(n)  # genera la lista según el tipo
        objetivo = n // 2              # busca el elemento del centro (caso promedio)
        tiempos.append(medir(fn, lst, objetivo))  # mide y guarda el tiempo
    # imprime la fila: nombre del algoritmo y los 4 tiempos formateados con 8 decimales
    print(f"{nombre:<40} {tiempos[0]:>10.6f} {tiempos[1]:>10.6f} {tiempos[2]:>10.6f} {tiempos[3]:>12.6f}")
 
 
print("\nORDENAMIENTO ")
print(f"{'Algoritmo':<40} {'n=10':>10} {'n=100':>10} {'n=1000':>10} {'n=10000':>12}")
print("-" * 75)
 
for nombre, fn, tipo in [
    ("Burbuja iterativa   - Ordenada",    burbuja_iterativa,   "ord"),
    ("Burbuja iterativa   - Desordenada", burbuja_iterativa,   "des"),
    ("Burbuja iterativa   - Invertida",   burbuja_iterativa,   "inv"),
    ("Burbuja recursiva   - Ordenada",    burbuja_recursiva,   "ord"),
    ("Burbuja recursiva   - Desordenada", burbuja_recursiva,   "des"),
    ("Burbuja recursiva   - Invertida",   burbuja_recursiva,   "inv"),
    ("Seleccion iterativa - Ordenada",    seleccion_iterativa, "ord"),
    ("Seleccion iterativa - Desordenada", seleccion_iterativa, "des"),
    ("Seleccion iterativa - Invertida",   seleccion_iterativa, "inv"),
    ("Seleccion recursiva - Ordenada",    seleccion_recursiva, "ord"),
    ("Seleccion recursiva - Desordenada", seleccion_recursiva, "des"),
    ("Seleccion recursiva - Invertida",   seleccion_recursiva, "inv"),
    ("Rapido iterativo    - Ordenada",    rapido_iterativo,    "ord"),
    ("Rapido iterativo    - Desordenada", rapido_iterativo,    "des"),
    ("Rapido iterativo    - Invertida",   rapido_iterativo,    "inv"),
    ("Rapido recursivo    - Ordenada",    rapido_recursivo,    "ord"),
    ("Rapido recursivo    - Desordenada", rapido_recursivo,    "des"),
    ("Rapido recursivo    - Invertida",   rapido_recursivo,    "inv"),
]:
    tiempos = []
    for n in SIZE:
        if tipo == "ord": lst = lista_ordenada(n)    # lista [0, 1, 2, ..., n-1]
        elif tipo == "des": lst = lista_desordenada(n)  # lista mezclada aleatoriamente
        else: lst = lista_invertida(n)               # lista [n-1, n-2, ..., 1, 0]
        tiempos.append(medir(fn, lst))               # mide el tiempo de ordenar esa lista
    print(f"{nombre:<40} {tiempos[0]:>10.6f} {tiempos[1]:>10.6f} {tiempos[2]:>10.6f} {tiempos[3]:>12.6f}")
 