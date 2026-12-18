
import pygame
import random

pygame.init()

# --- 1. IESTATĪJUMI ---
PLATUMS = 1200
AUGSTUMS = 700

FONA_KRASA = (26, 45, 50)
SPELETAJA_KRASA = (50, 200, 120)
MONETAS_KRASA = (255, 215, 0)
TEKSTA_KRASA = (255, 255, 255)
SIENU_KRASA = (100, 130, 150)

ATRUMS = 6

# --- 2. LOGS ---
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Monētu labirints ar bumbām v1.0")

pulkstenis = pygame.time.Clock()
fonts = pygame.font.SysFont("Arial", 24, bold=True)
lielais_fonts = pygame.font.SysFont("Arial", 42, bold=True)

# --- 3. LABIRINTA TIPA SIENAS ---


sienas = [
    # Malu īsās sienas (kreisā puse)
    pygame.Rect(0, 140, 100, 20),
    pygame.Rect(0, 540, 100, 20),

    # Kreisā garā vertikālā siena + īsais "zariņš"
    pygame.Rect(230, 140, 20, 420),
    pygame.Rect(130, 340, 100, 20),

    # Kreisās īsās horizontālās
    pygame.Rect(380, 140, 80, 20),
    pygame.Rect(380, 540, 80, 20),

    # Centrs
    pygame.Rect(590, 0, 20, 160),
    pygame.Rect(590, 540, 20, 200),
    pygame.Rect(450, 340, 300, 20),

    # Labās īsās horizontālās
    pygame.Rect(740, 140, 80, 20),
    pygame.Rect(740, 540, 80, 20),

    # Labā garā vertikālā siena + īsais "zariņš"
    pygame.Rect(950, 140, 20, 420),
    pygame.Rect(970, 340, 100, 20),

    # Malu īsās sienas (labā puse)
    pygame.Rect(1100, 140, 100, 20),
    pygame.Rect(1100, 540, 100, 20),
]


# --- 4. SPĒLES OBJEKTI ---

fona_bilde = pygame.image.load("scifi_main_menu.jpg").convert()
fona_bilde = pygame.transform.scale(fona_bilde, (PLATUMS, AUGSTUMS))


monetas_bilde = pygame.image.load("Coin_0.png").convert_alpha()
monetas_bilde = pygame.transform.scale(monetas_bilde, (25, 25))

speletajs = pygame.Rect(50, 50, 50, 50)

moneta = pygame.Rect(50, 500, 40, 40)

speletaja_bilde = pygame.image.load("Treasure Chest open 254x254.png")
speletaja_bilde = pygame.transform.scale(speletaja_bilde, (40, 40))

ienaidnieka_bilde = pygame.image.load("bomb100.png")
ienaidnieka_bilde = pygame.transform.scale(ienaidnieka_bilde, (40, 40))

# Pirmais ienaidnieks
ienaidnieks = pygame.Rect(900, 500, 35, 35)
ienaidnieka_atrums_x = 3
ienaidnieka_atrums_y = 3

# Otrais ienaidnieks
jaunais_ienaidnieks = pygame.Rect(400, 200, 45, 35)
jauna_atruma_x = 4
jauna_atruma_y = 4

punkti = 0
dzivibas = 3

speles_beigas = False
speles_rezultats = ""
sakuma_ekrans = True
starta_poga = pygame.Rect(PLATUMS // 2 - 120, 380, 240, 70)


# --- 5. PALĪGFUNKCIJAS ---

def jauna_moneta():
    while True:
        x = random.randint(20, PLATUMS - 45)
        y = random.randint(50, AUGSTUMS - 45)

        kandidats = pygame.Rect(x, y, 25, 25)

        if not any(kandidats.colliderect(siena) for siena in sienas):
            if not kandidats.colliderect(speletajs):
                return kandidats


def atiestatit_speli():
    global punkti, dzivibas
    global ienaidnieka_atrums_x, ienaidnieka_atrums_y
    global jauna_atruma_x, jauna_atruma_y
    global speles_beigas, speles_rezultats

    punkti = 0
    dzivibas = 3
    speletajs.x = 50
    speletajs.y = 50

    ienaidnieks.x = 50
    ienaidnieks.y = 500

    jaunais_ienaidnieks.x = 900
    jaunais_ienaidnieks.y = 500

    
    jauna_atruma_x = 4
    jauna_atruma_y = 4

    global moneta
    moneta = jauna_moneta()

    speles_beigas = False
    speles_rezultats = ""


def kustinat_ienaidnieku(objekts, atrums_x, atrums_y):
    # Kustība pa X asi
    objekts.x += atrums_x

    if (objekts.left <= 0 or
        objekts.right >= PLATUMS or
        any(objekts.colliderect(siena) for siena in sienas)):

        objekts.x -= atrums_x
        atrums_x *= -1

    # Kustība pa Y asi
    objekts.y += atrums_y

    if (objekts.top <= 0 or
        objekts.bottom >= AUGSTUMS or
        any(objekts.colliderect(siena) for siena in sienas)):

        objekts.y -= atrums_y
        atrums_y *= -1

    return atrums_x, atrums_y


def zimet_tekstu(teksts, fonts, krasa, y):
    attels = fonts.render(teksts, True, krasa)
    ekrans.blit(
        attels,
        (PLATUMS // 2 - attels.get_width() // 2, y)
    )


# --- 6. GALVENAIS SPĒLES CIKLS ---

darbojas = True

while darbojas:

    # A) NOTIKUMI
    for notikums in pygame.event.get():

        if notikums.type == pygame.QUIT:
            darbojas = False

        if notikums.type == pygame.KEYDOWN:

            if speles_beigas:

                if notikums.key == pygame.K_SPACE:
                    atiestatit_speli()

                elif notikums.key == pygame.K_ESCAPE:
                    darbojas = False

        if notikums.type == pygame.MOUSEBUTTONDOWN and notikums.button == 1:
            if sakuma_ekrans and starta_poga.collidepoint(notikums.pos):
                sakuma_ekrans = False
                atiestatit_speli()
    if sakuma_ekrans:
        ekrans.fill(FONA_KRASA)

        zimet_tekstu("MONĒTU LABIRINTS AR BUMBĀM", lielais_fonts, MONETAS_KRASA, 180)
        zimet_tekstu("Savāc 20 monētas un izvairies no ienaidniekiem!", fonts, TEKSTA_KRASA, 260)
        zimet_tekstu("Kustība: bultiņas vai W A S D", fonts, TEKSTA_KRASA, 300)

        # Poga kļūst gaišāka, kad pele ir virs tās
        if starta_poga.collidepoint(pygame.mouse.get_pos()):
            pogas_krasa = (70, 230, 140)
        else:
            pogas_krasa = SPELETAJA_KRASA

        pygame.draw.rect(ekrans, pogas_krasa, starta_poga, border_radius=12)
        pygame.draw.rect(ekrans, TEKSTA_KRASA, starta_poga, 3, border_radius=12)

        pogas_teksts = lielais_fonts.render("SĀKT", True, TEKSTA_KRASA)
        ekrans.blit(pogas_teksts, pogas_teksts.get_rect(center=starta_poga.center))

        pygame.display.flip()
        pulkstenis.tick(60)
        continue


    if speles_beigas:
        ekrans.fill((0, 0, 0))

        if speles_rezultats == "uzvara":
            zimet_tekstu(
                "TU UZVARĒJI!",
                lielais_fonts,
                (255, 215, 0),
                180
            )
        else:
            zimet_tekstu(
                "SPĒLE BEIGUSIES!",
                lielais_fonts,
                (255, 50, 50),
                180
            )

        zimet_tekstu(
            f"Punkti: {punkti}",
            fonts,
            TEKSTA_KRASA,
            250
        )

        zimet_tekstu(
            "SPACE - SAKT NO JAUNA",
            fonts,
            TEKSTA_KRASA,
            320
        )

        zimet_tekstu(
            "ESCAPE - BEIGT SPELI",
            fonts,
            (255, 100, 100),
            370
        )

        pygame.display.flip()
        pulkstenis.tick(60)
        continue

    # B) SPELETAJA KUSTIBA

    vecais_x = speletajs.x
    vecais_y = speletajs.y

    taustini = pygame.key.get_pressed()

    if taustini[pygame.K_LEFT] or taustini[pygame.K_a]:
        speletajs.x -= ATRUMS

    if taustini[pygame.K_RIGHT] or taustini[pygame.K_d]:
        speletajs.x += ATRUMS

    if taustini[pygame.K_UP] or taustini[pygame.K_w]:
        speletajs.y -= ATRUMS

    if taustini[pygame.K_DOWN] or taustini[pygame.K_s]:
        speletajs.y += ATRUMS

    # Ekrana robezas
    speletajs.clamp_ip(ekrans.get_rect())

    # Sadursme ar sienam
    if any(speletajs.colliderect(siena) for siena in sienas):
        speletajs.x = vecais_x
        speletajs.y = vecais_y

    # C) PIRMA IENAIDNIEKA KUSTIBA

    ienaidnieka_atrums_x, ienaidnieka_atrums_y = kustinat_ienaidnieku(
        ienaidnieks,
        ienaidnieka_atrums_x,
        ienaidnieka_atrums_y
    )

    # D) OTRA IENAIDNIEKA KUSTIBA

    if punkti >= 10:

        jauna_atruma_x, jauna_atruma_y = kustinat_ienaidnieku(
            jaunais_ienaidnieks,
            jauna_atruma_x,
            jauna_atruma_y
        )

    # E) MONETAS SAVAKSANA

    if speletajs.colliderect(moneta):
        punkti += 1
        moneta = jauna_moneta()

    # F) SADURSME AR PIRMO IENAIDNIEKU

    if speletajs.colliderect(ienaidnieks):

        dzivibas -= 1

        speletajs.x = 280
        speletajs.y = 180

        ienaidnieks.x = 100
        ienaidnieks.y = 100

        pygame.time.wait(300)

    # G) SADURSME AR OTRO IENAIDNIEKU

    if punkti >= 10 and speletajs.colliderect(jaunais_ienaidnieks):

        dzivibas -= 1

        speletajs.x = 280
        speletajs.y = 180

        jaunais_ienaidnieks.x = 500
        jaunais_ienaidnieks.y = 300

        pygame.time.wait(300)

    # H) UZVARA UN ZAUDĒJUMS

    if punkti >= 20:
        speles_beigas = True
        speles_rezultats = "Uzvara"

    elif dzivibas <= 0:
        speles_beigas = True
        speles_rezultats = "Zaudējums"

    # I) ZIMESANA

    ekrans.blit(fona_bilde, (0, 0))

    # Labirinta sienas
    for siena in sienas:
        pygame.draw.rect(ekrans, SIENU_KRASA, siena)
        pygame.draw.rect(ekrans, (160, 180, 200), siena, 2)

    # Speletajs
    ekrans.blit(speletaja_bilde, speletajs)

    # Moneta
    ekrans.blit(monetas_bilde, moneta)

        # Pirmais ienaidnieks
    ekrans.blit(ienaidnieka_bilde, ienaidnieks)

    # Otrais ienaidnieks (parādās pēc 10 punktiem)
    if punkti >= 10:
        ekrans.blit(ienaidnieka_bilde, jaunais_ienaidnieks)

    # Monētas
    teksts = fonts.render(
        f"Coins: {punkti}",
        True,
        MONETAS_KRASA
    )
    ekrans.blit(teksts, (15, 12))

    # Dzīvības
    dzivibu_teksts = fonts.render(
        f"Lives: {dzivibas}",
        True,
        SPELETAJA_KRASA
    )
    ekrans.blit(dzivibu_teksts, (400, 12))

    pygame.display.flip()
    pulkstenis.tick(60)

pygame.quit()
