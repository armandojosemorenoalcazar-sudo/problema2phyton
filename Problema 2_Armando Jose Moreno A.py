# Programa Restaurante - Problema 2

# 1. Arreglo con el menu
platos =["Bandeja paisa", "pollo asado", "Hamburguesa", "pizza", "Sancocho"]
precios =[25000, 20000, 18000, 22000, 15000]

# 2. Donde se guarda lo que pide el cliente
pedido = []
total = 0

print("Bienvenido al restaurante")

# 3. Ciclo para que pueda pedir varias veces
while True:
    print("\n--- MENU ---")
    for i in range(len(platos)):
        print(i + 1, ".", platos[i], "- $", precios[i])

    print("0. Terminar pedido")
    opcion = int(input("Escoja el numero del plato que desea:"))

    if opcion == 0:
        break
    elif opcion >= 1 and opcion <= 5:
        pedido.append(platos[opcion - 1 ]) 
        total = total + precios[opcion - 1]
        print("Usted pidio:", platos[opcion - 1]) 
    else:
        print("Opcion no valida, intente de nuevo")

# 4. Mostrar el resultado final 
print("\n--- SU PEDIDO FINAL ---")
for p in pedido:
    print("-", p)

print("Total a pagar: $", total) 
print("Gracias por su pedido")


