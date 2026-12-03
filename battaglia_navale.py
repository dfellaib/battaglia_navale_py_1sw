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
    
# Disponi le navi 
def disponi_nave(): 
    pass

# pass lo uso se non ho ancora scritto il codice, è un "placeholder"
def stampa_griglia(plancia):
    pass


plancia_mare = crea_griglia(SIMBOLO_ACQUA)
plancia_tiri = crea_griglia(SIMBOLO_ACQUA) 

print(plancia_mare)
print(plancia_tiri)