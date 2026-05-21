# ----PARTE 1-----
titolo_libro = "Addio alle armi"
numero_copie = 20
prezzo_medio = 15.5
stato = numero_copie > 0
print (f"TITOLO: {titolo_libro}\nCOPIE: {numero_copie}\nPREZZO: {prezzo_medio}\nDISPONIBILITA: {stato}")

#-----PARTE 2----

lista_libri =["Addio alle armi", "L'idiota","Anna Karenina", "I ragazzi della via Pal","Etica Nicomachea"]
copie = {"Addio alle armi":10,"L'idiota":4,"Anna Karenina":12, "I ragazzi della via Pal":29, "Etica Nicomachea": 4}
set_utenti_biblioteca = {"Giovanni Giorgio","Maria Marie","Paolo Paoli","Fabio Buono", "Aristide Polibi"}

#-----PARTE 3----

class Libro:
    def __init__(self,titolo,autore,anno,copie_disponibili):
        self.titolo = titolo
        self.autore = autore
        self.anno = anno
        self.copie_disponibili = copie_disponibili
    
    def info(self):
        return (f" TITOLO: {self.titolo}\nAUTORE: {self.autore}\nANNO: {self.anno}\n COPIE DISPONIBILI: {self.copie_disponibili}")
    

class Utente:
    def __init__(self,nome,eta,id_utente):
        self.nome = nome
        self.eta = eta
        self.id_utente =id_utente
        

    def scheda(self):
        print(f"{self.nome},{self.eta},{self.id_utente}")
        
class Prestito:
    def __init__(self, utente, libro, giorni):
        self.utente = utente
        self.libro = libro
        self.giorni = giorni

    def dettagli(self):
       
        print(f"IL PRESTITO DI: {self.utente.nome} (ID: {self.utente.id_utente})\n"
            f"LIBRO: '{self.libro.titolo}'\n"
            f"DURATA: {self.giorni} giorni")

#-----PARTE 4-----

def presta_libro(utente,libro,giorni):
    if libro.copie_disponibili > 0:
        libro.copie_disponibili -= 1
        prestito = Prestito(utente, libro, giorni)
        return prestito
    else:
        print (f"Il libro: {libro.titolo} non è disponibile!")

l1 = Libro("Addio alle Armi","Ernest Hemingway", 1929, 10)
l2 = Libro("L'idiota", "Fedor DOstoevskij", 1869, 4)
l3 = Libro("Anna Karenina", "Lev Tolstoj", 1877, 5)

u1 = Utente("Giovanni Giorgio", 20, 1)
u2 = Utente("Maria Marie", 28, 2)
u3 = Utente("Paolo Paoli", 35, 3)

prestito1 = presta_libro(u1,l1,30)
prestito2 = presta_libro(u2,l2,15)
prestito3= presta_libro(u3,l3,10)

print(f"{l1.titolo} : {l1.copie_disponibili} copie rimaste")
print(f"{l2.titolo} : {l2.copie_disponibili} copie rimaste")
print(f"{l3.titolo} : {l3.copie_disponibili} copie rimaste")

prestito1.dettagli()
prestito2.dettagli()
prestito3.dettagli()

        