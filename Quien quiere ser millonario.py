# ============================================
# JUEGO: ¿QUIÉN QUIERE SER MILLONARIO?
# Listas paralelas, ciclos, condicionales y match/case
# ============================================

preguntas = [
    "1. ¿Cuál es el planeta más grande del Sistema Solar?",
    "2. ¿En qué año llegó el ser humano a la Luna por primera vez?",
    "3. ¿Cuál es el lenguaje de programación conocido por su sintaxis con indentación?",
    "4. ¿Cuál es el océano más grande de la Tierra?",
    "5. ¿Quién escribió 'Cien años de soledad'?",
    "6. ¿Cuál es el símbolo químico del oro?",
    "7. ¿Cuántos lados tiene un hexágono?",
    "8. ¿Cuál es el río más largo del mundo según la mayoría de clasificaciones?",
    "9. ¿En qué continente se encuentra Egipto?",
    "10. ¿Qué estructura de datos en Python guarda elementos ordenados y permite duplicados?"
]

# Cada elemento tiene las 4 opciones: A, B, C, D
opciones = [
    ["A) Marte", "B) Júpiter", "C) Saturno", "D) Venus"],
    ["A) 1965", "B) 1969", "C) 1972", "D) 1959"],
    ["A) C++", "B) Java", "C) Python", "D) Assembly"],
    ["A) Atlántico", "B) Índico", "C) Ártico", "D) Pacífico"],
    ["A) Mario Vargas Llosa", "B) Gabriel García Márquez", "C) Jorge Luis Borges", "D) Pablo Neruda"],
    ["A) Ag", "B) Fe", "C) Au", "D) Pb"],
    ["A) Cinco", "B) Seis", "C) Ocho", "D) Diez"],
    ["A) Nilo", "B) Amazonas", "C) Danubio", "D) Misisipi"],
    ["A) Asia", "B) Europa", "C) África", "D) Oceanía"],
    ["A) Diccionario", "B) Conjunto (set)", "C) Lista", "D) Tupla única"]
]

# Letra correcta para cada pregunta
respuestas = ["B", "B", "C", "D", "B", "C", "B", "B", "C", "C"]

# Escala de premios por pregunta (1 a 10)
premios = [
    100000,
    250000,
    500000,
    1000000,
    2500000,
    5000000,
    10000000,
    25000000,
    50000000,
    100000000
]

comodin_5050 = True
comodin_amigo = True
premio_actual = 0
seguro = 0  # Premio asegurado si falla después de la pregunta 5

print("====================================================")
print("      BIENVENIDO A ¿QUIÉN QUIERE SER MILLONARIO?     ")
print("====================================================")
jugador = input("Ingresa tu nombre: ")
print(f"\n¡Suerte, {jugador}! Responde con A, B, C o D, o usa un comodín.")

perdio = False

for i in range(len(preguntas)):
    print(f"\n----------------------------------------------------")
    print(f"Pregunta {i + 1} de {len(preguntas)} | Premio en juego: ${premios[i]:,}")
    print(f"Premio acumulado actual: ${premio_actual:,}")
    print(f"----------------------------------------------------")
    print(preguntas[i])

    # Copia visible de opciones para poder ocultar 2 si usan 50/50
    opciones_visibles = [
        opciones[i][0],
        opciones[i][1],
        opciones[i][2],
        opciones[i][3]
    ]

    while True:
        for j in range(len(opciones_visibles)):
            if opciones_visibles[j] != "":
                print("  ", opciones_visibles[j])

        print("\nComodines disponibles:")
        if comodin_5050:
            print("  [1] 50/50 (elimina dos opciones incorrectas)")
        else:
            print("  [1] 50/50 (ya usado)")

        if comodin_amigo:
            print("  [2] Llamar a un amigo")
        else:
            print("  [2] Llamar a un amigo (ya usado)")

        seleccion = input("\nTu respuesta (A, B, C, D) o comodín (1, 2): ").strip().upper()

        match seleccion:
            case "1":
                if comodin_5050:
                    comodin_5050 = False
                    eliminadas = 0
                    for j in range(len(opciones_visibles)):
                        letra_opcion = opciones_visibles[j][0]
                        if letra_opcion != respuestas[i] and eliminadas < 2:
                            opciones_visibles[j] = ""
                            eliminadas = eliminadas + 1
                    print("\n-> ¡Comodín 50/50 activado! Se eliminaron dos opciones incorrectas.")
                else:
                    print("\n-> Ya utilizaste el comodín 50/50.")

            case "2":
                if comodin_amigo:
                    comodin_amigo = False
                    print("\n-> Llamando a tu amigo...")
                    # Sugiere la opción correcta disponible
                    for j in range(len(opciones_visibles)):
                        if opciones_visibles[j] != "" and opciones_visibles[j][0] == respuestas[i]:
                            print(f"   Amigo dice: 'Estoy casi seguro de que es {opciones_visibles[j]}'.")
                            break
                else:
                    print("\n-> Ya utilizaste el comodín Llamar a un amigo.")

            case "A" | "B" | "C" | "D":
                # Verifica que la opción elegida no haya sido eliminada por 50/50
                indice_letra = -1
                if seleccion == "A":
                    indice_letra = 0
                elif seleccion == "B":
                    indice_letra = 1
                elif seleccion == "C":
                    indice_letra = 2
                elif seleccion == "D":
                    indice_letra = 3

                if opciones_visibles[indice_letra] == "":
                    print("\n-> Esa opción fue eliminada con el 50/50. Elige otra.")
                else:
                    break

            case _:
                print("\n-> Entrada no válida. Escribe A, B, C, D, 1 o 2.")

    if seleccion == respuestas[i]:
        premio_actual = premios[i]
        print(f"\n¡CORRECTO! Acumulas ${premio_actual:,}.")
        if i == 4:  # Al completar la pregunta 5 asegura el premio de la 5
            seguro = premio_actual
            print(f"*** ¡Has alcanzado tu colchón seguro de ${seguro:,}! ***")
    else:
        print(f"\n¡INCORRECTO! La respuesta correcta era {respuestas[i]}.")
        perdio = True
        break

print("\n====================================================")
if not perdio:
    print(f"¡FELICITACIONES, {jugador}! Ganaste el premio mayor: ${premio_actual:,}")
else:
    print(f"Fin del juego, {jugador}. Te llevas: ${seguro:,}")
print("====================================================")