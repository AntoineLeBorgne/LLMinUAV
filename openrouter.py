import os
import time
import csv
import base64
from openai import OpenAI

# Initialize OpenAI client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key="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",
)

model="anthropic/claude-3.5-haiku"


# Chemin du fichier CSV
filename = "claude-35-haiku.csv"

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
            ground_trues = "Yes"
        else :
            ground_trues = "No"

        # Traitement de chaque image
        for image in files:

            # Chemin complet de l'image
            image_path = os.path.join(image_folder, image)
            # Load and encode the image
            with open(image_path, "rb") as image_file:
                base64_image = base64.b64encode(image_file.read()).decode("utf-8")
            
            # Ajouter l'en-tête pour une image JPG
            image_data_uri = f"data:image/jpg;base64,{base64_image}"


            # Enregistrer le temps d'inférence
            start_time = time.time()

            # Send the request with the base64-encoded image
            completion = client.chat.completions.create(
                model=model,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": "In this image, do you detect a forest fire or the start of a forest fire ? Answer only \"Yes\" or \"No\" and nothing else."
                            },
                            {
                                "type": "image_url",
                                "image_url": {
                                "url": image_data_uri
                            }
                            }
                        ]
                    }
                ]
                        
            )
            

            end_time = time.time()
            inference_time = end_time - start_time  # Calcul du temps d'inférence

            # Stocker les résultats dans le fichier CSV
            #print(completion)
            prediction = completion.choices[0].message.content  # La prédiction
            writer.writerow({
                "image_path": image_path,
                "temp_inference": f"{inference_time:.6f}",  # Temps d'inférence avec 6 décimales
                "ground_trues": ground_trues,
                "prediction": prediction
            })

print(f"Résultats sauvegardés dans {filename}")
