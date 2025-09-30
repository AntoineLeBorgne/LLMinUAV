import ollama
import os
import time
import csv

# Chemin du fichier CSV
filename = "resultats.csv"

# Création ou ouverture du fichier CSV pour ajouter les résultats
with open(filename, mode="w", newline="", encoding="utf-8") as file:
    # Définir les noms des colonnes pour le CSV
    fieldnames = ["image_path", "temp_inference","ground_trues", "prediction"]

    # Initialiser l'écrivain CSV
    writer = csv.DictWriter(file, fieldnames=fieldnames)

    # Écrire l'en-tête du fichier CSV
    writer.writeheader()

    # Dossier contenant les images
    dataset =["fire","notfire"] 
    for elem in dataset :
        image_folder = f"ForestFireDataset/{elem}"
        files = os.listdir(image_folder)
        if elem == "fire":
            ground_trues = "Yes."
        else :
            ground_trues = "No."

        # Traitement de chaque image
        for image in files:

            # Chemin complet de l'image
            image_path = os.path.join(image_folder, image)

            # Enregistrer le temps d'inférence
            start_time = time.time()
            response = ollama.chat(
                model='llama3.2-vision:90b',
                messages=[{
                    'role': 'user',
                    'content': 'Do you detect a forest fire or the start of a forest fire in this photo ? Answer only yes or no and nothing else.',
                    'images': [image_path]
                }]
            )
            end_time = time.time()
            inference_time = end_time - start_time  # Calcul du temps d'inférence

            # Stocker les résultats dans le fichier CSV
            prediction = response['message']['content']  # La prédiction de Llama
            writer.writerow({
                "image_path": image_path,
                "temp_inference": f"{inference_time:.6f}",  # Temps d'inférence avec 6 décimales
                "ground_trues": ground_trues,
                "prediction": prediction
            })

print(f"Résultats sauvegardés dans {filename}")