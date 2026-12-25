from datetime import date
ano_de_nacimiento = int(input("Ingrese su año de nacimiento: "))
ano_actual = date.today().year
edad = ano_actual - ano_de_nacimiento
print(f"Usted va a cumplir {edad} años.")