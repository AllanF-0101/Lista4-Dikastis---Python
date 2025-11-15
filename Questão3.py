def great_sword(ataque, lista_vidas):
    if ataque == "Golpe Carregado":
        lista_vidas[3] = lista_vidas[3] - 165
    elif ataque == "Corte Largo":
        lista_vidas[3] = lista_vidas[3] - 120
    elif ataque == "Divisor de Mundos":
        lista_vidas[3] = lista_vidas[3] - 200
    return lista_vidas

def fuzi_arco(ataque, lista_vidas):
    if ataque == "Tiro Carregado":
        lista_vidas[3] = lista_vidas[3] - 90
    elif ataque == "Bala de Penetração":
        lista_vidas[3] = lista_vidas[3] - 120
    elif ataque == "Tiro Devastador":
        lista_vidas[3] = lista_vidas[3] - 150
    return lista_vidas

def glaive_inseto(ataque, lista_vidas):
    if ataque == "Corte Aéreo":
        lista_vidas[3] = lista_vidas[3] - 100
    elif ataque == "Descida Carregada":
        lista_vidas[3] = lista_vidas[3] - 120
    elif ataque == "Kinseto":
        cor = input()
        if cor == "Vermelho":
            lista_vidas[3] = lista_vidas[3] - 40
        elif cor == "Amarelo":
            lista_vidas[3] = lista_vidas[3] - 15
        elif cor == "Verde":
            lista_vidas[2] = lista_vidas[2] + 40
    return lista_vidas

def fatalis(ataque, lista_vidas, lista_status):
    if ataque == "Mar de Chamas Negras":
        for i in range(3):
            if lista_status[i] == "Desprotegido":
                lista_vidas[i] = 0

    else:
        if ataque == "Ataque com Cauda":
            for i in range(3):
                lista_vidas[i] = lista_vidas[i] - 55
        elif ataque == "Bola de Fogo":
            for i in range(3):
                lista_vidas[i] = lista_vidas[i] - 65
    
    return lista_status, lista_vidas

status_caçadores = ["desprotegido", "desprotegido", "desprotegido"]

#Caçador1, Caçador2, Caçador3, Fatalis
todas_as_vidas = [200, 200, 200, 1800]

print("Hora de Lutar contra a Historia!")
print()
açao_caçador_fuzi_arco=""
açao_caçador_glaive_inseto=""
açao_caçador_great_sword=""
açao_fatalis=""

for _ in range(1, 5):
    if todas_as_vidas[0] > 0:
        açao_caçador_great_sword = input()
        great_sword(açao_caçador_great_sword, todas_as_vidas)

    if todas_as_vidas[1] > 0:
        açao_caçador_glaive_inseto = input()
        glaive_inseto(açao_caçador_glaive_inseto, todas_as_vidas)

    if todas_as_vidas[2] > 0:
        açao_caçador_fuzi_arco = input()
        fuzi_arco(açao_caçador_fuzi_arco, todas_as_vidas)

    if todas_as_vidas[3] > 0 and (todas_as_vidas[0] > 0 or todas_as_vidas[1] > 0 or todas_as_vidas[2] > 0):
        açao_fatalis = input()
        if açao_fatalis == "Mar de Chamas Negras":
            status_caçadores[0] = input()
            status_caçadores[1] = input()
            status_caçadores[2] = input()
        fatalis(açao_fatalis, todas_as_vidas, status_caçadores)

if todas_as_vidas[3] <= 0:
    print("Eu não acredito, vocês conseguiram!")
    print("Obrigado caçadores! O mundo está salvo.")
else:
    print("O Fatalis conseguiu sobreviver ao combate...")
    print("O mundo corre perigo!")

