import random
import time


prendas = {
    'S001': ['Polera Basica', 'polera', 'M', 'negro', 'algodon', True],
    'S002': ['Jeans Slim', 'pantalon', 'L', 'azul', 'denim', False],
    'S003': ['Chaqueta Urban', 'chaqueta', 'M', 'gris', 'poliester', True],
    'S004': ['Vestido Sol', 'vestido', 'S', 'rojo', 'lino', False],
    'S005': ['Poleron Cozy', 'poleron', 'XL', 'verde', 'algodon', True],
    'S006': ['Camisa Formal', 'camisa', 'M', 'blanco', 'algodon', False],
}


bodega = {
    'S001': [7990, 12],
    'S002': [19990, 0],
    'S003': [29990, 3],
    'S004': [24990, 6],
    'S005': [17990, 8],
    'S006': [14990, 2],
}



def mostrar_menu():
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Unidades por categoría")
    print("2. Búsqueda de prendas por rango de precio")
    print("3. Actualizar precio de prenda")
    print("4. Agregar prenda")
    print("5. Eliminar prenda")
    print("6. Salir")
    print("=====================================")



def leer_opcion():

    while True:
        try:
            mostrar_menu()
            opcion = int(input("Ingrese su opción: "))

            if 0 < opcion < 7:
                return opcion
            else:
                print("\nDebe seleccionar una opción válida")

        except ValueError:
            print("\nError. Debes ingresar un número entero.")
        except:
            print("\nOcurrio un error inesperado...\nPorfavor intentelo nuevamente.")



def buscar_codigo(inv, codigo):

    for code in inv:
        if code == codigo:
            return True
        
    return False



def verificacion(text):
    
    if text.strip() == "":
        return True
    else:
        return False



###########################
# Primer opción           #
# Unidades por categoria  #
###########################

def unidades_categoria(ropa, inv):
    
    total,contador = 0,0

    cat = input("\nIngrese la categoria a buscar: ").lower()

    for code in ropa:
        if ropa[code][1].lower() == cat:
            total += inv[code][1]
            contador += 1
    
    if total >= 0 and contador > 0:
        print(f"\nHay un total de {total} prendas en la categoria {cat}")
    elif total == 0 and contador == 0:
        print(f"\nNo se encontró la categoria {cat}")




###########################
# Segunda opción          #
# Busqueda de precio      #
###########################

def busqueda_precio(ropa, inv, p_min, p_max):

    lista = {}
    contador = 0
    
    for code in inv:

        if (p_min <= inv[code][0] <= p_max) and inv[code][1] != 0:

            nombre = ropa[code][0]
            lista[contador] = [nombre, code]
            contador += 1


    if contador > 0:
        print("\n====== Productos encontrados ======")

        for num in lista:

            print(f"Nombre: {lista[num][0]} - Código: {lista[num][1]}")
            print("---------------------------------------------------")

    else:
        print("No hay prendas en ese rango de precios.")
            


###########################
# Tercera opción          #
# Actualizar precio       #
###########################

def actualizar_precio(inv, codigo, nuevo_precio):
    
    if buscar_codigo(inv, codigo):

        inv[codigo][0] = nuevo_precio
        return True
    
    else:
        return False



###########################
# Tercera opción          #
# Actualizar precio       #
###########################

#1
def val_code(inv, code):

    if buscar_codigo(inv, code):
        return False
    elif verificacion(code):
        return False
    else:
        return True


#2
def val_name(name):

    if verificacion(name):
        return False
    else:
        return True

#3
def val_cat(cat):

    if verificacion(cat):
        return False
    else:
        return True

#4
def val_talla(talla):

    if verificacion(talla):
        return False
    else:
        return True

#5
def val_color(color):

    if verificacion(color):
        return False
    else:
        return True

#6
def val_material(material):

    if verificacion(material):
        return False
    else:
        return True

#7
def val_unisex(is_unisex):

    if is_unisex == "s":
        return True
    else:
        return False

#8
def val_price(price):
    
    if price < 0:
        return False
    elif price == 0:
        return False
    else: 
        return True

#9
def val_cantidad(cantidad):

    if cantidad < 0:
        return False
    else: 
        return True


#FINAL
def agregar_prenda(ropa, inv, code, name, cat, talla, color, material, unisex, price, cantidad):

    ropa[code] = {name, cat, talla, color, material, unisex}
    inv[code] = {price, cantidad}



def eliminar_prenda(ropa, inv, code):

    if buscar_codigo(inv, code):
        ropa.pop(code, None)
        inv.pop(code, None)
        return True
    else:
        return False




def main(ropa, inv):
    while True:
        try:
            
            match leer_opcion():

                case 1:
                    unidades_categoria(ropa, inv)

                case 2:
                    while True:
                        try:
                            print("\nBusquemos en un rango de precios (minimo - máximo) (0 en ambos para salir)")
                            price_min = int(input("Ingrese el minimo: "))
                            price_max = int(input("Ingrese el máximo: "))

                            if price_max == 0 and price_min == 0:
                                print("\nVolviendo al menú principal...")
                                break

                            elif price_min > price_max:
                                print("\nEl precio minimo no puede ser mayor que el máximo")

                            elif price_min < 0 or price_max < 0:
                                print("\nNo puedes ingresar números negativos...")

                            elif price_min == price_max:
                                print(f"\nBuscando exactamente el precio ${price_min}")
                                busqueda_precio(ropa, inv, price_min, price_max)
                                break

                            else:
                                print("\nBuscando...")
                                busqueda_precio(ropa, inv, price_min, price_max)
                                break

                        except ValueError:
                            print("\nError. Debes ingresar un número entero.")
                        except:
                            print("\nOcurrio un error inesperado...\nPorfavor intentelo nuevamente. 2")

                case 3:
                    while True:
                        try:
                            print(f"\nActualiza el precio de un producto (0 en ambos para salir)")
                            codigo = input("Ingrese el código del producto: ").upper()
                            nuevo_precio = int(input("Ingrese el nuevo precio: "))
                            
                            if codigo == "0" and nuevo_precio == 0:
                                print("\nVolviendo al menú principal...")
                                break
                            elif nuevo_precio < 0:
                                print("\nEl precio no puede ser negativo.")

                            elif actualizar_precio(inv, codigo, nuevo_precio):
                                print("\nEl precio se actualizó correctamente...")
                                break

                            else:
                                print("\nEl código no existe...")

                        except ValueError:
                            print("\nError. Debes ingresar un número entero.")
                        except:
                            print("\nOcurrio un error inesperado...\nPorfavor intentelo nuevamente. 2")

                case 4:

                    print("\nAquí crearemos e ingresaremos un nuevo producto")

                    while True:
                        new_code = input("Ingrese un nuevo código: ").upper()

                        if val_code(inv,new_code):
                            print("\nPrenda agregada\n")
                            break
                        else:
                            print("\nEl código ya existe...")

                        
                    
                    while True:
                        new_name = input("Ingrese el nombre: ").lower().capitalize()

                        if val_name(new_name):
                            print("\nNombre agregado\n")
                            break
                        else:
                            print("\nNo se pudo agregar el nombre...\n")

                    while True:
                        new_cat = input("Ingrese la Categoria: ").lower()

                        if val_cat(new_cat):
                            print("\nCategoria agregada\n")
                            break
                        else:
                            print("\nNo se pudo agregar la categoria...\n")

                    while True:
                        new_talla = input("Ingrese la talla: ").lower()

                        if val_talla(new_talla):
                            print("\nTalla agregada\n")
                            break
                        else:
                            print("\nNo se pudo agregar la talla...\n")

                    while True:
                        new_color = input("Ingrese el color: ").lower()

                        if val_color(new_color):
                            print("\nColor agregado\n")
                            break
                        else:
                            print("\nNo se pudo agregar el color...\n")

                    while True:
                        new_material = input("Ingrese el material: ").lower()

                        if val_material(new_material):
                            print("\nMaterial agregado\n")
                            break
                        else:
                            print("\nNo se pudo agregar el material...\n")

                    while True:
                        is_unisex = input("¿Es unisex? (s/n): ").lower()

                        if val_unisex(is_unisex):
                            new_unisex = True
                            print("\nUnisex agregado como True\n")
                            break
                        else:
                            new_unisex = False
                            print("\nUnisex agregado como False\n")
                    
                    while True:
                        try:
                            new_price = int(input("Ingrese el nuevo precio: "))

                            if val_price(new_price):
                                print("\nPrecio agregado\n")
                                break
                            else:
                                print("\nNo se pudo agregar el precio...\n")
                        
                        except ValueError:
                            print("\nError. Debes ingresar un número entero.")
                        except:
                            print("\nOcurrio un error inesperado...\nPorfavor intentelo nuevamente. 1")
                    
                    while True:
                        try:
                            new_cantidad = int(input("Ingrese la cantidad de producto: "))

                            if val_cantidad(new_cantidad):
                                print("\nCantidad agregado\n")
                                break
                            else:
                                print("\nNo se pudo agregar la cantidad...\n")
                        
                        except ValueError:
                            print("\nError. Debes ingresar un número entero.")
                        except:
                            print("\nOcurrio un error inesperado...\nPorfavor intentelo nuevamente. 1")


                    agregar_prenda(ropa, inv, new_code, new_name, new_cat, new_talla, new_color, new_material, new_unisex, new_price, new_cantidad)


                case 5:
                    while True:
                        eliminar_code = input("Ingrese el código a eliminar (0 para salir): ")


                        if eliminar_code == "0":
                            print("\nVolviendo al menú....")
                            break

                        elif eliminar_prenda(ropa, inv, eliminar_code):
                            print("Prenda eliminada con exito.")
                            break

                        else:
                            print("\nNo se encontró ningun prenda con ese código...")

                        
                case 6:
                    print("\nPrograma finalizado...\n")
                    break

                case _:
                    print("\nError. intentalo de nuevo...")
        

        except ValueError:
            print("\nError. Debes ingresar un número entero.")
        except:
            print("\nOcurrio un error inesperado...\nPorfavor intentelo nuevamente. 1")


main(prendas, bodega)