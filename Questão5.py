#Likes = 1000 - (danoNeil * 8) - (hitsFogo * 10)
vidaSam = 100
vidaNeil = 100
hitsFogo = 0
danoNeil = 0
#Uma ação conta como se movimentar, atirar ou trocar de arma
#Neil causa 15 de dano e possui alcance ilimitado
#Neil vai para a maior distância possível em relação a Sam quando receber 3 instâncias de dano.

def distancia_Chebyschev(ponto1, ponto2):
    resultado = 0
    for a, b in zip(ponto1, ponto2):
        distancia = abs(a - b)
        resultado = max(resultado, distancia)
    return resultado

def atirar(tipoArma, distancia):
    dano = 0
    if tipoArma == "Rifle":
        if distancia == 3:
            dano = 15
        else:
            dano = 5
    elif tipoArma == "Espingarda" and distancia <= 2:
        dano = 25
    elif tipoArma == "Metralhadora" and distancia >= 4:
        dano = 15
    return dano

def teletransporte(matriz, posicaoSam):
    maiorDistancia = 0
    melhorPosicao = [0, 0]

    for i in range(6):
        for j in range(6):
            if matriz[i][j] != "I":
                posicaoAtual = [i, j]
                distancia = distancia_Chebyschev(posicaoAtual, posicaoSam)
                if distancia >= maiorDistancia:
                    maiorDistancia = distancia
                    melhorPosicao = [i, j]

    return melhorPosicao

def movimentaSam(Letra, matriz, posicaoSam, terrenoSam):
    posicaoLinha, posicaoColuna = posicaoSam
    valorSeguinte = ""

    if Letra == "W":
        if posicaoLinha != 0:
            valorSeguinte = matriz[posicaoLinha - 1][posicaoColuna]
            if valorSeguinte != "I" and valorSeguinte != "N":
                matriz[posicaoLinha][posicaoColuna] = terrenoSam
                terrenoSam = valorSeguinte
                matriz[posicaoLinha - 1][posicaoColuna] = "S"
                posicaoSam[0] = posicaoLinha - 1        
                
    elif Letra == "A":
        if posicaoColuna != 0:
            valorSeguinte = matriz[posicaoLinha][posicaoColuna - 1]
            if valorSeguinte != "I" and valorSeguinte != "N":
                matriz[posicaoLinha][posicaoColuna] = terrenoSam
                terrenoSam = valorSeguinte
                matriz[posicaoLinha][posicaoColuna - 1] = "S"
                posicaoSam[1] = posicaoColuna - 1    

    elif Letra == "S":
        if posicaoLinha != 5:
            valorSeguinte = matriz[posicaoLinha + 1][posicaoColuna]
            if valorSeguinte != "I" and valorSeguinte != "N":
                matriz[posicaoLinha][posicaoColuna] = terrenoSam
                terrenoSam = valorSeguinte
                matriz[posicaoLinha + 1][posicaoColuna] = "S"
                posicaoSam[0] = posicaoLinha + 1  

    elif Letra == "D":
        if posicaoColuna != 5:
            valorSeguinte = matriz[posicaoLinha][posicaoColuna + 1]
            if valorSeguinte != "I" and valorSeguinte != "N":
                matriz[posicaoLinha][posicaoColuna] = terrenoSam
                terrenoSam = valorSeguinte
                matriz[posicaoLinha][posicaoColuna + 1] = "S"
                posicaoSam[1] = posicaoColuna + 1   

    return terrenoSam

def encontraIndexNeil(matriz):
    indexNeil = []
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == "N":
                indexNeil = [i, j]
    return indexNeil

def encontraIndexSam(matriz):
    indexSam = []
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == "S":
                indexSam = [i, j]
    return indexSam

quantidadeAcoesSam = 0

print("Sam: Mas que lugar é esse aqui?")
print("Dollman: WASD... Num exclusivo de PS5? Ah, fala sério!")
print()
matriz = []
for i in range(6):
    linha = input().split()
    matriz.append(linha)

letrasMovimentos = "WASD"

arma = "Rifle"
#Encontrar indexes das posições de Neil e Sam
entrada = ""
apareceu = False
posicaoSam = encontraIndexSam(matriz)
posicaoNeil = encontraIndexNeil(matriz)
terrenoSam = "P"
terrenoNeil = "P"
contador = 0

while vidaSam > 0 and vidaNeil > 0:

    if terrenoSam == "F":
        vidaSam -= 5
        hitsFogo += 1

    if vidaSam > 0:
        entrada = input()
        quantidadeAcoesSam += 1
        if entrada in letrasMovimentos:
            terrenoSam = movimentaSam(entrada, matriz, posicaoSam, terrenoSam)
        elif entrada == "Atirar":
            distancia = distancia_Chebyschev(posicaoSam, posicaoNeil)
            dano = atirar(arma, distancia_Chebyschev(posicaoSam, posicaoNeil))
            vidaNeil -= dano
            contador += 1

            if contador == 3 and vidaNeil > 0:
                matriz[posicaoNeil[0]][posicaoNeil[1]] = terrenoNeil
                posicaoNeil = teletransporte(matriz, posicaoSam)
                matriz[posicaoNeil[0]][posicaoNeil[1]] = "N"
                for linha in matriz:
                    print(" ".join(linha))
                contador = 0
            
        else:
            arma = entrada
            print(f"Arma trocada para {arma}.")

        if quantidadeAcoesSam == 4 and vidaNeil > 0 and vidaSam > 0:
            vidaSam = vidaSam - 15
            danoNeil += 15
            quantidadeAcoesSam = 0
            print(">>> Você recebe um disparo de Neil! <<<")
            if vidaSam <= 40 and not apareceu:
                apareceu = True
                print("Dollman: A Fragile comeu todos os criptobiontes da DHV Magalhães... Se curar não é uma opção. Tome cuidado, Sam.")

likes = 1000 - (danoNeil * 8) - (hitsFogo * 10)
if vidaSam > 0:
    print()
    print("MISSÃO COMPLETA! - Investigue a Anomalia")
    print("========================================")
    print(f"Likes recebidos: 👍 {likes}")
elif vidaNeil > 0:
    print()
    print("MISSÃO FALHOU")
    print("==============")
    print("Sam foi derrotado.")
    print("[Sua alma vaga pela Emenda, buscando reencontrar seu corpo perdido...]")
