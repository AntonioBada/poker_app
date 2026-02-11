import pyautogui
import cv2
import numpy as np
import os
import time

def crea_ancora_timer():
    if not os.path.exists("assets"):
        os.makedirs("assets")

    print("\n--- CREATORE DI ANCORA (MODALITÀ TIMER) ---")
    print("1. Apri il tavolo da gioco.")
    print("2. Tra 5 secondi catturerò la posizione del mouse.")
    print("   Preparati a mettere il cursore su un punto FISSO (es. Logo/Angolo in alto a sx).")
    
    input("Premi INVIO adesso per far partire il conto alla rovescia...")

    print("\n⏳ CORRI! Posiziona il mouse. Catturo tra:")
    for i in range(5, 0, -1):
        print(f"{i}...")
        time.sleep(1)
    
    # Prende la posizione DOPO il conto alla rovescia
    x, y = pyautogui.position()
    print(f"\n📸 CLICK! Preso punto: ({x}, {y})")
    
    # Cattura un quadrato di 60x60 pixel (abbastanza per un logo piccolo)
    w, h = 60, 60 
    
    # Scatta lo screenshot
    screenshot = pyautogui.screenshot(region=(x, y, w, h))
    
    # Salva
    percorso_file = "assets/anchor.png"
    screenshot.save(percorso_file)
    
    print(f"✅ Fatto! Immagine salvata in: {percorso_file}")
    
    # Mostra l'immagine per conferma
    img = cv2.cvtColor(np.array(screenshot), cv2.COLOR_RGB2BGR)
    
    # Ingrandisco l'immagine per fartela vedere meglio (Zoom 3x)
    img_grande = cv2.resize(img, (200, 200), interpolation=cv2.INTER_NEAREST)
    
    cv2.imshow("Ecco la tua Ancora (Ingrandita)", img_grande)
    print("Premi un tasto qualsiasi sulla finestra dell'immagine per chiudere.")
    cv2.waitKey(0)
    cv2.destroyAllWindows()

if __name__ == "__main__":
    crea_ancora_timer()