""""
Operadores y estructuras de control
"""
# Operadores aritméticos
sum = 10 + 3
print (sum)
print(f"Suma:10+3={10+3}")
print(f"resta:10-3={10-3}")
print(f"multiplicacion:10*3={10*3}")
print(f"division:10/3={10/3}")
print(f"modulo:10%3={10%3}")
print(f"exponente:10**3={10**3}")
print(f"division entera:10//3={10//3}")

# Operadores de comparación

print(f"igualdad: 10==3 es {10==3}")
print(f"desigualdad: 10 !=3 es {10!=3}")
print(f"Mayor que: 10>3 es {10>3}")
print(f"Menor que: 10<3 es {10<3}")
print(f"Mayor o igual que: 10>=10 es {10>=10}")
print(f"Menor o igual que: 10<=3 es {10<=3}")

#Operadores Lógicos 
print (f"AND &&: 10 + 3 == 13 and 5-1 == 4 es{10+3==13 and 5-1==4}") 
print (f"OR ||: 10 + 3 == 13 or 5-1 == 4 es {10+3==14 or 5-1==4}")
print (f"NOT !: not 10 + 3 == 14 es {not 10+3==14}")

#Operadores de asignación 
my_number = 11 # asignación
print (my_number)
my_number += 1 # suma y asignación
print (my_number)
my_number -= 1 # resta y asignación
print (my_number)
my_number *= 2 # multiplicación y asignación
print (my_number)
my_number /= 2 # división y asignación
print (my_number)
my_number %= 2 # módulo y asignación
print (my_number)
my_number **= 1 # exponente y asignación
print (my_number)
my_number //= 1 #  division entera y asignación
print (my_number)

# Operadores de identidad
my_new_number = my_number
print (f"my_number is my_new_number es {my_number is my_new_number}")
print (f"my_number is not  my_new_number es {my_number is not my_new_number}")

# Operadores de pertenencia
print (f"'u' in 'dago977'= {'u'in 'dago977'}")
print (f"'b'not in 'dago977'= {'b' not in 'dago977'}")

# Operadores de bit
a=10 # 1010
b=3 # 0011
print (f"AND: 10 & 3 = {10 & 3}") # 0010
print (f"OR: 10 | 3 = {10 | 3 }") # 1011
print (f"XOR: 10 ^ 3 = {10 ^ 3}") # 1001
print (f"NOT: ~10 = {~10}") # ~x  =  -(x + 1)
print (f"Desplazamiento a la derecha: 10 >> 2 = {10 >> 2}") # 0010 |x >> n → divide entre 2ⁿ usando división entera (//)
print (f"Desplazamiento a la izquierda: 10 << 2 = {10 << 2 }") # 101000101 | x << n → multiplica por 2ⁿ

# condicionales
my_string = "dago977"
if my_string == "dago977":
    print ("my_string es:'dago977'")
elif my_string == "Dago":
    print ("my_string es:'Dago'")
else :
    print ("my_string no es ni dago977 ni Dago")
    
# Iterativas
for i in range (11):
    print (i)

i = 0
while i <=10:
    print (i)
    i += 1
# Manejo de excepciones
try:    
    print (10/0)

except:
    print ("Se ha producido un error")
    
finally: 
    print ("Ha finalizado el manejo de excepciones")
"""
Extra Ejercicio 
"""
# Imprime los números pares entre 10 y 55, excepto el 16, y que no sean multiplos de 3
for number in range (10,56):
    if number % 2 ==0 and number !=16 and number %3 !=0:
        print (f"{number} es par")
    
