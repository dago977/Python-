"""
Operaciones 
"""
s1="Hola"
s2="Python"
# Concatenación
print(s1+","+s2+"!")

#Repetición
print (s1*3)
#Indexación
print (s1[0]+ s1[1]+s1[2]+s1[3])

#Longuitud 
print (len(s2))

#Silicing (Porción)
print(s2[2:6])
print(s2[2:])
print(s2[0:2])
print(s2[:2])

# Busqueda 
print ("a" in s1)
print ("i" in s1)

# Reemplazo
print(s1.replace("o","a"))

# División 
print(s2.split("t"))