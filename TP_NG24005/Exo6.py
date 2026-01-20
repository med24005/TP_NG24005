import math

# 1. Saisir un texte et l'exporter dans msg.txt
def saisir_message():
    message = input("Entrez votre message : ")
    with open("msg.txt", "w", encoding="utf-8") as f:
        f.write(message)
    return message

# 2. Lire le fichier et calculer les fréquences
def calculer_frequences(filename="msg.txt"):
    with open(filename, "r", encoding="utf-8") as f:
        texte = f.read()
    freq = {}
    for char in texte:
        if char in freq:
            freq[char] += 1
        else:
            freq[char] = 1
    return texte, freq

# 3. Calculer les probabilités
def calculer_probabilites(freq, total):
    prob = {}
    for char in freq:
        prob[char] = freq[char] / total
    return prob

# 4. Information propre (self-information)
def calculer_information_propre(prob):
    info = {}
    for char, p in prob.items():
        info[char] = -math.log2(p)
    return info

# 5. Probabilité totale
def calculer_probabilite_totale(prob):
    return sum(prob.values())

# 6. Entropie
def calculer_entropie(prob):
    H = 0
    for p in prob.values():
        H += p * (-math.log2(p))
    return H

# 7. Construire l’arbre de Huffman (sans heapq)
class Noeud:
    def __init__(self, char=None, freq=0, gauche=None, droite=None):
        self.char = char
        self.freq = freq
        self.gauche = gauche
        self.droite = droite

def construire_arbre_huffman(freq):
    # Liste de noeuds
    noeuds = [Noeud(char, f) for char, f in freq.items()]

    while len(noeuds) > 1:
        # Trier par fréquence
        noeuds = sorted(noeuds, key=lambda n: n.freq)

        # Prendre les deux plus petits
        n1 = noeuds.pop(0)
        n2 = noeuds.pop(0)

        # Créer un parent
        parent = Noeud(freq=n1.freq + n2.freq, gauche=n1, droite=n2)

        # Ajouter à la liste
        noeuds.append(parent)

    return noeuds[0]

# 8. Générer les codes Huffman
def generer_codes(noeud, prefix="", code_map=None):
    if code_map is None:
        code_map = {}
    if noeud.char is not None:
        code_map[noeud.char] = prefix
    else:
        generer_codes(noeud.gauche, prefix + "0", code_map)
        generer_codes(noeud.droite, prefix + "1", code_map)
    return code_map

# 9. Encoder le message
def encoder_message(message, codes):
    return "".join(codes[char] for char in message)

# --- Programme principal ---
if __name__ == "__main__":
    message = saisir_message()

    texte, freq = calculer_frequences()
    print("Fréquences :", freq)

    total = len(texte)
    prob = calculer_probabilites(freq, total)
    print("Probabilités :", prob)

    info_propre = calculer_information_propre(prob)
    print("Information propre :", info_propre)

    print("Probabilité totale :", calculer_probabilite_totale(prob))
    print("Entropie :", calculer_entropie(prob))

    arbre = construire_arbre_huffman(freq)
    codes = generer_codes(arbre)
    print("Codes Huffman :", codes)

    message_code = encoder_message(message, codes)
    print("Message codé :", message_code)
