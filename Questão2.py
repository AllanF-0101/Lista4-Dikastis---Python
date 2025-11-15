#------- Funções obrigatórias -------
def modificacao(hora_mod, hora_morte):
    return hora_mod > hora_morte

def elisson_na_lista(lista):
    return "Elisson" in lista

def joao_na_lista(lista):
    return "João Guilherme" in lista

#------- Funções opcionais -------
def pressionar(hora_mod, hora_morte, lista_de_digitais):
    print('''--- FLASHBACK: SALA DE VISITAS ---
Phoenix Wright: HOLD IT! João, não é só isso! Eu não posso te defender se você não me contar tudo. O que realmente aconteceu naquela noite?
João Guilherme: (soluço)... Certo... Eu vou contar. Não era sobre a rixa... era sobre o 'Ticket Fantasma'.
João Guilherme: Um bug impossível no sistema da faculdade. Eu criei um código que o resolvia. Era a minha chance de conseguir o estágio dos sonhos.
João Guilherme: Eu... eu confiei em Arthur. Mostrei o código a ele para uma revisão. E ele... ele o roubou. Apresentou como se fosse dele, levou todo o crédito.
João Guilherme: E o pior, Sr. Wright... eu cometi o erro de comentar sobre meu progresso com o Elisson, o 'monitor do povo'. Ele era o único, além de mim e de Arthur, que sabia da história toda. Ele observava nossa agilidade com os tickets com um sentimento sombrio! Se houver dedo dele nisso, ele certamente tentará depôr para contar do roubo do meu código por Arthur para me incriminar!
--- FIM DO FLASHBACK ---''')
    print()
    print('''Promotor Edgeworth: A lógica é simples. O acusado tinha o motivo, suas digitais estão na arma, e a perícia mostra que o arquivo do 'Ticket Fantasma' foi modificado após a morte, provando que ele permaneceu na cena do crime!
Phoenix Wright: OBJEÇÃO!''')
    print()

    tem_contradicao = modificacao(hora_mod, hora_morte)

    if tem_contradicao:
        print("Phoenix Wright: A sua lógica tem uma falha fatal, promotor! É impossível que meu cliente tenha modificado aquele arquivo!")
        print("Phoenix Wright: Pois a defesa pode provar que, no exato momento da modificação, João Guilherme estava a quilômetros de distância, comprando um café na 'Cafeteria Byte'! Temos o registro da transação e uma testemunha ocular!")
        print("Phoenix Wright: A contradição temporal, combinada com este álibi, prova apenas uma coisa: a existência de uma terceira pessoa na cena do crime!")
    
        if elisson_na_lista(lista_de_digitais):
            print("Phoenix Wright: Se meu cliente tem um álibi, quem poderia ser? Quem alteraria o arquivo do 'Ticket Fantasma' para incriminar João Guilherme?")
            print("Phoenix Wright: Só poderia ser alguém que conhecia a história... alguém que meu cliente confessou ter contado!")
            print("Phoenix Wright: A defesa descobriu que apenas UMA outra pessoa sabia da história do código... uma pessoa cujas digitais, convenientemente, também estão na arma do crime!")
            print("Phoenix Wright: A pessoa que matou Arthur Sean para eliminar um rival e incriminar o outro foi você...")
            print("Phoenix Wright: ELISSON!!!")
            print()
            print("Elisson: N-NÃÃÃÃÃOOOOO! COMO... ELE TE CONTOU?! MEU PLANO ERA PERFEITO!")
            print()
            return "INOCENTE"
        print()
        return "INOCENTE"

    elif not joao_na_lista(lista_de_digitais):
        print("Phoenix Wright: A promotoria não pode sequer provar que meu cliente tocou na arma do crime! Não há digitais dele!")
        print()
        return "INOCENTE"
    else:
        print("Phoenix Wright: (Droga... As digitais estão na arma e a linha do tempo da promotoria é sólida... Não tenho objeções...)")
        print()
        return "CULPADO"

def confiar(lista_de_digitais):
    print("(Voz da Consciência de Phoenix: Eu confiei em João... mas agora, essa 'hora da modificação' não faz sentido para mim. Não tenho como usar essa evidência!)")
    print()
    print("Promotor Edgeworth: A lógica é simples. O acusado tinha o motivo, e suas digitais estão na arma. O caso está encerrado.")
    print("Phoenix Wright: OBJEÇÃO!")
    print()
    if not joao_na_lista(lista_de_digitais):
        print("Phoenix Wright: A promotoria não pode provar que meu cliente tocou na arma do crime! Não há digitais dele!")
        print()
        return "INOCENTE"
    else:
        print("Phoenix Wright: (Droga... As digitais estão na arma e a linha do tempo da promotoria é sólida... Estou sem argumentos!)")
        print()
        return "CULPADO"

print("TRIBUNAL EM SESSÃO")
print("Juiz: Que comece o julgamento do caso em pauta.")
print()
print("Promotor Edgeworth: A promotoria está pronta, Meritíssimo.")
print("Phoenix Wright: (Lá vamos nós... A reputação do escritório está em jogo.) A defesa está pronta.")
print()
print("--- SALA DE VISITAS DO TRIBUNAL ---")
print("João Guilherme: Sr. Wright, eu juro, eu não o matei! Eu estive lá, mas... é só isso!")
print("Phoenix Wright: (Eu sinto que ele está escondendo algo... Devo pressioná-lo por mais detalhes ou confiar no que ele me disse?)")
print()

escolha_inicial = input()
print("--- DE VOLTA AO TRIBUNAL ---")
print("Juiz: Promotoria, apresente as evidências.")
print("Promotor Edgeworth: A promotoria acusa este homem pelo crime de assassinato...")
print("Promotor Edgeworth: ...João Guilherme!")
print("Promotor Edgeworth: Comecemos com a evidência virtual chave, o registro da última modificação no computador da vítima.")
hora_modificacao = int(input())

print("Promotor Edgeworth: E, de acordo com o legista, a hora exata da morte.")
hora_morte = int(input())

print("Promotor Edgeworth: Finalmente, a prova irrefutável. O relatório de digitais da arma do crime, o troféu.")
numero_digitais = int(input())

print("Promotor Edgeworth: Que o escrivão leia os nomes encontrados na arma...")
lista_digitais = []

for i in range(numero_digitais):
    nome_digital = input()
    lista_digitais.append(nome_digital)
print()
print("ARGUMENTOS FINAIS")
print()
if escolha_inicial == "pressionar":
    veredito = pressionar(hora_modificacao, hora_morte, lista_digitais)
elif escolha_inicial == "confiar":
    veredito = confiar(lista_digitais)

print("Juiz: ...Compreendo. Após analisar todas as evidências e os argumentos...")
print(f"Juiz: O veredito para o caso de João Guilherme é: {veredito}!")
print()
if escolha_inicial == "pressionar" and veredito == "INOCENTE" and modificacao(hora_modificacao, hora_morte) and elisson_na_lista(lista_digitais):
    print("Juiz: Que esta corte jamais esqueça o dia em que a verdade foi revelada contra todas as probabilidades.")
if veredito == "INOCENTE":
    print("A reputação do escritório Fey & Co. continua impecável.")
else:
    print("Edgeworth... Você ainda não venceu o debate final.")