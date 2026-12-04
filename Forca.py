tentativas = 6
let_errada = []
let_certa = []

secretM = 'ABROSIA'
secretF = 'MONZA'
secretC = 'SKYLINE'

forca = [
    """
     _______
    |/      |
    |      (_)
    |      \|/
    |       |
    |      / \\
    |
    =========
    """,
    """
     _______
    |/      |
    |      (_)
    |      \|/
    |       |
    |      / 
    |
    =========
    """,
    """
     _______
    |/      |
    |      (_)
    |      \|/
    |       |
    |      
    |
    =========
    """,
    """
     _______
    |/      |
    |      (_)
    |      \|
    |       |
    |      
    |
    =========
    """,
    """
     _______
    |/      |
    |      (_)
    |       |
    |       |
    |      
    |
    =========
    """,
    """
     _______
    |/      |
    |      (_)
    |      
    |       
    |      
    |
    =========
    """,
    """
     _______
    |/      |
    |      
    |      
    |       
    |      
    |
    =========
    """
]

print('Jogo da Forca do grupo ( C EM PAPEL )')

cmc = input('Vamos começar? (s/n)\n').lower()
if cmc != 's':
    print('Encerrando o jogo.')
else:
    print(' 1 - MITOLOGIA GREGA')
    print(' 2 - PISTA F1')
    print(' 3 - CARRO')
    print('Bem-vindos ao Jogo da Forca e boa sorte!!!!')
    cat = int(input('Digite a categoria desejada:\n'))
    if cat == 1:
        segredo = secretM
    elif cat == 2:
        segredo = secretF
    elif cat == 3:
        segredo = secretC
    else:
        print('Categoria inválida!!')
        exit()

    segredo = segredo.upper()
    progresso = []
    i = 0
    while i < len(segredo):
        progresso.append('_')
        i += 1

    venceu = 0

    while tentativas > 0:
        print(forca[6 - tentativas])
        if cat == 1 :
            print('a dica e : Era o alimento dos deuses do Olimpo')
        if cat == 2 :
            print('a dica e : Cidade italiana famosa por corridas de Fórmula 1')
        if cat == 3 :
            print('a dica e : É um carro esportivo japonês icônico.')
        print('Palavra: ', end=' ')

        i = 0
        while i < len(progresso):
            print(progresso[i], end=' ')
            i += 1
        print()

        print('Letras erradas: ', end='')
        i = 0
        while i < len(let_errada):
            print(let_errada[i], end=' ')
            i += 1
        print()

        palpite = input('Digite uma letra ou a palavra inteira:\n').upper()

        ja_tentou = 0
        i = 0
        while i < len(let_certa):
            if let_certa[i] == palpite:
                ja_tentou = 1
            i += 1
        i = 0
        while i < len(let_errada):
            if let_errada[i] == palpite:
                ja_tentou = 1
            i += 1

        if ja_tentou == 1:
            print('Você já tentou essa letra.')
        else:
            if len(palpite) == 1:
                acertou = 0
                i = 0
                while i < len(segredo):
                    if segredo[i] == palpite:
                        progresso[i] = palpite
                        acertou = 1
                    i += 1
                if acertou == 1:
                    let_certa.append(palpite)

                    todas = 1
                    i = 0
                    while i < len(progresso):
                        if progresso[i] == '_':
                            todas = 0
                        i += 1
                    if todas == 1:
                        venceu = 1
                        tentativas = 0
                else:
                    let_errada.append(palpite)
                    tentativas -= 1
            else:
                if palpite == segredo:
                    progresso = []
                    i = 0
                    while i < len(segredo):
                        progresso.append(segredo[i])
                        i += 1
                    venceu = 1
                    tentativas = 0
                else:
                    print('Palavra errada!')
                    tentativas -= 1

    print(forca[6 - tentativas])
    print('Palavra: ', end='')
    i = 0
    while i < len(progresso):
        print(progresso[i], end=' ')
        i += 1
    print()

    if venceu == 1:
        print('Parabéns! Você venceu!')
    else:
        print('Você perdeu! A palavra era:', segredo)