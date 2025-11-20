# A jornada do héroi

class herois:
    def __init__(self, nome, hp, forca, inventario, arma):
        self.nome = nome
        self.hp = hp
        self.hp_max = hp
        self.forca = forca
        self.arma = None
        self.inventario = inventario
        self.itens_iniciais()

    def itens_iniciais(self):
        for _ in range(2):
            self.inventario.append(pocao())

    def status(self):
        print(f"NOM: {self.nome}")
        print(f"HP: {barra_de_vida(self.nome, self.hp, self.hp_max)}")
        print(f"FOR: {self.forca}")
        print(f"ARMA: {self.arma.nome if self.arma else 'Nenhuma'}")
        try:
            print(f"MAG: {self.mana}")
        except:
            pass

        try:
            print(f"PRC: {self.precisao}")
        except:
            pass

    def pegar_arma(self, arma):

        self.arma_inventario = arma
        print(f"{self.nome} pegou a {arma.nome}!")

    def equipar_arma(self):
        if hasattr(self, "arma_inventario") and self.arma_inventario:
            self.arma = self.arma_inventario
            print(f"{self.nome} equipou {self.arma.nome}!")
        else:
            print("Você não tem nenhuma arma para equipar!")

    def desequipar_arma(self):
        if self.arma:
            print(f"{self.nome} desequipou {self.arma.nome}.")
            self.arma = None
        else:
            print(f"{self.nome} não tem nenhuma arma equipada.")

    def usar_item(self, item):
        if item in self.inventario:
            item.usar(self)
            self.inventario.remove(item)
        else:
            print(f"{self.nome} não possui {item.nome} no inventário.")


def barra_de_vida(nome, atual, maximo, tamanho=20):
    atual = int(atual)
    maximo = int(maximo)

    proporcao = atual / maximo
    preenchido = int(tamanho * proporcao)
    vazio = tamanho - preenchido

    return f"{nome}: [{'█' * preenchido}{' ' * vazio}] {atual}/{maximo}"


class itens:
    def __init__(self, nome, tipo, efeito):
        self.nome = nome
        self.tipo = tipo
        self.efeito = efeito


class arma(itens):
    def __init__(self, nome, tipo, efeito, dano):
        super().__init__(nome, tipo, efeito)
        self.dano = dano

    def status(self):
        print(f"NOM: {self.nome}")
        print(f"TIP: {self.tipo}")
        print(f"DANO: {self.dano}")


class espada(arma):
    def __init__(self, nome="Espada Longa"):
        super().__init__(nome, "Físico", "Sangramento", dano=10)


class cajado(arma):
    def __init__(self, nome="Cajado Dourado"):
        super().__init__(nome, "Mágico", "Chamas", dano=11)


class arco(arma):
    def __init__(self, nome="Arco Encantado"):
        super().__init__(nome, "A distancia", "Perfuração", dano=7)


class pocao(itens):
    def __init__(self, nome="Poção Espectral"):
        super().__init__(nome, "Cura", "+10 de vida")

    def usar(self, heroi):
        cura = 50
        heroi.hp = min(heroi.hp + cura, heroi.hp_max)
        print(f"{heroi.nome} usou {self.nome} e recuperou {cura} de vida!")


def escolher_item(jogador):
    if not jogador.inventario:
        print("Seu inventário está vazio!")
        return None

    print("\nEscolha um item para usar:")
    for i, item in enumerate(jogador.inventario):
        print(f"{i+1} - {item.nome}")

    try:
        escolha = int(input("> ")) - 1
    except ValueError:
        print("Insira apenas números!")
        return None

    if 0 <= escolha < len(jogador.inventario):
        return jogador.inventario[escolha]
    else:
        print("Opção inválida!")
        return None


def atacar(atacante, defensor):

    dado = Dado(10)
    resultado = dado.rolar()

    if resultado <= 2:
        print(f"{atacante.nome} errou o ataque!")
        return

    dano_total = atacante.forca

    try:
        dano_total += atacante.arma.dano
    except:
        pass

    if dano_total < 0:
        dano_total = 0
        print(f"{atacante.nome} errou o ataque!")

    defensor.hp -= dano_total
    print(f"{atacante.nome} atacou {defensor.nome}!")
    print(f"{defensor.nome} tomou {dano_total} de dano!")

    if dano_total > defensor.hp:
        print(f"{atacante.nome} acertou um ataque hyper crítico!")


def combate(jogador, inimigo):

    print(f"\nUm {inimigo.nome} apareceu!")
    print("Rápido, equipe sua arma e entre de cabeça no combate!\n")

    while jogador.hp > 0 and inimigo.hp > 0:
        try:
            print("\nStatus atual:")
            print(barra_de_vida(jogador.nome, jogador.hp, jogador.hp_max))
            print(barra_de_vida(inimigo.nome, inimigo.hp, inimigo.hp_max))

            print("\n--- Turno do Jogador ---\n")
            print("1. Atacar.\n")
            print("2. Usar poção de cura.\n")
            print("3. Inspecionar inimigo.\n")
            print("4. Equipar Arma\n")

            escolha = int(input("O que você faz?: "))
        except ValueError:
            print("Insira apenas números!\n")

        if escolha == 1:
            atacar(jogador, inimigo)

        elif escolha == 2:
            item = escolher_item(jogador)
            if item:
                jogador.usar_item(item)
            else:
                continue

        elif escolha == 3:
            inimigo.mostrar_status()

        elif escolha == 4:
            jogador.equipar_arma()

        else:
            print("Opção Inválida!")
            continue

        if inimigo.hp <= 0:
            print(f"\n{inimigo.nome} foi derrotado!\n")
            print(f"Parabéns {jogador.nome}! Você ganhou 5 de Ouro!\n")
            return

        print("\n--- Turno do inimigo ---\n")
        atacar(inimigo, jogador)

        if jogador.hp <= 0:
            print("Você morreu...\n")
            print("Goblin: 'HAHAHAHA, nada é páreo para o grande Goblin!\n")
            print("FIM DE JOGO!")
            return


class monstros:
    def __init__(self, nome, hp, forca, arma):
        self.nome = nome
        self.hp = hp
        self.hp_max = hp
        self.forca = forca
        self.arma = arma

    def mostrar_status(self):
        print(f"\nNOM: {self.nome}")
        print(f"HP: {barra_de_vida(self.nome, self.hp, self.hp_max)}")
        print(f"FOR: {self.forca}")
        print(f"ARMA: {self.arma.nome if self.arma else 'Nenhuma'}")


class Guerreiro(herois):
    def __init__(self, nome):
        super().__init__(nome, 120, forca=15, inventario=[], arma=None)


class Mago(herois):
    def __init__(self, nome):
        super().__init__(nome, 80, forca=10, inventario=[], arma=None)
        self.mana = 50


class Arqueiro(herois):
    def __init__(self, nome):
        super().__init__(nome, 70, forca=8, inventario=[], arma=None)
        self.precisao = 40


class Goblin(monstros):
    def __init__(self, nome):
        super().__init__(nome, hp=60, forca=3, arma=espada("Espada Longa"))

    def criar_goblin():
        return Goblin()

class Dado:
    def __init__(self, lados):
        self.lados = lados

    def rolar(self):
        return (id(self) * 1234567) % self.lados + 1


while True:
    print("Bem vindo a jornada do héroi! Um projeto em python.")
    print("Saiba que o RPG está em Alpha e pode conter alguns bugs.\n")
    comando = input(
        "Pressione ENTER para iniciar ou digite 'sair' para finalizar o programa: ").lower

    if comando == 'sair':
        print("Programa finalizado...")
        break

    try:
        print("\nClasses:\n")
        print("1. Guerreiro.")
        print("2. Mago.")
        print("3. Arqueiro.\n")
        opcao = int(input("Escolha a sua classe: "))

    except ValueError:
        print("Insira apenas números!\n")
        continue

    nome = input("Insira o seu nick: ")

    if opcao == 1:
        print("\nClasse escolhida: Guerreiro!\n")
        jogador = Guerreiro(nome)
        jogador.status()

    elif opcao == 2:
        print("\nClasse escolhida: Mago!\n")
        jogador = Mago(nome)
        jogador.status()

    elif opcao == 3:
        print("\nClasse escolhida: Arqueiro!\n")
        jogador = Arqueiro(nome)
        jogador.status()

    else:
        print("Opção Inválida!")
        continue

    inimigo = Goblin("Goblin")
    print("\nBem vindo ao mundo de Hailtale! Você se dirige até uma masmorra próxima na qual os habitantes da vila mencionaram...")
    print("Ao entrar na masmorra, você avista uma espada fincada numa pedra, um cajado sob um altar e um arco flutuante...\n")
    try:
        print("Qual arma você pega?\n")
        print("1. Espada Longa.")
        print("2. Cajado Dourado.")
        print("3. Arco Encantado.")
        escolha = int(input("> "))

    except ValueError:
        print("Insira apenas números!\n")
        continue

    if escolha == 1:
        esp = espada("Espada Longa")
        jogador.pegar_arma(esp)

    elif escolha == 2:
        caj = cajado("Cajado Dourado")
        jogador.pegar_arma(caj)

    elif escolha == 3:
        arc = arco("Arco Encantado")
        jogador.pegar_arma(arc)

    else:
        print("Opção inválida!\n")
        continue

    combate(jogador, inimigo)
    print("Meus parabéns! Você chegou ao fim da Alpha, não é um projeto muito ambicioso, mas é algo inicial, espero que tenha gostado!")
    break
