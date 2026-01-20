import math

texte = "institut supérieur du numérique"


def compter_lettres(texte):
    comptes = {}
    for lettre in texte:
        if lettre in comptes:
            comptes[lettre] += 1
        else:
            comptes[lettre] = 1
    return comptes


def calculer_probabilites(comptes, total):
    probas = {}
    for lettre, compte in comptes.items():
        probas[lettre] = compte / total
    return probas


def trier_symboles(probas):
    items = list(probas.items())
    n = len(items)
    for i in range(n):
        for j in range(n - i - 1):
            if items[j][1] < items[j + 1][1]:
                items[j], items[j + 1] = items[j + 1], items[j]
    return items


def diviser_groupe(symboles):
    total = sum(freq for _, freq in symboles)
    meilleur_coupure = 0
    meilleure_diff = float('inf')

    for i in range(1, len(symboles)):
        somme_gauche = sum(freq for _, freq in symboles[:i])
        difference = abs(2 * somme_gauche - total)
        if difference < meilleure_diff:
            meilleure_diff = difference
            meilleur_coupure = i

    return meilleur_coupure


codes = {}


def faire_shannon_fano(symboles, prefixe=""):
    if len(symboles) == 1:
        codes[symboles[0][0]] = prefixe
        return

    coupure = diviser_groupe(symboles)
    faire_shannon_fano(symboles[:coupure], prefixe + "0")
    faire_shannon_fano(symboles[coupure:], prefixe + "1")


comptes = compter_lettres(texte)
probas = calculer_probabilites(comptes, len(texte))
symboles = trier_symboles(probas)
faire_shannon_fano(symboles)

entropie = 0
for _, p in symboles:
    if p > 0:
        entropie -= p * math.log2(p)

longueur_moy = 0
for lettre, p in symboles:
    longueur_moy += p * len(codes[lettre])

message_code = ""
for lettre in texte:
    message_code += codes[lettre]

bits_origine = len(texte) * 8
bits_comprime = len(message_code)
taux = (1 - bits_comprime / bits_origine) * 100
efficacite = (entropie / longueur_moy) * 100 if longueur_moy > 0 else 0

print("RÉSULTATS POUR:", texte)
print("\nCodes Shannon-Fano:")
for lettre, p in symboles:
    print(f"'{lettre}': {p:.4f} -> {codes[lettre]}")

print(f"\n1. Entropie H = {entropie:.4f} bits")
print(f"2. Longueur moyenne L = {longueur_moy:.4f} bits")
print(f"3. Message: {bits_origine} → {bits_comprime} bits")
print(f"4. Taux compression = {taux:.2f}%")
print(f"5. Efficacité = {efficacite:.2f}%")

print(f"\nMessage encodé:\n{message_code}")