vida = 100
#Função de Ataque
def attack(x, vida):
    if x == "Você não tem o que é necessário para escalar.":
        print("Eu nunca vou conseguir chegar ao topo :(")
        return vida - 20
    elif x == "NÓS NUNCA DEVERÍAMOS TER SAÍDO DE CASA! VAMOS MORRER NESSA MONTANHA!":
        print("NAAÃO EU NUNCA DEVERIA TER INVENTADO DE ESCALAR ESSA MONTANHA!")
        return vida - 50
    else:
        return vida
#Função de Reação
def reacoes(y, vida):
    respiracao = 0
    if y == "Calma Badeline, nós vamos conseguir.":
        return vida + 25
    elif y == "Eu sei que somos capazes! Vamos em frente!":
        respiracao = int(input())
        return vida + (respiracao * 10)
    elif y == "Madeline, nós estamos com você. Continue!":
        return vida + 60
    else:
        return vida

vida_maior150 = False
vida_menor0 = False
while not vida_maior150 and not vida_menor0:
    ataque = input()
    vida = attack(ataque, vida)
    if vida <= 0:
        vida_menor0 = True
    if not vida_menor0:
        reacao = input()
        vida = reacoes(reacao, vida)
        if vida >= 150:
            vida_maior150 = True

if vida >= 150:
    print("Madeline chegou ao topo! Ela se senta em um banco para descansar e apreciar a vista.")
elif vida <= 0:
    print("Madeline e Badeline não conseguiram se entender... parece que elas nunca vão ver a cidade de cima.")