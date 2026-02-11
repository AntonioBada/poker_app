import tkinter as tk

def mostra_overlay(testo_consiglio, colore_sfondo):
    root = tk.Tk()
    root.title("Poker Assistant")
    
    # Rimuove i bordi della finestra e la tiene sempre sopra tutto
    root.overrideredirect(True) 
    root.attributes('-topmost', True)
    
    # Posizione (es. in alto a destra)
    root.geometry("300x100+100+100") 
    
    label = tk.Label(root, text=testo_consiglio, font=("Arial", 14, "bold"), bg=colore_sfondo, fg="white")
    label.pack(expand=True, fill='both')
    
    # Chiude la finestra dopo 3 secondi (simulazione aggiornamento)
    root.after(3000, root.destroy) 
    root.mainloop()

# Esempio di utilizzo nel bot:
mostra_overlay("✅ CALL\nEquity: 60%", "green")