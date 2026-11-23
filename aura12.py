import time
import random

class personagem:
    def __init__(self, nome, hp, dmg):
        self.nome = nome
        self.hp = hp
        self.dmg = dmg

    def apresentar(self):
        print(f"Meu nome é {self.nome}")
        time.sleep(1)
        print(f"Eu possuo {self.hp} de HP e {self.dmg} de dano")
        time.sleep(1)

    def atacar(self, alvo):
        print(f"{self.nome} atacou {alvo.nome}")
        alvo.hp = alvo.hp - self.dmg
        time.sleep(1)
        print(f"{alvo.nome} perdeu {self.dmg} de HP")

def acao():
    pocao = 3
    while True:
        acau = int(input("Oq fazer?  ATACAR(1), STATUS(2), POÇÕES(3) "))
        time.sleep(1)
        if acau == 1:
            player.atacar(bicho)
            print(f"Vida de {bicho.nome}: {bicho.hp}")
            time.sleep(1)
            bicho.atacar(player)
            time.sleep(1)
            print(f"Vida de {player.nome}: {player.hp}")
        elif acau == 2:
            print(f"{player.nome} possui {player.hp} e {player.dmg} de dano")
        elif acau == 3:
            if pocao > 0:
                usar = input(f"Você possui {pocao} poções, quer usar: sim(s) não(n) ")
                if usar == "s":
                    print("Você usou uma poção")
                    player.hp = player.hp + 40
                    pocao = pocao - 1
                else:
                    print("Você não usou nenhuma poção")
            else: print("Você não tem poções")
                

        else:
            print("OPÇÃO INVALÍDA")

        if player.hp <= 0 or bicho.hp <= 0:
            break


player = personagem("steve", 100, 20)
monstro = personagem("Gobling", 60, 10)
monstro1 = personagem("Ogro", 80, 15)
bicho = random.choice([monstro, monstro1])

player.apresentar()
time.sleep(1)
bicho.apresentar()

acao()

