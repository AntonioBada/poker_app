import cv2
import numpy as np
import os

class CardIdentifier:
    def __init__(self):
        # Dizionari per salvare le immagini caricate
        self.ranks_templates = {}
        self.suits_templates = {}
        
        # Carichiamo i template all'avvio
        print("📂 Caricamento template carte...")
        self._carica_template("assets/ranks", self.ranks_templates)
        self._carica_template("assets/suits", self.suits_templates)
        print("✅ Template caricati con successo!")

    def _carica_template(self, percorso, dizionario):
        """Carica le immagini da una cartella e le converte in scala di grigi"""
        if not os.path.exists(percorso):
            print(f"⚠️ ATTENZIONE: La cartella {percorso} non esiste!")
            return

        for file in os.listdir(percorso):
            if file.endswith(".png") or file.endswith(".jpg"):
                # Leggi l'immagine
                img = cv2.imread(os.path.join(percorso, file), 0) # 0 = Scala di grigi
                
                # Il nome del file senza estensione diventa la chiave (es. "K.png" -> "K")
                nome = os.path.splitext(file)[0]
                dizionario[nome] = img

    def identifica_carta(self, immagine_ritagliata, soglia=0.7):
        """
        Prende l'immagine ritagliata di una carta (da screenshot)
        e restituisce il Rank e il Seme.
        """
        # 1. Converti l'input in scala di grigi
        if len(immagine_ritagliata.shape) == 3:
            img_gray = cv2.cvtColor(immagine_ritagliata, cv2.COLOR_BGR2GRAY)
        else:
            img_gray = immagine_ritagliata

        # 2. Trova il Rank (Numero/Figura)
        best_rank = "Unknown"
        max_val_rank = 0
        
        for nome, template in self.ranks_templates.items():
            # Match Template
            # Nota: Il template deve essere PIÙ PICCOLO dell'immagine ritagliata
            if template.shape[0] > img_gray.shape[0] or template.shape[1] > img_gray.shape[1]:
                continue # Salta se il template è più grande dell'immagine catturata
                
            res = cv2.matchTemplate(img_gray, template, cv2.TM_CCOEFF_NORMED)
            min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)
            
            if max_val > max_val_rank:
                max_val_rank = max_val
                best_rank = nome

        # 3. Trova il Seme
        best_suit = "Unknown"
        max_val_suit = 0
        
        for nome, template in self.suits_templates.items():
            if template.shape[0] > img_gray.shape[0] or template.shape[1] > img_gray.shape[1]:
                continue

            res = cv2.matchTemplate(img_gray, template, cv2.TM_CCOEFF_NORMED)
            min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)
            
            if max_val > max_val_suit:
                max_val_suit = max_val
                best_suit = nome
        
        # Restituisci risultato solo se supera la soglia di sicurezza
        if max_val_rank < soglia: best_rank = "?"
        if max_val_suit < soglia: best_suit = "?"
        
        return best_rank, best_suit

# --- TEST RAPIDO ---
if __name__ == "__main__":
    # Per testare, carica manualmente una immagine di test se ce l'hai
    # img_test = cv2.imread("test_carta.png")
    # bot = CardIdentifier()
    # rank, suit = bot.identifica_carta(img_test)
    # print(f"Carta Riconosciuta: {rank} di {suit}")
    pass