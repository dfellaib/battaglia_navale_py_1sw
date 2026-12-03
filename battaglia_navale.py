print("**** BATTAGLIA NAVALE v 0.3 ****")

# Init delle variabili e costanti
DIM_GRIGLIA = 5
NAVI_TOTALI = 3 
COLPI_DISPOSIZIONE = 10

SIMBOLO_NAVE = "N"
SIMBOLO_COLPITO = "X"
SIMBOLO_MANCATO = "O"
SIMBOLO_ACQUA = "~"

colpi_rimasti = COLPI_DISPOSIZIONE
caselle_colpite = 0 
navi_colpite = 0
navi_posizionate = 0

# ==== FUNZIONI ==== #

# La def può prendere un input da fuori (parametro) e poi eventualmente restituire 
# un valore all'esterno
def crea_griglia(simbolo): 
    griglia = [] # è utilizzabile solamente dentro la funzione crea_griglia

    # Nota, righe e colonne hanno stessa dimensione
    for _ in range(DIM_GRIGLIA): 
        nuova_riga = []
        for _ in range(DIM_GRIGLIA):
            nuova_riga.append(simbolo) # Vado a creare una riga lunga DIM_GRIGLIA fatta del simbolo 
        griglia.append(nuova_riga)

    return griglia
    
# Controllo se la coordinata è valida come numero (non distingue se ha già una nave)
def coordinata_valida(riga, colonna): 
    if (riga > DIM_GRIGLIA or colonna > DIM_GRIGLIA or riga < 0 or colonna < 0):
        return False 

def casella_occupata(riga, colonna): 
    if plancia_mare[riga][colonna] == SIMBOLO_NAVE: 
            return False # Posizione già occupata

def disponi_nave(riga, colonna): 
    if not coordinata_valida(riga, colonna) or casella_occupata(riga, colonna):
        return False
    else: 
        plancia_mare[riga][colonna] = SIMBOLO_NAVE
        return True

# pass lo uso se non ho ancora scritto il codice, è un "placeholder"
def stampa_griglia(plancia):
    pass


plancia_mare = crea_griglia(SIMBOLO_ACQUA)
plancia_tiri = crea_griglia(SIMBOLO_ACQUA) 

# [TEST - DA CANCELLARE]
disponi_nave(0,0)
print(disponi_nave(0,0)) # mi aspetto un False
disponi_nave(1,1)
disponi_nave(2,3)
disponi_nave(9,9) # TODO: provare ad invertire i controlli di riga 44

print(plancia_mare)
print(plancia_tiri)