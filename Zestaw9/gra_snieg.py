import pygame
import random
import sys


pygame.init()
SZEROKOSC = 800
WYSOKOSC = 600
ROZMIAR_PLATKA = 25

NIEBO = (25, 35, 60)
BIALY = (255, 255, 255)
CZERWONY = (220, 50, 50)

ekran = pygame.display.set_mode((SZEROKOSC, WYSOKOSC))
pygame.display.set_caption("gra padający śnieg")
zegar = pygame.time.Clock()
czcionka = pygame.font.SysFont(None, 36)

platki = []      # Lista prostokątów czyli płatki śniegu
predkosci = []   # Lista prędkości odpowiadająca płatkom
licznik_czasu = 0
koniec_gry = False




while True:
    # reakcje gry na klikanie 
    for event in pygame.event.get():
        if event.type ==pygame.QUIT:
            pygame.quit()
            sys.exit()

        #kliknięcie lewym usuwa płatek
        if event.type == pygame.MOUSEBUTTONDOWN and (event.button == 1 ):
            if not koniec_gry:
                poz_myszy = event.pos
                for i in range(len(platki) ): # przez wszytskie płatki przechodzi na ekranie
                    if platki[i].collidepoint(poz_myszy):
                        platki.pop(i)
                        predkosci.pop(i)
                        break



    if not koniec_gry:
        # Pojawianie się nowego płatka co 40 klatek
        licznik_czasu += 1
        if licznik_czasu >= 40:
            x = random.randint(0, SZEROKOSC- ROZMIAR_PLATKA)
            nowy_platek = pygame.Rect(x, 0, ROZMIAR_PLATKA, ROZMIAR_PLATKA)
            platki.append(nowy_platek)
            predkosci.append(random.randint(2, 4))
            licznik_czasu = 0

        # zeby płatki spadały jednostajnie
        for i in range(len(platki)):
            platki[i].y += predkosci[i]



            if platki[i].bottom >= WYSOKOSC:
                koniec_gry = True

    
    
    # narysowanie klatki
    ekran.fill(NIEBO)
    for platek in platki:
        pygame.draw.rect(ekran, BIALY, platek)
    if koniec_gry:
        napis_koniec = czcionka.render("KONIEC GRY!", True, CZERWONY)
        ekran.blit(napis_koniec, ((SZEROKOSC// 2) - 80, WYSOKOSC // 2))

    pygame.display.flip()


    zegar.tick(60) #  żeby płynnie było