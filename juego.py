from baralla import Baralla
from mano import Ma

class juego:
    def __init__(self):
        self.baralla = Baralla()
        self.baralla.barallar()

    def jugar(self):
        majugador = Ma()
        majugador2 = Ma()

        carta = self.baralla.treure_carta()
        carta2 = self.baralla.treure_carta()
        majugador.afegir_carta(carta)
        majugador.mostrar_cartes()
        print("Punts:", majugador.valor)
        majugador2.afegir_carta(carta2)
        print("Punts del rival:", majugador2.valor)

        while majugador.valor or majugador2.valor < 21:
            accio = input("vols una altra carta) (s/n):")
            if accio == "s":
                carta = self.baralla.treure_carta()
                majugador.afegir_carta(carta)
                majugador.mostrar_cartes()
                print("Punts:", majugador.valor)
                
            if majugador2.valor < 21:
                majugador2.afegir_carta(carta2)
                print("punts del rival:", majugador2.valor)

            elif majugador2.valor == 21:
                print("El jugador 2 ha guanyat amb", majugador2.valor)
                break
            else:
                print("El rival ha perdido , per tant, has guanyat")
                break
            if majugador.valor == 21:
                print("Has traigut sa maxima puntuació, has guanyat")
                break
            elif majugador.valor > 21:
                print("t'has pasat de 21, has perdut")
                break
            else:
                print("has conseguit," , majugador.valor , "Punts")
