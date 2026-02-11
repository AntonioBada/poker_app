import time
import json
import cv2
import numpy as np
import pyautogui
from riconoscimento import CardIdentifier 
# (Se usi la classe PokerVision per l'ancoraggio, integrala qui, 
# per ora faccio un esempio semplice senza ancoraggio per farti vedere come legge il file)

def carica_configurazione():
    try:
        with open("config.json", 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print("❌ ERRORE: Non trovo config.json! Lancia prima il Geometra.")
        exit()

def main():
    # 1. Carica le coordinate dal file
    config = carica_configurazione()
    print("✅ Configurazione caricata:", config.keys())
    
    cervello = CardIdentifier()
    
    print("🤖 Bot in ascolto...")
    
    while True:
        # Cattura schermo intero (o finestra se hai integrato PokerVision)
        screenshot = pyautogui.screenshot()
        frame = np.array(screenshot)
        frame = cv2.cvtColor(frame, cv2.COLOR_RGB2BGR) # Conversione colori per OpenCV
        
        # 2. Legge la Carta Sinistra usando i nomi salvati dal Geometra
        if 'carta_sx' in config:
            x, y, w, h = config['carta_sx'] # <--- Prende i numeri da solo!
            
            # Controllo di sicurezza per non uscire dallo schermo
            img_carta_sx = frame[y:y+h, x:x+w]
            
            # Riconoscimento
            rank, suit = cervello.identifica_carta(img_carta_sx)
            
            # Mostra a video per debug
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(frame, f"{rank}{suit}", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0,255,0), 2)
        
        # Mostra quello che vede il bot
        cv2.imshow("Bot View", frame)
        
        if cv2.waitKey(1) == ord('q'):
            break

if __name__ == "__main__":
    main()