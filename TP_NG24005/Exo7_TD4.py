def compresser_lz78(texte):
    if not texte:
        return []

    dictionnaire = {"": 0}
    resultat = []
    buffer = ""
    index = 1

    for caractere in texte:
        nouveau_buffer = buffer + caractere
        if nouveau_buffer in dictionnaire:
            buffer = nouveau_buffer
        else:
            resultat.append((dictionnaire[buffer], caractere))
            dictionnaire[nouveau_buffer] = index
            index += 1
            buffer = ""

    if buffer:
        resultat.append((dictionnaire[buffer], ""))

    return resultat


def decompresser_lz78(compresse):
    if not compresse:
        return ""

    dictionnaire = {0: ""}
    resultat = []
    index = 1

    for (code, caractere) in compresse:
        mot = dictionnaire[code] + caractere
        resultat.append(mot)
        dictionnaire[index] = mot
        index += 1

    return "".join(resultat)


def compresser_lz78_trie(texte):
    if not texte:
        return []

    dictionnaire = [""]
    resultat = []
    buffer = ""

    for caractere in texte:
        nouveau_buffer = buffer + caractere

        # Recherche dichotomique dans le dictionnaire trié
        gauche, droite = 0, len(dictionnaire) - 1
        trouve = -1

        while gauche <= droite:
            milieu = (gauche + droite) // 2
            if dictionnaire[milieu] == nouveau_buffer:
                trouve = milieu
                break
            elif dictionnaire[milieu] < nouveau_buffer:
                gauche = milieu + 1
            else:
                droite = milieu - 1

        if trouve != -1:
            buffer = nouveau_buffer
        else:
            # Recherche du préfixe (buffer) dans le dictionnaire
            gauche, droite = 0, len(dictionnaire) - 1
            index_buffer = -1
            while gauche <= droite:
                milieu = (gauche + droite) // 2
                if dictionnaire[milieu] == buffer:
                    index_buffer = milieu
                    break
                elif dictionnaire[milieu] < buffer:
                    gauche = milieu + 1
                else:
                    droite = milieu - 1

            resultat.append((index_buffer, caractere))

            # Ajout au dictionnaire en position triée
            position = 0
            while position < len(dictionnaire) and dictionnaire[position] < nouveau_buffer:
                position += 1
            dictionnaire.insert(position, nouveau_buffer)

            buffer = ""

    if buffer:
        gauche, droite = 0, len(dictionnaire) - 1
        index_buffer = -1
        while gauche <= droite:
            milieu = (gauche + droite) // 2
            if dictionnaire[milieu] == buffer:
                index_buffer = milieu
                break
            elif dictionnaire[milieu] < buffer:
                gauche = milieu + 1
            else:
                droite = milieu - 1
        resultat.append((index_buffer, ""))

    return resultat


# Test du programme
if __name__ == "__main__":
    # Test 1: Version standard
    print("=== TEST ALGORITHME LZ78 ===")
    texte_test = "abracadabra"
    print(f"Texte original: {texte_test}")

    compresse = compresser_lz78(texte_test)
    print(f"Compression LZ78: {compresse}")

    decompresse = decompresser_lz78(compresse)
    print(f"Décompression: {decompresse}")
    print(f"Vérification: {texte_test == decompresse}")

    # Test 2: Version avec dictionnaire trié
    print("\n=== VERSION AVEC DICTIONNAIRE TRIÉ ===")
    compresse_trie = compresser_lz78_trie(texte_test)
    print(f"Compression LZ78 trié: {compresse_trie}")

    # La décompression est la même
    decompresse_trie = decompresser_lz78(compresse_trie)
    print(f"Décompression: {decompresse_trie}")
    print(f"Vérification: {texte_test == decompresse_trie}")

    # Test 3: Test sur un texte plus long
    print("\n=== TEST SUR TEXTE LONG ===")
    texte_long = "institut supérieur du numérique"
    print(f"Texte original: {texte_long}")

    compresse_long = compresser_lz78(texte_long)
    print(f"Nombre de tuples: {len(compresse_long)}")
    print(f"Compression: {compresse_long}")

    # Calcul du taux de compression
    taille_originale = len(texte_long) * 8  # en bits (ASCII)
    taille_compressee = len(compresse_long) * (8 + 8)  # chaque tuple: (code 8 bits, caractère 8 bits)
    taux = (1 - taille_compressee / taille_originale) * 100

    print(f"\nTaille originale: {taille_originale} bits")
    print(f"Taille compressée: {taille_compressee} bits")
    print(f"Taux de compression: {taux:.2f}%")

    # Test de décompression
    decompresse_long = decompresser_lz78(compresse_long)
    print(f"\nDécompression réussie: {texte_long == decompresse_long}")