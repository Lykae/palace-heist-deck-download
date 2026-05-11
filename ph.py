import os
import json
import requests
from PIL import Image
from bs4 import BeautifulSoup
from io import BytesIO

BASE = "https://wiki.mushureport.com"

cards = [
    (1, "Metal_Scorpion_-_Deadly_Statue"),
    (3, "Palace_Guard_-_Crown_Hunter"),
    (2, "Iago_-_Raucous_Lookout"),
    (2, "Razoul_-_Unyielding_Guard"),
    (2, "Treasure_Guardian_-_Illusionary_Protector"),
    (1, "Jafar_-_Spectral_Sorcerer"),
    (1, "Genie_-_Towering_Phantasm"),
    (1, "The_Sultan_-_Spectral_Ruler"),
    (1, "Jasmine_-_Ephemeral_Princess"),
    (1, "Gazeem_-_Ruthless_Ruffian"),
    (1, "Iago_-_Crown_Seeker"),
    (1, "Monumental_Scarab_-_Skittering_Statue"),
    (1, "Gargantuan_Cobra_-_Slithering_Statue"),
    (1, "Tiger_Behemoth_-_Hulking_Statue"),
    (2, "Abu_-_Cheeky_Phantasm"),
    (2, "Aladdin_-_Misleading_Phantom"),
    (3, "Basil_-_Shadow_Sleuth"),
    (2, "Sandblast"),
    (1, "Destructive_Misstep"),
    (1, "Disastrous_Sandstorm"),
    (1, "Sudden_Power"),
    (1, "Arcane_Quake"),
    (1, "Cataclysmic_Cyclone"),
    (1, "Sand_Wave"),
    (4, "Mechanical_Snake"),
    (1, "Fiery_Basin"),
    (1, "Giant_Hourglass"),
    (1, "Cobra_Pit_-_Seething_Serpents"),
    (2, "Endless_Staircase_-_Perilous_Ascent"),
    (2, "Royal_Armory_-_Heavily_Guarded"),
    (1, "Crystal_Gate_-_Unbreakable_Boundary"),
    (1, "Deepwell_Labyrinth_-_Mystifying_Halls"),
    (1, "Hall_of_Illusions_-_Mysterious_Chamber"),
    (1, "Clockwork_Sawblades_-_Treacherous_Trap"),
    (1, "Ink_Moat_-_First_Line_of_Defense"),
]

os.makedirs("cards", exist_ok=True)

expanded = []

print("Downloading cards...")

for qty, slug in cards:
    page_url = f"{BASE}/wiki/{slug}"
    print("Fetching", slug)

    html = requests.get(page_url).text
    soup = BeautifulSoup(html, "html.parser")

    img = soup.find("img")

    if not img:
        print("Missing image:", slug)
        continue

    src = img["src"]

    thumb_parts = src.split("/")

    try:
        thumb_index = thumb_parts.index("thumb")

        full_parts = (
            thumb_parts[:thumb_index]
            + thumb_parts[thumb_index + 1 : thumb_index + 4]
        )

        full = BASE + "/".join(full_parts)

    except Exception as e:
        print("Failed parsing image URL:", slug, e)
        continue

    print(" ->", full)

    response = requests.get(full)

    if response.status_code != 200:
        print("Failed download:", full)
        continue

    filename = slug + ".png"
    path = os.path.join("cards", filename)

    with open(path, "wb") as f:
        f.write(response.content)

    for _ in range(qty):
        expanded.append(path)

print("Creating deck sheet...")

CARD_W = 744
CARD_H = 1039
COLS = 10
ROWS = 7

sheet = Image.new("RGB", (CARD_W * COLS, CARD_H * ROWS), (0, 0, 0))

for i, path in enumerate(expanded):
    img = Image.open(path).convert("RGB")
    img = img.resize((CARD_W, CARD_H))

    x = (i % COLS) * CARD_W
    y = (i // COLS) * CARD_H

    sheet.paste(img, (x, y))

sheet.save("jafar_deck_sheet.jpg", quality=95)

print("Saved deck sheet at jafar_deck_sheet.jpg")

