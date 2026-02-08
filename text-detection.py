import easyocr
import cv2
from matplotlib import pyplot as plt
import numpy as np
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
IMAGE_PATH = 'C:/Users/Cli/Downloads/a.png' 
LANGUES_GROUPE_1 = ['ar', 'en'] 
LANGUES_GROUPE_2 = ['fr', 'en'] 
reader_groupe1 = easyocr.Reader(LANGUES_GROUPE_1)
reader_groupe2 = easyocr.Reader(LANGUES_GROUPE_2)
print(f"Lecture de l'image : {IMAGE_PATH}")
results_g1 = reader_groupe1.readtext(IMAGE_PATH)
results_g2 = reader_groupe2.readtext(IMAGE_PATH)
all_results = list(results_g1)
all_results.extend(results_g2)  
img = cv2.imread(IMAGE_PATH)
if img is None:
    print(f"Erreur : Impossible de charger l'image à l'emplacement '{IMAGE_PATH}'")
    exit()  
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
for (bbox, text, confidence) in all_results:
    if confidence < 0.5:
        continue
    pts = np.array(bbox, np.int32)
    pts = pts.reshape((-1, 1, 2))
    cv2.polylines(img_rgb, [pts], True, (0, 255, 3), 2)
    text_to_show = f"{text} ({confidence:.2f})"
    position = (int(bbox[0][0]), int(bbox[0][1] - 10))
    cv2.putText(img_rgb, text_to_show, position, cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
plt.figure(figsize=(12, 8))
plt.imshow(img_rgb)
plt.axis('off')
plt.title("Détection de texte ")
plt.show()
print("\n--- Résultats combinés de la détection ---")
if not all_results:
    print("Aucun texte n'a été détecté.")
else:
    for i, (bbox, text, confidence) in enumerate(all_results):
        print(f"Résultat {i+1}:")
        print(f"  - Texte : {text}")
        print(f"  - Confiance : {confidence:.4f}")
        print("-" * 20)
