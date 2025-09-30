import csv
import numpy as np

# Chemin du fichier CSV
filename = "resultats.csv"

# Initialisation des compteurs
TP = 0  # Vrai positifs (True Positives)
FP = 0  # Faux positifs (False Positives)
TN = 0  # Vrai négatifs (True Negatives)
FN = 0  # Faux négatifs (False Negatives)
no_answer = 0  # Nombre de prédictions non fournies

total_images = 0  # Nombre total d'images traitées
total_inference_time = []

# Lire le fichier CSV
with open(filename, mode="r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    
    for row in reader:
        ground_truth = row["ground_truth"].strip()  # Label réel
        prediction = row["prediction"].strip()  # Prédiction du modèle
        inference_time = float(row["temp_inference"])  # Temps d'inférence
        
        if ground_truth == "Yes.":
            if prediction in ["Yes", "Yes."]:
                TP += 1  # Correct fire detection
            elif prediction in ["No", "No."]:
                FN += 1  # Missed fire
            else:
                no_answer += 1
        elif ground_truth == "No.":
            if prediction in ["Yes", "Yes."]:
                FP += 1  # False fire detection
            elif prediction in ["No", "No."]:
                TN += 1  # Correct non-fire detection
            else:
                no_answer += 1
                
        # Stocker le temps d'inférence
        total_inference_time.append(inference_time)
        total_images += 1

# Calcul des métriques
accuracy = ((TP + TN) / total_images) * 100 if total_images > 0 else 0
precision = (TP / (TP + FP)) * 100 if (TP + FP) > 0 else 0
recall = (TP / (TP + FN)) * 100 if (TP + FN) > 0 else 0
f1_score = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0

# Calcul du temps d'inférence moyen
average_inference_time = np.mean(total_inference_time) if total_images > 0 else 0
ec_inference_time = np.std(total_inference_time) if total_images > 0 else 0

# Affichage des résultats
print(filename)
print(f"Exactitude (Accuracy) : {accuracy:.2f}%")
print(f"Précision (Precision) : {precision:.2f}%")
print(f"Rappel (Recall) : {recall:.2f}%")
print(f"Score F1 : {f1_score:.2f}%")
print(f"Temps d'inférence moyen ± écart-type : {average_inference_time:.6f} ± {ec_inference_time:.2f} secondes")
print(f"Incapacité à répondre : {no_answer / total_images * 100:.2f}%")
