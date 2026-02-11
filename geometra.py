import pyautogui
import json
import os
import time

# Tenta di importare cv2, se non c'è pazienza (ma serve per la confidence)
try:
    import cv2
except ImportError:
    cv2 = None

FILE_CONFIG = "config.json"
FILE_ANCHOR = "assets/anchor.png"

# --- Funzioni di utilità ---
def salva_configurazione(dati):
    # Salviamo i dati formattati bene nel file JSON
    with open(FILE_CONFIG, 'w') as f:
        json.dump(dati, f, indent=4)
    print(f"💾 Configurazione salvata in {FILE_CONFIG}")

def carica_configurazione():
    if os.path.exists(FILE_CONFIG):
        with open(FILE_CONFIG, 'r') as f:
            return json.load(f)
    return {}

def trova_ancora():
    print(f"🔍 Cerco l'ancora ({FILE_ANCHOR}) sullo schermo...")
    if not os.path.exists(FILE_ANCHOR):
        print(f"❌ ERRORE: Manca il file {FILE_ANCHOR}! Lancia prima 'crea_manuale.py'.")
        exit()
        
    try:
        # Se cv2 è presente usiamo confidence, altrimenti no
        if cv2:
            pos = pyautogui.locateOnScreen(FILE_ANCHOR, confidence=0.8, grayscale=True)
        else:
            print("⚠️ OpenCV non trovato, cerco corrispondenza esatta...")
            pos = pyautogui.locateOnScreen(FILE_ANCHOR, grayscale=True)

        if pos:
            # Convertiamo subito in int standard per evitare errori JSON dopo
            return int(pos.left), int(pos.top)
        else:
            print("❌ Ancora non trovata sullo schermo. Assicurati che il tavolo sia visibile.")
            exit()
    except Exception as e:
        print(f"❌ Errore durante la ricerca: {e}")
        exit()

def conto_alla_rovescia(secondi=3):
    print(f"⏳ Posiziona il mouse tra...", end=" ", flush=True)
    for i in range(secondi, 0, -1):
        print(f"{i}...", end=" ", flush=True)
        time.sleep(1)
    print("CLICK!")

# --- Funzione Principale ---
def ottieni_coordinate_relative():
    config = carica_configurazione()
    
    print("\n--- GEOMETRA RELATIVO v2 (Fix JSON) ---")
    anchor_x, anchor_y = trova_ancora()
    print(f"✅ Ancora trovata alle coordinate assolute: ({anchor_x}, {anchor_y})")
    
    print("\n💡 ISTRUZIONI: Ora mapperemo gli elementi rispetto all'ancora.")
    print("Usa il conto alla rovescia per posizionare il mouse senza fretta.")
    print("Elementi da mappare suggeriti: carta_sx, carta_dx, flop1, flop2, flop3, turn, river")
    print("-" * 60)

    while True:
        nome_area = input("\nInserisci nome area (es. 'carta_sx') [q per uscire]: ").strip()
        if nome_area.lower() == 'q': break
        
        # --- PUNTO 1: Alto a Sinistra ---
        input(f"Premi INVIO per avviare il timer per l'angolo in ALTO-SX di '{nome_area}'...")
        conto_alla_rovescia(3)
        abs_x1, abs_y1 = pyautogui.position() 
        
        # --- PUNTO 2: Basso a Destra ---
        input(f"Premi INVIO per avviare il timer per l'angolo in BASSO-DX di '{nome_area}'...")
        conto_alla_rovescia(3)
        abs_x2, abs_y2 = pyautogui.position() 
        
        # --- Calcoli ---
        w = abs_x2 - abs_x1
        h = abs_y2 - abs_y1
        
        rel_x = abs_x1 - anchor_x
        rel_y = abs_y1 - anchor_y
        
        if w <= 0 or h <= 0:
            print("⚠️ ERRORE: Hai invertito gli angoli o ti sei mosso male. Riprova.")
            continue
            
        # --- CORREZIONE ERRORE JSON ---
        # Avvolgiamo tutto in int() per assicurarci che siano numeri "semplici"
        config[nome_area] = [int(rel_x), int(rel_y), int(w), int(h)]
        
        print(f"✅ Area '{nome_area}' mappata: Offset ({rel_x}, {rel_y}), Dim ({w}x{h})")
        salva_configurazione(config)

if __name__ == "__main__":
    ottieni_coordinate_relative()