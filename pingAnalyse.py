import re
import matplotlib.pyplot as plt
import numpy as np

# Étape 1 : Charger les données depuis le fichier
latencies = []
with open("latence.txt", "r") as file:
    for line in file:
        # Extraire les valeurs après "time=" grâce à une expression régulière
        match = re.search(r"time=(\d+\.\d+)", line)
        if match:
            latencies.append(float(match.group(1)))

# Étape 2 : Vérifier les données
if not latencies:
    print("Aucune valeur de latence trouvée dans le fichier.")
else:
    # Étape 3 : Calculer la distribution des probabilités avec davantage d'intervalles
    latencies = np.array(latencies)  # Convertir en tableau NumPy pour faciliter les calculs
    num_bins = 100  # Augmenter le nombre d'intervalles pour une courbe plus lisse
    counts, bin_edges = np.histogram(latencies, bins=num_bins, density=True)  # Histogramme avec densité
    probabilities = counts * np.diff(bin_edges)  # Calcul des probabilités pour chaque bin
    
    # Étape 4 : Tracer le graphique
    plt.figure(figsize=(12, 6))
    plt.plot(bin_edges[:-1], probabilities, marker='o', markersize=2, linestyle='-', color="skyblue", label="Probabilité")
    plt.fill_between(bin_edges[:-1], probabilities, color="skyblue", alpha=0.4)  # Remplir sous la courbe

    # Ajouter des titres et labels
    plt.title("Distribution des probabilités de latence", fontsize=16)
    plt.xlabel("Latence (ms)", fontsize=14)
    plt.ylabel("Probabilité", fontsize=14)
    plt.grid(axis="y", linestyle="--", alpha=0.7)
    plt.legend(fontsize=12)
    
    # Étape 5 : Sauvegarder et afficher
    plt.savefig("distribution_probabilites_detailee.png")
    plt.show()
