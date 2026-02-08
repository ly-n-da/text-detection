# Détecteur de Texte Multi-Langues avec EasyOCR

Ce projet Python utilise la bibliothèque **EasyOCR** pour détecter du texte dans des images, peu importe la langue, et dessine des boîtes de détection (bounding boxes) autour du texte identifié.

Il est spécifiquement conçu pour gérer les groupes de langues incompatibles au sein d'EasyOCR (comme l'arabe et le français) en utilisant plusieurs instances de reconnaissance.

![Python Version](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

##  Fonctionnalités

-   **Support Multi-Langues** : Détecte le texte dans plus de 80 langues.
-   **Gestion des Groupes Incompatibles** : Gère intelligemment les langues qui ne peuvent pas être utilisées dans le même modèle (ex: Arabe + Français).
-   **Visualisation Claire** : Dessine des boîtes vertes autour du texte détecté et affiche le texte et le score de confiance au-dessus.
-   **Sortie Détaillée** : Affiche les résultats (texte, confiance, coordonnées) à la fois dans une fenêtre graphique et dans la console.
-   **Facile à Configurer** : Il suffit de modifier quelques variables pour changer l'image d'entrée et les langues à détecter.

## 📋 Prérequis

-   Python 3.7 ou supérieur.
-   Une installation fonctionnelle de `pip`.

## 🚀 Installation

Installez les bibliothèques nécessaires avec la commande suivante :

```bash
pip install easyocr opencv-python matplotlib numpy