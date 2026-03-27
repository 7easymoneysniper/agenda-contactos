contactos = {}

def agregar_contacto(nombre, telefono):
  contactos[nombre]= telefono

def buscar_contacto(nombre):
 print(contactos.get(nombre))

def eliminar_contacto(nombre):
   contactos.pop(nombre)
   
def mostrar_contactos():
   for nombre,telefono in contactos.items():
    print(nombre,telefono)

def actualizar_contacto(nombre, telefono):
    contactos[nombre]= telefono
    
while True:
    opcion = input("1. Agregar  2. Buscar  3. Eliminar  4. Mostrar  5. Salir: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        telefono = input("Teléfono: ")
        agregar_contacto(nombre, telefono)
    elif opcion == "2":
        nombre = input("Nombre a buscar: ")
        buscar_contacto(nombre)
    elif opcion == "3":
        nombre = input("Nombre a eliminar: ")
        eliminar_contacto(nombre)
    elif opcion == "4":
        mostrar_contactos()
    elif opcion == "5":
        print("Hasta luego!")
        break
