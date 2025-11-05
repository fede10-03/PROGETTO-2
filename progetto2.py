# definire variabili per rappresentare nome,cognome,cf,età,peso e lista delle analisi effettuate (lista di stringhe)

# Parte 1

import numpy as np

nome = "Franco"

cognome = "Bianchi"

codice_fiscale = " CSTFRC94A20A290Y"

età = 25

peso = 65.5

paziente1 = {"nome": "Franco",
             "cognome" : "Bianchi",
             "codice_fiscale" : "CSTFRC94A20A290Y",
             "età" : 25,
             "peso" :65.5}

print (paziente1)

paziente2 = {"nome": "Gino",
             "cognome" : "Rossi",
             "codice_fiscale" : "CSTLGU65A29Y429F",
             "età" : 55,
             "peso" :90.7}

print (paziente2)

paziente3 = {"nome": "Francesca",
             "cognome" : "Verdi",
             "codice_fiscale" : "VRDFRC89A19A340Y",
             "età" : 36,
             "peso" :48.5}




# Parte 2

class Paziente :

    def __init__ (self , nome , cognome , codice_fiscale , età , peso , analisi_effettuate, risultato_analisi , medico) :

        self.nome = nome

        self.cognome = cognome

        self.codice_fiscale = codice_fiscale

        self.età = età

        self.peso = peso

        self.analisi_effettuate = analisi_effettuate

        self.risultato_analisi = np.array(risultato_analisi)

        self.medico = medico


    
    
    def statistiche_analisi (self) :

        media = np.mean(self.risultato_analisi)
        minimo = np.min(self.risultato_analisi)
        massimo = np.max(self.risultato_analisi)
        deviazione_standard = np.std(self.risultato_analisi)

        return {
            "Media" : media ,
            "Minimo" : minimo ,
            "Massimo" : massimo,
            "devstd" : deviazione_standard
        }

    def scheda_personale (self):

        scheda = (
            
            f" Nome : {self.nome}\n"
            f" Cognome : {self.cognome}\n"
            f" Codice Fiscale : {self.codice_fiscale}\n"
            f" Età : {self.età} anni \n"
            f" Peso : {self.peso} kg \n"
            f" Analisi effettuate : {self.analisi_effettuate}\n"
            f" Risultati analisi : {self.risultato_analisi}"
        )

        return scheda
     
    

class Medico :

    def __init__ (self, nome_medico, cognome_medico , specializzazione) :

        self.nome_medico = nome_medico

        self.cognome_medico = cognome_medico

        self.speciliazzazione = specializzazione

    def scheda_medico (self):

        return f" Il dott. {self.nome_medico} {self.cognome_medico} ( {self.speciliazzazione})"


    
    def visita_paziente (self , paziente) :

        return print (f" Il medico {self.nome_medico} {self.cognome_medico} sta visitando il paziente {paziente.nome} {paziente.cognome}")



class Analisi :

    def __init__(self , colesterolo , glicemia  ):

        self.glicemia = glicemia

        self.colesterolo = colesterolo


    def valuta (self):

        if self.glicemia < 120 :

            print ("Il valore della glicemia è nella norma ")

        else :

            print ("Il valore è sballato. Recarsi dal medico")

        if self.colesterolo < 200 :

            print (" Il Valore del colesterolo è nella norma")

        else :

            print (" Il valore è sballato . Recarsi dal medico")


analisi1 = Analisi(200,300)
analisi1.valuta()


# Parte 3

glicemie = np.array ([110,150,98,100,250,78,85,90,65,147])

print("\nValori di glicemia per dieci pazienti;",glicemie)

media = np.mean(glicemie)
print("Media glicemia:",media)

valore_massimo = np.max(glicemie)
print("valore massimo:",valore_massimo)

valore_minimo = np.min(glicemie)
print ("Valore minimo :",valore_minimo)

deviazione_standard = np.std(glicemie)
print("Dev standard:",deviazione_standard)


def main():


    m1 = Medico ("Francesca" , "Rossi" , "Cardiologia")
    m2 = Medico ("Federico", "Bianchi" , "endocrinologia")
    m3 = Medico ("Tommaso", "Verdi", "Internista")

    medici = [m1 , m2 , m3]


    p1 = Paziente( "Franco", "Bianchi", "VRDFRC89A19A340Y",25,65.6  ,["Glicemia", "Colesterolo"," Trigliceridi"],[ 100 , 180,160], m1)
    p2 = Paziente("Andrea","Picco","VRDFRC89A19A340Y", 30, 70  ,["glicemia", "colesterolo", "Trigliceridi"],[ 100 , 180, 120],m1)
    p3 = Paziente("Gino","Rossi","VRDFRC89A19A340Y", 45, 65.6  ,  ["glicemia", "colesterolo" , "Emoglobina"], [ 100 , 180, 200],m1)
    p4 = Paziente("Ambra","Neri", "VRDFRC89A19A340Y",50, 65.6  ,  ["glicemia", "colesterolo", "Vitamia D"], [ 100 , 180, 25],m2)
    p5 = Paziente("Francesca","Costa", "VRDFRC89A19A340Y", 18, 65.6  ,["glicemia", "colesterolo", "Ferro"], [ 100 , 180, 30],m3)


    pazienti = [p1,p2,p3,p4,p5]


    print ("\n------Scheda Pazient e Medici")
    for p in pazienti :

        print("\n------------")
        print(p.scheda_personale())
        print( f" Medico curante : {p.medico.scheda_medico()}")

        print("\nStatistiche analisi :")
        stat = p.statistiche_analisi()

        for k,v in stat.items():
            print(f"{k} : {v:2f}")


if __name__=="__main__":

    main()


