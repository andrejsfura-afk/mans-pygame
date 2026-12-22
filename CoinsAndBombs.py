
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
pygame.display.set_caption("Monētu labirints ar sprāgstošajām bumbām v1.0")

pulkstenis = pygame.time.Clock()
fonts = pygame.font.SysFont("Arial", 24, bold=True)
lielais_fonts = pygame.font.SysFont("Arial", 42, bold=True)

# --- 3. LABIRINTA TIPA SIENAS ---

sienas = [
    # Malu īsās sienas (kreisā puse)
    pygame.Rect(0, 140, 100, 20),
    pygame.Rect(0, 540, 100, 20),

    # Kreisā garā vertikālā siena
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

    # Labā garā vertikālā siena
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

speletajs = pygame.Rect(50, 50, 40, 40)
moneta = pygame.Rect(50, 500, 40, 40)

speletaja_bilde = pygame.image.load("Treasure Chest open 254x254.png")
speletaja_bilde = pygame.transform.scale(speletaja_bilde, (40, 40))

ienaidnieka_bilde = pygame.image.load("bomb100.png")
ienaidnieka_bilde = pygame.transform.scale(ienaidnieka_bilde, (40, 40))

# Visi ienaidnieki vienā sarakstā

ienaidnieki = []

punkti = 0
dzivibas = 3
aizsardziba_lidz = 0   # laiks līdz kuram spēlētājam ir dots vairogs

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

def jauns_ienaidnieks():
    while True:
        x = random.randint(20, PLATUMS - 60)
        y = random.randint(50, AUGSTUMS - 60)
        kandidats = pygame.Rect(x, y, 40, 40)

        if any(kandidats.colliderect(siena) for siena in sienas):
            continue
        if abs(kandidats.centerx - speletajs.centerx) < 200 and abs(kandidats.centery - speletajs.centery) < 200:
            continue
        return kandidats


def pievienot_ienaidnieku():
    atrums = 3 + punkti // 5
    ienaidnieki.append({
        "rect": jauns_ienaidnieks(),
        "dx": random.choice([-atrums, atrums]),
        "dy": random.choice([-atrums, atrums]),
    })

def atiestatit_speli():
    global punkti, dzivibas, aizsardziba_lidz
    global moneta, speles_beigas, speles_rezultats

    punkti = 0
    dzivibas = 3
    aizsardziba_lidz = 0
    speletajs.x = 50
    speletajs.y = 50

    ienaidnieki.clear()
    pievienot_ienaidnieku()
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
        ekrans.blit(fona_bilde, (0, 0))

        zimet_tekstu("MONĒTU LABIRINTS AR BUMBĀM", lielais_fonts, MONETAS_KRASA, 180)
        zimet_tekstu("Savāc 20 monētas un izvairies no spragstošajām bumbām!", fonts, TEKSTA_KRASA, 260)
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
        ekrans.blit(fona_bilde, (0, 0))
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
            "SPACE - SĀKT NO JAUNA",
            fonts,
            TEKSTA_KRASA,
            320
        )

        zimet_tekstu(
            "ESCAPE - BEIGT SPĒLI",
            fonts,
            (255, 100, 100),
            370
        )

        pygame.display.flip()
        pulkstenis.tick(60)
        continue

    # B) SPĒLĒTĀJA KUSTĪBA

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

    # Sadursme ar sienām
    if any(speletajs.colliderect(siena) for siena in sienas):
        speletajs.x = vecais_x
        speletajs.y = vecais_y

    # C) JAUNS IENAIDNIEKS IK PĒC 5 PUNKTIEM

    if len(ienaidnieki) < punkti // 5 + 1:
        pievienot_ienaidnieku()

    # D) VISU IENAIDNIEKU KUSTĪBA

    atrums = 3 + punkti // 5

    for ien in ienaidnieki:
        # Saglabā virzienu, bet nomaina ātrumu
        # Pēc katriem 5 punktiem visas bumbas kļūst ātrākas un ātrākas
        if ien["dx"] > 0:
            ien["dx"] = atrums
        else:
            ien["dx"] = -atrums

        if ien["dy"] > 0:
            ien["dy"] = atrums
        else:
            ien["dy"] = -atrums

        ien["dx"], ien["dy"] = kustinat_ienaidnieku(ien["rect"], ien["dx"], ien["dy"])
        ienaidnieku(ien["rect"], ien["dx"], ien["dy"])


    # E) MONĒTU SAVĀKŠANA

    if speletajs.colliderect(moneta):
        punkti += 1
        moneta = jauna_moneta()

    # F) SADURSME AR IENAIDNIEKIEM

    ir_vairogs = pygame.time.get_ticks() < aizsardziba_lidz

    if not ir_vairogs:
        for ien in ienaidnieki:
            if speletajs.colliderect(ien["rect"]):
                dzivibas -= 1
                speletajs.x = 280
                speletajs.y = 180
                ien["rect"] = jauns_ienaidnieks()

                # Ieslēdz vairogu uz 2 sekundēm

                aizsardziba_lidz = pygame.time.get_ticks() + 2000
                break

    # H) UZVARA UN ZAUDĒJUMS

    if punkti >= 20:
        speles_beigas = True
        speles_rezultats = "uzvara"

    elif dzivibas <= 0:
        speles_beigas = True
        speles_rezultats = "zaudejums"

    # I) ZĪMĒŠANA

    ekrans.blit(fona_bilde, (0, 0))

    # Labirinta sienas
    for siena in sienas:
        pygame.draw.rect(ekrans, SIENU_KRASA, siena)
        pygame.draw.rect(ekrans, (160, 180, 200), siena, 2)

    # Spēlētājs
    ekrans.blit(speletaja_bilde, speletajs)

    # Vairogs ap spēlētāju
    if pygame.time.get_ticks() < aizsardziba_lidz:
        pygame.draw.circle(ekrans, (80, 180, 255), speletajs.center, 35, 3)


    # Monēta
    ekrans.blit(monetas_bilde, moneta)

    # Ienaidnieki
    for ien in ienaidnieki:
        ekrans.blit(ienaidnieka_bilde, ien["rect"])


    # Monētas
    teksts = fonts.render(
        f"Monētas: {punkti}",
        True,
        MONETAS_KRASA
    )
    ekrans.blit(teksts, (15, 12))

    # Dzīvības
    dzivibu_teksts = fonts.render(
        f"Dzīvības: {dzivibas}",
        True,
        SPELETAJA_KRASA
    )
    ekrans.blit(dzivibu_teksts, (175, 12))

    pygame.display.flip()
    pulkstenis.tick(60)

pygame.quit()
