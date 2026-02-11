import cv2
import numpy as np
import pyautogui
import os

def seleziona_ancora_manuale():
    print("--- CHIRURGO DELL'ANCORA ---")
    print("1. Sto per fare uno screenshot del tuo schermo.")
    print("2. Ti aprirò una finestra con l'immagine.")
    print("3. Usa il MOUSE per disegnare un rettangolo intorno all'ancora (es. 'Gioco Responsabile').")
    print("4. Premi INVIO o SPAZIO per confermare il ritaglio.")
    print("5. Premi 'c' per annullare.")
    
    input("Assicurati che il tavolo sia visibile e premi INVIO...")
    
    # 1. Cattura schermo intero
    screenshot = pyautogui.screenshot()
    img = np.array(screenshot)
    img = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    
    # 2. Lascia che l'utente disegni il rettangolo (ROI Selector)
    # Si aprirà una finestra: disegna col mouse e premi SPACE/ENTER
    print("Disegna il rettangolo e premi SPAZIO...")
    r = cv2.selectROI("SELEZIONA L'ANCORA (Premi SPAZIO per salvare)", img, showCrosshair=True)
    cv2.destroyAllWindows()
    
    # r contiene (x, y, w, h)
    if r[2] == 0 or r[3] == 0:
        print("❌ Nessuna selezione effettuata.")
        return

    # 3. Ritaglia
    im_crop = img[int(r[1]):int(r[1]+r[3]), int(r[0]):int(r[0]+r[2])]

    # 4. Salva nella cartella corretta
    if not os.path.exists("assets"):
        os.makedirs("assets")
        
    percorso = "assets/anchor.png"
    cv2.imwrite(percorso, im_crop)
    
    print(f"\n✅ Salvato perfettamente in: {percorso}")
    print("Ora lancia 'mappatore.py', dovrebbe funzionare al 100%.")

if __name__ == "__main__":
    seleziona_ancora_manuale()