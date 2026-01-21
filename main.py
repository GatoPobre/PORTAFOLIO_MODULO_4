from clases import Catalogo, Admin, Cliente

def main():
    # Instanciamos el catálogo (carga datos de archivo si existe)
    catalogo = Catalogo()
    
    while True:
        print("\n=== BIENVENIDO AL ECOMMERCE ===")
        print("Seleccione su rol:")
        print("1. ADMIN")
        print("2. CLIENTE")
        print("0. Salir de la aplicación")
        op = input("Opción: ").strip()
        if op == "1":
            # Rol Admin
            admin = Admin("SuperAdmin")
            admin.menu(catalogo)
        elif op == "2":
            # Rol Cliente
            nombre = input("Ingrese su nombre: ")
            cliente = Cliente(nombre)
            cliente.menu(catalogo)
        elif op == "0":
            print("¡Hasta luego! Gracias por usar la aplicación.")
            break
        else:
            print("Opción no válida.")



if __name__ == "__main__":
    main()
