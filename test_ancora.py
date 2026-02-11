import pyautogui
import cv2
import numpy as np

def test_visivo():
    print("🔍 Cerco l'ancora con confidence 0.8...")
    
    try:
        # Fai uno screenshot di tutto lo schermo
        screenshot = pyautogui.screenshot()
        img_schermo = np.array(screenshot)
        img_schermo = cv2.cvtColor(img_schermo, cv2.COLOR_RGB2BGR)
        
        # Cerca l'ancora
        # NOTA: confidence=0.8 potrebbe essere troppo basso (tollerante)
        pos = pyautogui.locateOnScreen('assets/anchor.png', confidence=0.8, grayscale=True)
        
        if pos:
            print(f"❌ ERRORE: Ho trovato l'ancora anche se non dovresti vederla! A: {pos}")
            
            # Disegna un rettangolo rosso dove dice di averla trovata
            x, y, w, h = pos.left, pos.top, pos.width, pos.height
            cv2.rectangle(img_schermo, (x, y), (x+w, y+h), (0, 0, 255), 5)
            
            # Mostra l'immagine
            # Riduco l'immagine se hai uno schermo molto grande (es. 4k) per farla entrare
            img_small = cv2.resize(img_schermo, (0,0), fx=0.5, fy=0.5) 
            
            cv2.imshow("FALSO POSITIVO RILEVATO", img_small)
            print("Guarda la finestra che si è aperta. Vedi il rettangolo rosso? Quello è l'errore.")
            cv2.waitKey(0)
            cv2.destroyAllWindows()
        else:
            print("✅ Ottimo: Non vedo il tavolo (corretto se è nascosto).")

    except Exception as e:
        print(e)

if __name__ == "__main__":
    test_visivo()