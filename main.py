from avl import AVL
from graphviz_utils import cargar_csv, graficar

def menu():
    arbol = AVL()
    while True:
        print("\n--- MENÚ AVL ---")
        print("1. Insertar número")
        print("2. Buscar número")
        print("3. Eliminar número")
        print("4. Cargar desde CSV")
        print("5. Visualizar árbol")
        print("6. Salir")
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            valor = int(input("Ingrese número: "))
            arbol.raiz = arbol.insertar(arbol.raiz, valor)
        elif opcion == "2":
            valor = int(input("Ingrese número: "))
            print("Encontrado" if arbol.buscar(arbol.raiz, valor) else "No encontrado")
        elif opcion == "3":
            valor = int(input("Ingrese número: "))
            arbol.raiz = arbol.eliminar(arbol.raiz, valor)
            print(f"Número {valor} eliminado (si existía).")
        elif opcion == "4":
            archivo = input("Nombre del archivo CSV: ")
            cargar_csv(archivo, arbol)
        elif opcion == "5":
            graficar(arbol)
            print("Árbol generado en 'arbol_avl.png'")
        elif opcion == "6":
            break

if __name__ == "__main__":
    menu()
