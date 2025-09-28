"""calculadora de propinas: monto total de propina"""

cuenta_inicial = 50.25
propina_pagar = cuenta_inicial*0.05
num_de_personas = 10

total = cuenta_inicial + propina_pagar + num_de_personas
total_cada_persona = total/num_de_personas

print("CALCULADORA DE PROPINAS")

print("CALCULADORA DE PROPINAS")
print(f"Monto total con propina: S/. {total:.2f}")
print(f"Cada persona debe pagar: S/. {total_cada_persona:.2f}")

if total_cada_persona > 100:
    print("¡Advertencia! El monto por persona supera los S/. 100")