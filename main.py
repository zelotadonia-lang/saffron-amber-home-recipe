import os

TEXT = """Saffron Amber, Weighed: 50 g, 20% EDP
Original blend from the published notes. Order from Pell Wall or Hermitage Oils; 0.01 g scale, glass bottle.
50.00 g finished, 20% fragrance: ambroxan 3.00 g (6%), amberwood accord 1.80 g (3.6%), ethyl maltol 1.50 g (3%), synthetic ambergris accord 1.30 g (2.6%), jasmine absolute 0.85 g (1.7%), fir balsam absolute 0.55 g (1.1%), cedarwood oil 0.37 g (0.74%), saffron absolute 10% in ethanol 1.00 g (0.2% neat), oakmoss absolute 10% in ethanol 0.30 g (0.06% neat), dipropylene glycol 0.50 g (1%), perfumer's ethanol to 50.00 g (80% alcohol). Closes at 100%.
Dissolve ambroxan and ethyl maltol in most ethanol at 40 C. Stir in accords, balsam, cedar; jasmine and the 10% dilutions last. Macerate 4 weeks cool, dark, shaking twice weekly. Settled: 6-hour blotter warm amber and saffron, no alcohol bite.
Patch-test, wear 2 sprays; 3 gets loud indoors. Keep capped, dark, from heat. Flammable. Saffron and oakmoss stay low: higher turns harsh on skin."""

try:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
except OSError:
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
