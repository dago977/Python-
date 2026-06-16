""""
Funciones definidas por el usuario
"""
# simple
def greet():
    print ("Hola, Python!")
greet ()

# con retorno
def return_greet():
    return "Hola, Python!"
print (return_greet())

# Con argumentos
def args_greet(greet, name):
    print (f"{greet}, {name}!")
    
args_greet("Hi", "Dago")
args_greet(name="Dago", greet="Hi")


# con argumentos perdeterminados
def default_args_greet (name= "Python"):
    print (f"Hola,{name}!")
default_args_greet("Dago")
default_args_greet()

# con argumentos y return

def return_args_greet(greet, name):
    return f"{greet}, {name}!"
print (return_args_greet("Hi", "Dago"))

# Con retorno de varios valores
def multiple_return_greet():
    return "Hola","Python"

greet, name = multiple_return_greet()
print (greet)
print (name)

# Con un numero variable de argumentos 
def variable_arg_greet(*names):
    for name in names:
        print (f"Hola, {name}!")

variable_arg_greet("Python","Dago","Berto","Crack")

# Con un número variable de argumentos con palabra clave

def variable_arg_greet(**names):
    for key,value in names.items():
        print (f" {value}({key})!")

variable_arg_greet (
    lenguage= "python",
    name="Dago",
    alias="Crack",
    age=29
)
        

"""
Funciones dentro de funciones
"""

def outer_function():
    def inner_function():
        print("Funcion interna: hola, python!")
    inner_function()
outer_function()

"""
Funciones del lenguaje (built-in)
"""
print (len("Dago977"))
print (type(29))
print ("Dago977".upper())

"""
Variables locales y globales
"""
global_var="Python"

def hello_python():
    local_var="Hola"
    print (f"{local_var},{global_var}!") 

print (global_var)
#print (local_var) No se puede acceder desde fuera de la función
hello_python()   

"""
Extra
"""
def print_numbers(text_1, text_2)->int:
    count = 0
    for number in range (1,101):
        if number % 3 ==0 and number % 5 ==0:
            print (text_1+text_2)
        elif number % 3 ==0:
            print (text_1)
        elif number % 5 ==0:
            print (text_2)
        else:
            print (number)
            count += 1
    return count
print (print_numbers("Fizz","Buzz"))
            
    