import math
import matplotlib.image as mpimg
import matplotlib.pyplot as plt

# 1) Charger l'image GIF (512x512)
img = mpimg.imread("image.jpg")   # charge l'image
# Si l'image est en couleur (RGB), on la convertit en niveaux de gris
if len(img.shape) == 3:  # (H, W, 3)
    img = img.mean(axis=2)

pixels = img.flatten().astype(int)  # vecteur des pixels (0..255)

# 2) Histogramme des niveaux de gris
freq = [0]*256
for p in pixels:
    freq[p] += 1

plt.bar(range(256), freq, width=1.0, color="gray")
plt.title("Histogramme des niveaux de gris")
plt.xlabel("Niveau de gris")
plt.ylabel("Fréquence")
plt.show()

# 3) Probabilités
total = len(pixels)
prob = [f/total for f in freq]

# 4) Information propre (self-information)
info = [(-math.log2(p) if p > 0 else 0.0) for p in prob]

# 5) Entropie
H = sum(p * (-math.log2(p)) for p in prob if p > 0)
print("Entropie de la source :", H, "bits/symbole")

# 6) Construction de l’arbre de Huffman
class Noeud:
    def __init__(self, symbole=None, freq=0, gauche=None, droite=None):
        self.symbole = symbole
        self.freq = freq
        self.gauche = gauche
        self.droite = droite

def construire_arbre_huffman(freq):
    noeuds = [Noeud(symbole=i, freq=f) for i, f in enumerate(freq) if f > 0]
    while len(noeuds) > 1:
        noeuds.sort(key=lambda n: n.freq)
        n1 = noeuds.pop(0)
        n2 = noeuds.pop(0)
        parent = Noeud(freq=n1.freq+n2.freq, gauche=n1, droite=n2)
        noeuds.append(parent)
    return noeuds[0]

def generer_codes(noeud, prefix="", code_map=None):
    if code_map is None:
        code_map = {}
    if noeud.symbole is not None and noeud.gauche is None and noeud.droite is None:
        code_map[noeud.symbole] = prefix if prefix != "" else "0"
    else:
        if noeud.gauche:
            generer_codes(noeud.gauche, prefix+"0", code_map)
        if noeud.droite:
            generer_codes(noeud.droite, prefix+"1", code_map)
    return code_map

arbre = construire_arbre_huffman(freq)
codes = generer_codes(arbre)

print("Quelques codes Huffman :")
for s in list(codes.keys())[:20]:
    print(f"Niveau {s}: {codes[s]}")

# 7) Longueur moyenne du code
L = sum(prob[s] * len(codes[s]) for s in codes)
print("Longueur moyenne du code :", L)

# 8) Efficacité et redondance
eta = H / L
R = 1 - eta
print("Efficacité :", eta)
print("Redondance :", R)
