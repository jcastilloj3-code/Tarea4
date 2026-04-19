import csv
from graphviz import Digraph

def cargar_csv(nombre_archivo, arbol):
    with open(nombre_archivo, newline='') as f:
        reader = csv.reader(f)
        for fila in reader:
            valor = int(fila[0])
            arbol.raiz = arbol.insertar(arbol.raiz, valor)

def graficar(arbol):
    dot = Digraph()
    def recorrer(nodo):
        if nodo:
            dot.node(str(nodo.valor))
            if nodo.izq:
                dot.edge(str(nodo.valor), str(nodo.izq.valor))
                recorrer(nodo.izq)
            if nodo.der:
                dot.edge(str(nodo.valor), str(nodo.der.valor))
                recorrer(nodo.der)
    recorrer(arbol.raiz)
    dot.render('arbol_avl', format='png', cleanup=True)
