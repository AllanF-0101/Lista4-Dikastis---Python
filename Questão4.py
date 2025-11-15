#Dano Final = (Poder do Ataque - (Defesa do Defensor / 2)) * Multiplicador de Tipo
#Ordem de cada coisa na lista:
#Nome, Tipo do Pokemon, HP, Defesa, Nome do Ataque, Poder do Ataque, Tipo do Ataque, Velocidade

def calcula_dano(poderAtaque, defesa, tipoDoAtaque, tipoDefensor, nomeAtaque):
    danoTotal = 0
    multiplicador = 1
    if tipoDoAtaque == "fogo":
        if tipoDefensor == "agua":
            print(f"{nomeAtaque} não é muito efetivo...")
            multiplicador = 0.5
        elif tipoDefensor == "grama":
            print(f"{nomeAtaque} é super efetivo!")
            multiplicador = 2
    elif tipoDoAtaque == "agua":
        if tipoDefensor == "fogo":
            print(f"{nomeAtaque} é super efetivo!")
            multiplicador = 2
        elif tipoDefensor == "grama" or tipoDefensor == "eletrico":
            print(f"{nomeAtaque} não é muito efetivo...")
            multiplicador = 0.5
    elif tipoDoAtaque == "grama":
        if tipoDefensor == "fogo":
            print(f"{nomeAtaque} não é muito efetivo...")
            multiplicador = 0.5
        elif tipoDefensor == "agua":
            print(f"{nomeAtaque} é super efetivo!")
            multiplicador = 2
    elif tipoDoAtaque == "eletrico":
        if tipoDefensor == "agua":
            print(f"{nomeAtaque} é super efetivo!")
            multiplicador = 2
    danoTotal = (poderAtaque - (defesa/2)) * multiplicador
    if danoTotal < 1:
        danoTotal = 1
    return int(danoTotal)

#Pokemons dos oponentes
def oponentes(escolha):
    escolha = escolha.capitalize()
    Lorelei = [
        ["Lapras", "agua", 220, 50, "Raio de Gelo", 60, "agua", 60],
        ["Blastoise", "agua", 180, 55, "Hidro Bomba", 65, "agua", 78],
        ["Victreebel", "grama", 160, 40, "Folha Navalha", 55, "grama", 70],
        ["Ninetales", "fogo", 170, 45, "Lança-chamas", 60, "fogo", 100]
    ]

    Bruno = [
        ["Charizard", "fogo", 190, 40, "Presa de Fogo", 70, "fogo", 100],
        ["Arcanine", "fogo", 180, 50, "Velocidade Extrema", 60, "fogo", 95],
        ["Kingler", "agua", 170, 60, "Caranguejo Martelo", 65, "agua", 75],
        ["Jolteon", "eletrico", 150, 35, "Choque do Trovão", 55, "eletrico", 130]
    ]

    Agatha = [
        ["Venusaur", "grama", 180, 50, "Raio Solar", 70, "grama", 80],
        ["Vileplume", "grama", 160, 45, "Pó do Sono", 50, "grama", 50],
        ["Raichu", "eletrico", 160, 40, "Investida Trovão", 65, "eletrico", 110],
        ["Poliwrath", "agua", 190, 55, "Soco Dinâmico", 60, "agua", 70]
    ]

    Lance = [
        ["Electabuzz", "eletrico", 180, 45, "Soco de Trovão", 75, "eletrico", 105],
        ["Jolteon", "eletrico", 170, 35, "Onda de Trovão", 60, "eletrico", 130],
        ["Exeggutor", "grama", 160, 40, "Bomba de Semente", 65, "grama", 55],
        ["Magmar", "fogo", 175, 40, "Giro de Fogo", 55, "fogo", 93]
    ]
    if escolha == "Lorelei":
        return Lorelei
    elif escolha == "Bruno":
        return Bruno
    elif escolha == "Agatha":
        return Agatha
    else:
        return Lance
    
def inicio_combate(pokemonsJogador, pokemonsOponente):
    indiceJogador = 0
    indiceOponente = 0
    pokemonsDerrotadosJogador = 0
    pokemonsDerrotadosOponente = 0

    pokemons_lado_oponente = 4
    pokemons_lado_jogador = 4

    Turno = 0
    Rodada = 1
    hp_max_jogador = []
    for p in pokemonsJogador:
        hp_max_jogador.append(int(p[2]))
    hp_max_oponente = []
    for p in pokemonsOponente:
        hp_max_oponente.append(int(p[2]))

    while pokemons_lado_oponente > 0 and pokemons_lado_jogador > 0:
        vidaMaxJogador = hp_max_jogador[indiceJogador]
        vidaMaxOponente = hp_max_oponente[indiceOponente]
        pokemonJogadorAtualNome = pokemonsJogador[indiceJogador][0]
        pokemonOponenteAtualNome= pokemonsOponente[indiceOponente][0]

        
        #No final do código colocar condição para analisar qual pokemon foi derrotado e assim chamar o próximo,
        #do jogador ou do oponente.
        #Fazer a verificação de vida do oponente, para caso seja menor do que zero, oponente não leva mais dano.
        print(f"--- Rodada {Rodada} ---")
        print(f"{pokemonJogadorAtualNome}, eu escolho você!")
        print(f"{pokemonOponenteAtualNome}, vai!")
        print("--------------------")

        while int(pokemonsJogador[indiceJogador][2]) > 0 and int(pokemonsOponente[indiceOponente][2]) > 0:
            Turno += 1

            print()
            print(f"-- Turno {Turno} --")
            
            jogadorAtacaPrimeiro = int(pokemonsJogador[indiceJogador][-1]) >= int(pokemonsOponente[indiceOponente][-1]) #Verifica qual o mais rápido
            if jogadorAtacaPrimeiro:
                print()
                print(f"{pokemonsJogador[indiceJogador][0]} usa {pokemonsJogador[indiceJogador][4]}!")

                DanoJogador = calcula_dano(int(pokemonsJogador[indiceJogador][5]), int(pokemonsOponente[indiceOponente][3]), pokemonsJogador[indiceJogador][6].strip(), pokemonsOponente[indiceOponente][1].strip(), pokemonsJogador[indiceJogador][4].strip())
                
                hp_atual = int(pokemonsOponente[indiceOponente][2])
                novo_hp = hp_atual - DanoJogador
                if novo_hp < 0:
                    novo_hp = 0

                pokemonsOponente[indiceOponente][2] = str(novo_hp)

                print(f"Causou {DanoJogador} de dano. HP de {pokemonsOponente[indiceOponente][0]} agora é {novo_hp}/{vidaMaxOponente}.")

                if int(pokemonsOponente[indiceOponente][2]) > 0:
                    print()
                    print(f"{pokemonsOponente[indiceOponente][0].strip()} do oponente usa {pokemonsOponente[indiceOponente][4].strip()}!")
                    DanoOponente = calcula_dano(int(pokemonsOponente[indiceOponente][5]), int(pokemonsJogador[indiceJogador][3]), pokemonsOponente[indiceOponente][6].strip(), pokemonsJogador[indiceJogador][1].strip(), pokemonsOponente[indiceOponente][4].strip())
                    
                    hp_atual_jogador = int(pokemonsJogador[indiceJogador][2])
                    novo_hp_jogador = hp_atual_jogador - DanoOponente
                    if novo_hp_jogador < 0:
                        novo_hp_jogador = 0
                    pokemonsJogador[indiceJogador][2] = str(novo_hp_jogador)

                    print(f"Causou {DanoOponente} de dano. HP de {pokemonsJogador[indiceJogador][0].strip()} agora é {novo_hp_jogador}/{vidaMaxJogador}.")

            else:
                print()
                print(f"{pokemonsOponente[indiceOponente][0]} do oponente usa {pokemonsOponente[indiceOponente][4]}!")

                DanoOponente = calcula_dano(int(pokemonsOponente[indiceOponente][5]), int(pokemonsJogador[indiceJogador][3]), pokemonsOponente[indiceOponente][6].strip(), pokemonsJogador[indiceJogador][1].strip(), pokemonsOponente[indiceOponente][4].strip())
                
                hp_atual_jogador = int(pokemonsJogador[indiceJogador][2])
                novo_hp_jogador = hp_atual_jogador - DanoOponente
                if novo_hp_jogador < 0:
                    novo_hp_jogador = 0
                        
                pokemonsJogador[indiceJogador][2] = str(novo_hp_jogador)
                print(f"Causou {DanoOponente} de dano. HP de {pokemonsJogador[indiceJogador][0].strip()} agora é {novo_hp_jogador}/{vidaMaxJogador}.")            
                if int(pokemonsJogador[indiceJogador][2]) > 0:
                    print()
                    print(f"{pokemonsJogador[indiceJogador][0].strip()} usa {pokemonsJogador[indiceJogador][4].strip()}!")

                    DanoJogador = calcula_dano(int(pokemonsJogador[indiceJogador][5]), int(pokemonsOponente[indiceOponente][3]), pokemonsJogador[indiceJogador][6].strip(), pokemonsOponente[indiceOponente][1].strip(), pokemonsJogador[indiceJogador][4].strip())
                    hp_atual = int(pokemonsOponente[indiceOponente][2])
                    novo_hp = hp_atual - DanoJogador
                    if novo_hp < 0:
                        novo_hp = 0
                    pokemonsOponente[indiceOponente][2] = str(novo_hp)

                    print(f"Causou {DanoJogador} de dano. HP de {pokemonsOponente[indiceOponente][0]} agora é {novo_hp}/{vidaMaxOponente}.")
        Turno = 0
        Rodada += 1
        if int(pokemonsJogador[indiceJogador][2]) <= 0:
            print()
            print(f"{pokemonsJogador[indiceJogador][0]} foi derrotado!")
            pokemonsDerrotadosJogador += 1
            pokemons_lado_jogador -= 1
            indiceJogador += 1
        else:
            print()
            print(f"{pokemonsOponente[indiceOponente][0]} do oponente foi derrotado!")
            pokemonsDerrotadosOponente += 1
            pokemons_lado_oponente -= 1
            indiceOponente += 1

        print()
        print("--------------------")
        print()
        print(f"Placar: {pokemonsDerrotadosOponente} X {pokemonsDerrotadosJogador}")
        print()
    if pokemonsDerrotadosOponente == 4:
        print("========================================")
        print("Parabéns! Você venceu a batalha Pokémon!")
        print("========================================")
    elif pokemonsDerrotadosJogador == 4:
        print('========================================')
        print('Que pena! Você foi derrotado.')
        print('========================================')

#Função principal
def main():
    print("Hora de montar seu time Pokémon!")
    print()
    lista_informacoes = []

    for _ in range(4):
        pokemons = input().split(" - ")
        for i in range(len(pokemons)):
            pokemons[i] = pokemons[i].strip()
        lista_informacoes.append(pokemons)
    print("Qual membro da Elite Four você deseja enfrentar?")
    print()
    oponente = input()
    pokemons_oponente = oponentes(oponente)
    print("====================")
    print("A BATALHA VAI COMEÇAR!")
    print("====================")
    print()
    inicio_combate(lista_informacoes, pokemons_oponente)

main()