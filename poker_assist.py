from treys import Card, Evaluator, Deck
import time

# Inizializza il valutatore
evaluator = Evaluator()

def calcola_consiglio(mie_carte, carte_tavolo, pot_totale, costo_per_chiamare):
    """
    Questa funzione è il "Cervello" matematico.
    """
    
    # 1. Calcola il punteggio attuale della mano
    # (Treys usa numeri bassi per mani forti, alti per mani deboli)
    punteggio = evaluator.evaluate(carte_tavolo, mie_carte)
    classe_mano = evaluator.get_rank_class(punteggio)
    nome_mano = evaluator.class_to_string(classe_mano)
    
    print(f"\n--- SITUAZIONE ---")
    print(f"Hai in mano: {nome_mano}")
    
    # 2. Calcolo Semplificato dell'Equity (Probabilità di vittoria)
    # In un bot reale, qui si fa una simulazione Monte Carlo (si simulano 1000 mani future)
    # Per ora usiamo una stima basata sulla forza della mano attuale (semplificata)
    # Più il punteggio è basso, più la mano è forte.
    equity_stimata = (7462 - punteggio) / 7462 * 100 
    
    # 3. Calcolo Pot Odds
    # Esempio: Il piatto è 100€, l'avversario punta 50€.
    # Pot Totale diventa 150€. Tu devi mettere 50€ per vedere.
    # Odds = 50 / (150 + 50) = 0.25 (25%)
    if costo_per_chiamare > 0:
        pot_odds = costo_per_chiamare / (pot_totale + costo_per_chiamare) * 100
    else:
        pot_odds = 0

    print(f"La tua Equity stimata: {equity_stimata:.1f}%")
    print(f"Pot Odds richieste: {pot_odds:.1f}%")

    # 4. IL CONSIGLIO
    print(f"\n>>> CONSIGLIO DELL'ASSISTENTE <<<")
    
    if equity_stimata > pot_odds:
        margine = equity_stimata - pot_odds
        if margine > 20:
            print("🚀 ALL-IN o RAISE FORTE! (Hai un vantaggio enorme)")
        elif margine > 5:
            print("✅ CALL / RAISE (Sei in vantaggio matematico)")
        else:
            print("⚠️ CALL MARGINALE (Gioca con cautela)")
    else:
        print("❌ FOLD (Non ne vale la pena matematicamente)")
    print("---------------------------------")

# --- SIMULAZIONE DI QUELLO CHE VEDE IL BOT ---
# Immagina che OpenCV abbia letto queste carte dallo schermo:

# Le tue carte: Asso di Cuori e Re di Cuori
mie_carte_lette = [Card.new('Ah'), Card.new('Kh')] 

# Carte sul tavolo: 10 Cuori, Jack Cuori, 2 Picche
tavolo_letto = [Card.new('Th'), Card.new('Jh'), Card.new('2s')]

# Dati letti dall'OCR sui numeri del piatto
piatto_corrente = 100  # C'è 100 nel piatto
da_pagare = 20         # L'avversario ha puntato 20

# Eseguiamo l'analisi
calcola_consiglio(mie_carte_lette, tavolo_letto, piatto_corrente, da_pagare)