# Listas
my_list=["Dago","Berto","Crack"]
print (my_list)
my_list.append("Python") #Inserción
print (my_list)
my_list.remove("Dago") #Eliminación
print (my_list)
print (my_list[1]) #Acceso
my_list[1]="Paco" #Actualización
print (my_list)
my_list.sort() #Ordenación
print (my_list)
print (type(my_list))

#Tuplas
my_tuple:tuple=("Dago","Santisteban","@papoi","29")
print (my_tuple[1])#Acceso
print (my_tuple[3])
my_tuple=tuple(sorted(my_tuple))#Ordenación
print (my_tuple)
print (type(my_tuple))

#Sets
my_set:set={"Dago","Santisteban","@papoi","29"}
print (my_set)
my_set.add("paco1@gmail.com")#Inserción
my_set.add("paco1@gmail.com")#No admite duplicados
my_set.remove("Dago")#Eliminación
print (my_set)
my_set=set(sorted(my_set))# No se puede ordenar
print (my_set)
print (type(my_set))

#Diccionario
my_dict:dict={
    "name":"Dago",
    "surname":"Santisteban",
    "alias":"@papoi",
    "age":"29"
    }
my_dict ["email"]="paco1@gmail.com" #Inserción
print(my_dict)
del my_dict["surname"] #Eliminación
print(my_dict)
print(my_dict["name"]) #Acceso
my_dict["age"]="30" #Actualización
print(my_dict)
my_dict=dict(sorted(my_dict.items()))#Ordenación
print(my_dict)
print (type(my_dict))

"""
Extra
"""
def my_agenda():
    agenda = {}
    
    def insert_contact(name_param: str):
        # Usamos un bucle para asegurarnos de que se guarde un número válido
        while True:
            phone = input("Introduce el teléfono de contacto: ")
            if phone.isdigit() and 0 < len(phone) <= 11:
                agenda[name_param] = phone
                print(f"Contacto '{name_param}' guardado con éxito.")
                break  # Salimos del bucle si el número es válido
            else:
                print("Error: Debes introducir un número puramente numérico de máximo 11 dígitos. Inténtalo de nuevo.")

    while True:
        print("\n--- MENÚ AGENDA ---")
        print("1. Buscar contacto")
        print("2. Insertar contacto")
        print("3. Actualizar contacto")
        print("4. Eliminar contacto")
        print("5. Salir")

        option = input("\nSelecciona una opción: ").strip()
        
        match option:
            case "1":
                name = input("Introduce el nombre del contacto: ")
                if name in agenda:
                    print(f"El número de teléfono de {name} es {agenda[name]}")
                else:
                    print(f"El contacto '{name}' no existe en la agenda.")
            
            case "2":
                name = input("Introduce el nombre del nuevo contacto: ")
                insert_contact(name)
            
            case "3":
                name = input("Introduce el nombre del contacto a actualizar: ")
                if name in agenda:
                    insert_contact(name)
                else:
                    print(f"El contacto '{name}' no existe en la agenda.")
            
            case "4":
                name = input("Introduce el nombre del contacto a eliminar: ")
                if name in agenda:
                    del agenda[name]
                    print(f"Contacto '{name}' eliminado.")
                else:
                    print(f"El contacto '{name}' no existe en la agenda.")
            
            case "5":
                print("Saliendo de la agenda... ¡Hasta luego!")
                break
            
            case _:
                print("Opción no válida. Elige una opción del 1 al 5.")

# Para ejecutar la agenda
my_agenda()
    

      