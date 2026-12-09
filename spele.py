
import pygame
import random

pygame.init()

# --- 1. IESTATĪJUMI ---
PLATUMS = 1000
AUGSTUMS = 600
FONA_KRASA = (26, 45, 50)
SPELETAJA_KRASA = (50, 200, 120)
MONETAS_KRASA = (255, 215, 0)
TEKSTA_KRASA = (255, 255, 255)
ATRUMS = 6

# --- 2. LOGA UN OBJEKTU IZVEIDE ---
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Monētu vācējs v0.1")

pulkstenis = pygame.time.Clock()
fonts = pygame.font.SysFont("Arial", 24, bold=True)

speletajs = pygame.Rect(280, 180, 40, 40)

moneta = pygame.Rect(
    random.randint(20, PLATUMS - 45),
    random.randint(50, AUGSTUMS - 45),
    25, 25
)

punkti = 0

# Ienaidnieks
ienaidnieks = pygame.Rect(100, 100, 35, 35)
ienaidnieka_atrums_x = 3
ienaidnieka_atrums_y = 3

# Dzīvības
dzivibas = 3

# --- 3. GALVENAIS SPĒLES CIKLS ---
darbojas = True

while darbojas:

    # A) Notikumu pārbaude
    for notikums in pygame.event.get():
        if notikums.type == pygame.QUIT:
            darbojas = False

    # B) Spēlētāja kustība
    taustini = pygame.key.get_pressed()

    if taustini[pygame.K_LEFT] and speletajs.left > 0:
        speletajs.x -= ATRUMS

    if taustini[pygame.K_RIGHT] and speletajs.right < PLATUMS:
        speletajs.x += ATRUMS

    if taustini[pygame.K_UP] and speletajs.top > 0:
        speletajs.y -= ATRUMS

    if taustini[pygame.K_DOWN] and speletajs.bottom < AUGSTUMS:
        speletajs.y += ATRUMS

    # C) Ienaidnieka kustība
    


    # Kustība pa labi/kreisi un augšu/leju
    ienaidnieks.x += ienaidnieka_atrums_x
    ienaidnieks.y += ienaidnieka_atrums_y

    # Ja sasniedz labo vai kreiso malu
    if ienaidnieks.right >= PLATUMS or ienaidnieks.left <= 0:
        ienaidnieka_atrums_x *= -1

    # Ja sasniedz augšējo vai apakšējo malu
    if ienaidnieks.bottom >= AUGSTUMS or ienaidnieks.top <= 0:
        ienaidnieka_atrums_y *= -1

   

    # D) Monētas savākšana
    if speletajs.colliderect(moneta):
        punkti += 1
        moneta.x = random.randint(20, PLATUMS - 45)
        moneta.y = random.randint(50, AUGSTUMS - 45)

    # E) Sadursme ar ienaidnieku
    if speletajs.colliderect(ienaidnieks):
        dzivibas -= 1

        ienaidnieks.x = 100
        speletajs.x = 280
        speletajs.y = 180

        pygame.time.wait(500)

    # F) Zīmēšana
    ekrans.fill(FONA_KRASA)

    pygame.draw.rect(ekrans, SPELETAJA_KRASA, speletajs)
    pygame.draw.ellipse(ekrans, MONETAS_KRASA, moneta)
    pygame.draw.rect(ekrans, (255, 50, 50), ienaidnieks)

    # Punkti
    teksts = fonts.render(
        f"Punkti: {punkti}", True, TEKSTA_KRASA
    )
    ekrans.blit(teksts, (15, 12))

    # Dzīvības
    dzivibu_teksts = fonts.render(
        f"Dzīvības: {dzivibas}", True, (255, 100, 100)
    )
    ekrans.blit(dzivibu_teksts, (400, 12))

    # Uzvara
    if punkti >= 20:
        uzvara = fonts.render(
            "TU UZVARĒJI!", True, (255, 215, 0)
        )
        ekrans.blit(
            uzvara,
            (PLATUMS // 2 - 90, AUGSTUMS // 2)
        )

    # Zaudējums
    if dzivibas <= 0:
        ekrans.fill((0, 0, 0))

        beigas = fonts.render(
            "SPĒLE BEIGUSIES!", True, (255, 0, 0)
        )
        punkti_teksts = fonts.render(
            f"Punkti: {punkti}", True, TEKSTA_KRASA
        )

        ekrans.blit(beigas, (PLATUMS // 2 - 120, 250))
        ekrans.blit(punkti_teksts, (PLATUMS // 2 - 60, 300))

        pygame.display.flip()
        pygame.time.wait(3000)
        darbojas = False
        continue

    pygame.display.flip()
    pulkstenis.tick(60)


pygame.quit()
