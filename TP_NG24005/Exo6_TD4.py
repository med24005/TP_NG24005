def compresser_rle(image_bits):
    """
    Compresse une image représentée par une chaîne de bits en RLE.

    Args:
        image_bits: Chaîne de bits (ex: "111000111000111")

    Returns:
        Liste des longueurs des suites de bits identiques
    """
    if not image_bits:
        return []

    comprimee = []
    compteur = 1
    bit_courant = image_bits[0]

    for i in range(1, len(image_bits)):
        if image_bits[i] == bit_courant:
            compteur += 1
        else:
            comprimee.append(compteur)
            bit_courant = image_bits[i]
            compteur = 1

    comprimee.append(compteur)
    return comprimee


def calculer_gain_compression(bits_originaux, donnees_rle):
    """
    Calcule le gain de compression RLE.

    Args:
        bits_originaux: Chaîne de bits originale
        donnees_rle: Liste des longueurs retournée par compresser_rle()

    Returns:
        Tuple (gain_bits, taux_compression)
    """
    taille_originale = len(bits_originaux)

    # Pour RLE simple, chaque nombre est stocké sur 8 bits (1 octet)
    taille_compressee = len(donnees_rle) * 8

    gain = taille_originale - taille_compressee
    taux = (gain / taille_originale) * 100 if taille_originale > 0 else 0

    return gain, taux


# Exemple d'utilisation avec une image hypothétique
if __name__ == "__main__":
    # Exemple: image avec des bandes alternées de 1 et 0
    image_exemple = "11111000001111100000111110000011111"

    # 1. Compression
    comprime = compresser_rle(image_exemple)
    print(f"Image originale: {image_exemple}")
    print(f"Données RLE: {comprime}")
    print(f"Taille originale: {len(image_exemple)} bits")
    print(f"Taille RLE: {len(comprime)} nombres → {len(comprime) * 8} bits")

    # 2. Calcul du gain
    gain, taux = calculer_gain_compression(image_exemple, comprime)
    print(f"\nGain de compression: {gain} bits")
    print(f"Taux de compression: {taux:.2f}%")