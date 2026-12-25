from datetime import date
year_of_birth = int(input("Ingrese su año de nacimiento: "))
current_year = date.today().year
age = current_year - year_of_birth
print(f"Usted va a cumplir {age} años.")