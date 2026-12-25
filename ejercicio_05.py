valor_de_la_cuenta = float(input("Ingrese el valor total de la cuenta: "))
numero_de_personas = int(input("Ingrese el numero de personas para dividir la cuenta: "))
porcentaje_de_propina = 10
total_con_propina = valor_de_la_cuenta + (valor_de_la_cuenta * porcentaje_de_propina/100)
pago_por_persona = total_con_propina/numero_de_personas
print(f"El valor total de la cuenta es de {total_con_propina:.2f}" f" e incluye una propina del {porcentaje_de_propina}%" f" y cada persona debe pagar {pago_por_persona:.2f}")