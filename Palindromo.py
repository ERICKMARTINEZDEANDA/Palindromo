#Palindromo

#Revisa si una frase, palabra o número es palindromo de 3 formas distintas con un menú por consola

#Autores: ERICK ANDRE MARTINEZ DE ANDA

#Version 1

#Ejemplo de frase: "A man, a plan, a canal: Panama"

def palindromo1(frase):
	frase = frase.translate(str.maketrans("", "", " ,.:"))	#Borramos caracteres especiales
	frase = frase.lower()	#Volvemos a todas minúsculas
	es_palindromo = frase == frase[::-1]	#Revisa si es palindromo
	print("Es palindromo: ", es_palindromo)

def palindromo2(frase):
	#Se eliminan los caracteres especiales
	frase = frase.replace(" ", "")
	frase = frase.replace(",", "")
	frase = frase.replace(":", "")
	frase = frase.replace(".", "")
	#Se vuelve todo en minusculas
	frase = frase.lower()
	reversa = frase	#Creamos la variable reversa
	reversa = list(reversa)	#La transformamos en lista
	reversa.reverse()	#La volteamos
	if list(frase) == reversa:	#Evaluamos
		print("Es palindromo")
	else:
		print("No es palindromo")

def palindromo3(frase):
	frase = frase.translate(str.maketrans("", "", " ,.:"))	#Borramos caracteres especiales
	frase = frase.lower()	#Volvemos a todas minúsculas
	frase_invertida = frase[::-1]
	if frase_invertida == frase:
		print("Es palindromo")
	else:
		print("No es palindromo")

def menu():
	print("1.	Método 1")
	print("2. 	Método 2")
	print("3.	Método 3")

	
	entrada = input("Elige una opción: 	")
	match entrada:
		case "1":
			print("Método 1")
			palindromo1(frase)
		case "2":
			print("Método 2")
			palindromo2(frase)
			
		case "3":
			print("Método 3")
			palindromo1(frase)
			
		case _ :
			print("Error, intenta de nuevo")
			print("")
			menu()

i=0
while i == 0:
	frase  = input("Escribe una frase: ")
	menu()
	print("")
	






