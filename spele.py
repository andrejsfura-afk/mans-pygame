
import pygame
import random

pygame.init()

# --- 1. IESTATĪJUMI ---
PLATUMS = 1200
AUGSTUMS = 1000

FONA_KRASA = (26, 45, 50)
SPELETAJA_KRASA = (50, 200, 120)
MONETAS_KRASA = (255, 215, 0)
TEKSTA_KRASA = (255, 255, 255)
SIENU_KRASA = (100, 130, 150)

ATRUMS = 6

# --- 2. LOGS ---
ekrans = pygame.display.set_mode((PLATUMS, AUGSTUMS))
pygame.display.set_caption("Monētu vācējs v1.0")

pulkstenis = pygame.time.Clock()
fonts = pygame.font.SysFont("Arial", 24, bold=True)
lielais_fonts = pygame.font.SysFont("Arial", 42, bold=True)

# --- 3. LABIRINTA SIENAS ---

sienas = [
    # Kreisās sienas
    pygame.Rect(220, 0, 30, 280),
    pygame.Rect(220, 400, 30, 350),
    pygame.Rect(220, 870, 30, 130),

    # Vidus kreisās sienas
    pygame.Rect(430, 180, 30, 300),
    pygame.Rect(430, 600, 30, 350),

    # Vidus sienas
    pygame.Rect(640, 0, 30, 180),
    pygame.Rect(640, 300, 30, 400),
    pygame.Rect(640, 820, 30, 180),

    # Vidus labās sienas
    pygame.Rect(850, 150, 30, 350),
    pygame.Rect(850, 620, 30, 380),

    # Labās sienas
    pygame.Rect(1060, 0, 30, 280),
    pygame.Rect(1060, 400, 30, 350),
    pygame.Rect(1060, 870, 30, 130),

    # Horizontālās sienas
    pygame.Rect(30, 220, 190, 30),
    pygame.Rect(250, 520, 180, 30),
    pygame.Rect(460, 140, 180, 30),
    pygame.Rect(670, 550, 180, 30),
    pygame.Rect(880, 700, 180, 30),
    pygame.Rect(250, 850, 180, 30),
    pygame.Rect(460, 950, 180, 30)
]


# --- 4. SPĒLES OBJEKTI ---

speletajs = pygame.Rect(50, 50, 40, 40)

moneta = pygame.Rect(50, 500, 35, 35)

# Pirmais ienaidnieks
ienaidnieks = pygame.Rect(900, 500, 35, 35)
ienaidnieka_atrums_x = 3
ienaidnieka_atrums_y = 3

# Otrais ienaidnieks
jaunais_ienaidnieks = pygame.Rect(500, 300, 35, 35)
jauna_atruma_x = 4
jauna_atruma_y = 4

punkti = 0
dzivibas = 3

speles_beigas = False
speles_rezultats = ""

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
        speles_rezultats = "uzvara"

    elif dzivibas <= 0:
        speles_beigas = True
        speles_rezultats = "zaudejums"

    # I) ZIMESANA

    ekrans.fill(FONA_KRASA)

    # Labirinta sienas
    for siena in sienas:
        pygame.draw.rect(ekrans, SIENU_KRASA, siena)
        pygame.draw.rect(ekrans, (160, 180, 200), siena, 2)

    # Speletajs
    pygame.draw.rect(
        ekrans,
        SPELETAJA_KRASA,
        speletajs
    )

    # Moneta
    pygame.draw.ellipse(
        ekrans,
        MONETAS_KRASA,
        moneta
    )

    # Pirmais ienaidnieks
    pygame.draw.rect(
        ekrans,
        (255, 50, 50),
        ienaidnieks
    )

    # Otrais ienaidnieks
    if punkti >= 10:
        pygame.draw.rect(
            ekrans,
            (255, 0, 0),
            jaunais_ienaidnieks
        )

    # Punkti
    teksts = fonts.render(
        f"Punkti: {punkti}",
        True,
        TEKSTA_KRASA
    )
    ekrans.blit(teksts, (15, 12))

    # Dzivibas
    dzivibu_teksts = fonts.render(
        f"Dzīvības: {dzivibas}",
        True,
        (255, 100, 100)
    )
    ekrans.blit(dzivibu_teksts, (400, 12))

    pygame.display.flip()
    pulkstenis.tick(60)

pygame.quit()
