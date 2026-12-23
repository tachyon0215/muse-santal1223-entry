import os

ENTRY = """Santal 33 at the Kitchen Table (100 g)
Weigh: perfumer's alcohol 76 g; sandalwood oil 7 g; ambroxan 10% in alcohol 5 g; cedarwood oil 3 g; leather accord 3 g; orris (iris) butter 2 g; papyrus oil 2 g; cardamom oil 1.5 g; violet leaf absolute 0.5 g. Total 100 g.
1. In a clean glass bottle, stir ambroxan and leather into the alcohol until dissolved - added later, they stay gritty.
2. Add sandalwood, cedar and papyrus; swirl. Add iris and violet; swirl.
3. Add cardamom last, cap, shake 30 seconds. Left open while you weigh, its sparkle fades.
4. Macerate in a dark cupboard 4 weeks, shaking daily in week 1. It smells harsh and leathery at first - do not 'fix' it; sandalwood rounds it out by week 4.
5. Rest 2 days, then filter through a coffee filter into a spray bottle.
Patch test: spray a small patch inside your elbow, wait 24 hours, and do not wear it wider if red or itchy. Flammable - keep from flame."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(len(ENTRY))
