import os

ENTRY = (
    "Mom's nasi goreng: pour the kecap manis around the screaming-hot "
    "wok's edge, never on the rice: it smokes, caramelises, and that "
    "burnt-sugar sizzle tells Dad dinner's ready before anyone calls him."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
