import csv
import numpy as np

# Chemin du fichier CSV
filename = "pixtral-12b.csv"

# Initialisation des compteurs pour les précisions, exactitudes et réussites séparées
vrai_positifs_feu = 0  # True positives (feu)
faux_positifs_feu = 0  # False positives (feu)
vrai_negatifs_non_feu = 0  # True negatives (non-feu)
faux_negatifs_non_feu = 0  # False negatives (non-feu)
total_feu = 0  # Nombre total d'images avec feu (ground_truth == "Yes.")
total_non_feu = 0  # Nombre total d'images sans feu (ground_truth == "No.")

no_answer = 0

total_images = 0  # Nombre total d'images traitées
total_inference_time=[]
# Lire le fichier CSV et récupérer les prédictions et le temps d'inférence
with open(filename, mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    
    # Parcourir toutes les lignes et compter les prédictions
    for row in reader:
        ground_truth = row["ground_trues"]  # Label réel
        prediction = row["prediction"]  # Prédiction du modèle
        inference_time = float(row["temp_inference"])  # Temps d'inférence
        
        if ground_truth == "Yes":
            if prediction == "Yes." or prediction == "Yes" :
                vrai_positifs_feu += 1  # Prédiction correcte de feu
            elif prediction == "No." or prediction == "No":
                 faux_negatifs_non_feu += 1
            else :
                no_answer += 1
        else : #ground_trues = "No"
            if prediction == "Yes." or prediction == "Yes" :
                faux_positifs_feu += 1
            elif prediction == "No." or prediction == "No":
                 vrai_negatifs_non_feu += 1
            else :
                no_answer += 1   
        # Ajouter le temps d'inférence à la somme totale
        total_inference_time.append(inference_time)
        total_images += 1  # Compter chaque image

# Calcul de la précision pour feu
if (vrai_positifs_feu + faux_positifs_feu) > 0:
    precision_feu = (vrai_positifs_feu / (vrai_positifs_feu + faux_positifs_feu)) * 100
else:
    precision_feu = 0

# Calcul de la précision pour non-feu
if (vrai_negatifs_non_feu + faux_negatifs_non_feu) > 0:
    precision_non_feu = (vrai_negatifs_non_feu / (vrai_negatifs_non_feu + faux_negatifs_non_feu)) * 100
else:
    precision_non_feu = 0

# Calcul du temps d'inférence moyen
if total_images > 0:
    average_inference_time = np.mean(total_inference_time)
    ecart_type_inference_time = np.std(total_inference_time)
else:
    average_inference_time = 0

# Affichage des résultats
print(filename)
print(f"Précision Feu (Yes) : {precision_feu:.2f}%")
print(f"Précision Non-Feu (No) : {precision_non_feu:.2f}%")
print(f"Temps d'inférence moyen + latence : {average_inference_time:.6f} ± {ecart_type_inference_time:.2f} secondes")
print(f"Incapacité à répondre : {no_answer/total_images * 100}%")