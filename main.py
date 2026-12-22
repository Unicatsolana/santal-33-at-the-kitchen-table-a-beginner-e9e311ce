import os

TEXT = """Dry sandalwood perfume inspired by Santal 33 (not a copy), 100g batch:
85.0g perfumer's alcohol
5.4g sandalwood oil (sandalwood)
2.2g alpha-isomethyl ionone (iris)
1.9g leather accord (leather)
1.9g cedarwood oil (cedar)
1.6g ambroxan (ambrox)
1.0g cypriol oil (papyrus)
0.6g cardamom oil (cardamom)
0.4g violet leaf absolute (violet)
Total 100.0g. Tools: 0.01g scale, glass bottle, funnel, coffee filter.
1. Weigh the alcohol into the bottle. Stir in the ambroxan until it dissolves.
2. Add sandalwood, iris, leather, cedar, papyrus, violet and cardamom. Cap and shake for 1 minute.
3. Macerate in a dark, cool cupboard for 4 weeks, shaking daily in week 1, then weekly. Rest 2 days, coffee-filter if cloudy, and fill a spray bottle.
Patch test before wearing: spray a small patch inside your elbow, wait 24 hours, and do not wear it if skin itches, burns or reddens. Keep off eyes and broken skin, away from flame, and follow each supplier's skin-use limit."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
print(len(TEXT))
