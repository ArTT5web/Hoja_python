#EJERCICIO 2-PYTHON INVENTARIO
inventario = {}
opcion = 0

while opcion !=4:
    print("==INVENTARIO BASICO==")
    print("1. Agregar producto")
    print("2. Vender producto")
    print("3. Mostrar inventario")
    print("4. Salir")
    opcion = int(input("Elige una opcion: "))
    if opcion==1:
        nombre=input("Producto: ")
        cantidad=int(input("Cantidad: "))
    elif opcion==2:
        nombre=input("Producto vendido: ")
        cantidad=int(input("Cantidad vendida: "))
        if nombre in inventario and inventario[nombre]>=cantidad:
            inventario[nombre]=inventario[nombre]-cantidad
        else:
            print("No hay suficiente producto")
    elif opcion==3:
        print("Cantidad en inventario", inventario.items())
        print("Programa terminado")
def agregar_producto(nombre, cantidad):
    agregar_producto(nombre, cantidad)
    print("Producto agregado")
