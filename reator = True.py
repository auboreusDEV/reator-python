reator = True
energia = 100
nave = True

estado = ""
ultimo_estado = ""

while nave and reator:

    # define o estado baseado na energia
    if energia >= 90:
        estado = "normal"
        energia -= 5

    elif energia >= 50:
        estado = "baixo"
        energia -= 10

    elif energia >= 20:
        estado = "critico"
        energia -= 15

    elif energia > 0:
        estado = "emergencia"
        energia -= 5

    else:
        estado = "offline"

    # só mostra quando o estado muda
    if estado != ultimo_estado:

        if estado == "normal":
            print("energia suficiente, nave em estado normal")

        elif estado == "baixo":
            print("energia baixa, nave em estado baixo")

        elif estado == "critico":
            print("energia crítica, nave em estado crítico")

        elif estado == "emergencia":
            print("energia crítica, nave em emergência")

        elif estado == "offline":
            print("energia esgotada, nave desligada")

        ultimo_estado = estado

    print("energia restante:", energia)

    # desligar sistema
    if estado == "offline":
        reator = False
        nave = False

print("fim do programa")