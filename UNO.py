import random

class carta:

  def __init__(self, numero, colore):
    self.numero = numero
    self.colore = colore



# Lista carte speciali

piu2 = carta(10, random.choice(["rosso", "giallo", "verde", "blu"]))
stop = carta(11, random.choice(["rosso", "giallo", "verde", "blu"]))
cambiaColore = carta(12, None)
piu4 = carta(13, None)
carta0 = carta(random.randint(0, 9),
               random.choice(["rosso", "giallo", "verde", "blu"]))



def pescaCarte(soggetto):

  numN = random.randint(0, 13)

  if numN == 12:
    soggetto.append(carta("cambia colore", None))
  elif numN == 13:
    soggetto.append(carta("cambia colore", None))
  else:
    numC = random.choice(["rosso", "giallo", "verde", "blu"])
    if numN == 10:
      soggetto.append(carta("più 2", numC))
    elif numN == 11:
      soggetto.append(carta("stop", numC))
    else:
      soggetto.append(carta(numN, numC))



# Distribuzione carte

carte1 = []
for count in range(7):
  pescaCarte(carte1)

carte2 = []
for count in range(7):
  pescaCarte(carte2)

cartaBase = carta0



def help():
  print(
      "questo gioco si basa su uno, per scegliere quale carta mettere sul tavolo inserire tramite input il numero trovato prima della carta nel elenco.\nse desideri passare il turno digita ''passo''"
  )



def listaCarte():
  print("La carta sul tavolo è: " + str(cartaBase.numero) + " " +
        str(cartaBase.colore) + "\n" + "Le tue carte sono: \n")
  for i in range(0, len(carte1)):
    print(
        str(i + 1) + ") " + str(carte1[i].numero) + " " +
        str(carte1[i].colore) + "\n")
  print("help\n")



def turnoTuo():
  global cartaBase
  listaCarte()
  z = False

  while z == False:
    scelta = input("quale carta vuoi usare?\n")
    if scelta == "help":
      print(
          "questo gioco si basa su uno, per scegliere quale carta mettere sul tavolo inserire tramite input il numero trovato prima della carta nel elenco.\nse desideri passare il turno digita ''passo''"
      )
    elif scelta == "passo":
      pescaCarte(carte1)
      z = True
    else:
      scelta = int(scelta)
      if scelta < 1 or scelta > len(carte1):
        print("\nscelta non valida. Inserisci un numero valido.")
        listaCarte()
      elif carte1[scelta - 1].colore == cartaBase.colore or carte1[
          scelta - 1].colore == None or carte1[scelta -
                                               1].numero == cartaBase.numero:
        carta_selezionata = carte1[scelta - 1]
        carte1.pop(scelta - 1)
        cartaBase = carta_selezionata
        z = True

        if cartaBase.numero == "più 2":
          pescaCarte(carte2)
          pescaCarte(carte2)
          print("\nl'avversario ha pescato 2 carte")
        elif cartaBase.numero == "più 4":
          print("\nl'avversario ha pescato 4 carte")
          x = False
          while x == False:
            colore = input(
                "\nscegli un colore fra rosso, verde, blu e giallo\n")
            if colore == "rosso" or colore == "blu" or colore == "giallo" or colore == "verde":
              cartaBase = carta("più 4", colore)
              pescaCarte(carte2)
              pescaCarte(carte2)
              pescaCarte(carte2)
              pescaCarte(carte2)
              x = True
            else:
              print("\nscelta non valida")
        elif cartaBase.numero == "cambia colore":
          x = False
          while x == False:
            colore = input(
                "\nscegli un colore fra rosso, verde, blu e giallo\n")
            if colore == "rosso" or colore == "blu" or colore == "giallo" or colore == "verde":
              cartaBase = carta("cambia colore", colore)
              x = True
            else:
              print("\nscelta non valida")
        elif cartaBase.numero == "stop":
          print("\nhai messo la carta " + str(cartaBase.numero) + " " +
                str(cartaBase.colore) + ", l' avversario salta il turno")
          z = False
      else:
        print("\nla carta scelta non è valida")
        listaCarte()



def turnoAvversario():
  global cartaBase
  z = False
  while z == False:
    possibilitàAvversario = []
    for i in range(len(carte2)):
      if carte2[i].colore == cartaBase.colore or carte2[
          i].colore == None or carte2[i].numero == cartaBase.numero:
        possibilitàAvversario.append(carte2[i])

    if len(possibilitàAvversario) == 0:
      pescaCarte(carte2)
      print("\nl'avversario ha passato")
      z = True
    else:
      sceltaAvversario = random.randint(0, len(possibilitàAvversario) - 1)
      cartaBase = possibilitàAvversario[sceltaAvversario]
      carte2.remove(possibilitàAvversario[sceltaAvversario])
      if cartaBase.numero == "più 2":
        pescaCarte(carte1)
        pescaCarte(carte1)
        print("\nl'avversario ha messo la carta " + str(cartaBase.numero) +
              " " + str(cartaBase.colore) + ", hai pescato 2 carte")
        z = True
      elif cartaBase.numero == "più 4":
        colore = random.choice(["rosso", "giallo", "verde", "blu"])
        print("\nl'avversario ha messo la carta " + str(cartaBase.numero) +
              ", hai pescato 4 carte, è stato scelto il colore " + colore)
        cartaBase = carta("più 4", colore)
        pescaCarte(carte1)
        pescaCarte(carte1)
        pescaCarte(carte1)
        pescaCarte(carte1)
        z = True
      elif cartaBase.numero == "cambia colore":
        colore = random.choice(["rosso", "giallo", "verde", "blu"])
        print("\nl'avversario ha messo la carta " + str(cartaBase.numero) +
              " " + colore)
        cartaBase = carta("cambia colore", colore)
        z = True
      elif cartaBase.numero == "stop":
        print("\nl'avversario ha messo la carta " + str(cartaBase.numero) +
              " " + str(cartaBase.colore) + ", salti il turno")
      else:
        print("\nl'avversario ha messo la carta " + str(cartaBase.numero) +
              " " + str(cartaBase.colore))
        z = True


while len(carte1) == 0 and len(carte2) == 0:
  turnoTuo()
  if len(carte1) < 1:
    print("\n HAI VINTO!")
    break
  turnoAvversario()
  if len(carte2) < 1:
    print("\n HAI PERSO")
    break

while len(carte1) != 0 and len(carte2) != 0:
  turnoTuo()
  if len(carte1) < 1:
    print("\n HAI VINTO!")
    break
  turnoAvversario()
  if len(carte2) < 1:
    print("\n HAI PERSO")
    break