# Importazione delle librerie
from tkinter import *                                                                               #Tkinter
import matplotlib.pyplot as plot                                                                    #MatPlotLib
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg                                     #Canvas per l'inserimento dei grafici matplotlib nell'app Tkinter
import numpy as np                                                                                  #Numpy
import random as rd
                                                                                                    #Generatore numeri casuali

class App(Tk):

    def __init__(self):                                                                             #Costruttore della classe 
   
        super().__init__()                                                                          #Iniziallizzazione dell superclasse Tkinter

        #======================= Text ===========================#

        def testo_insert(text):                                                                     #Inserisce il testo
            self.testo.config(state="normal")
            self.testo.insert(END,text)
            self.testo.config(state="disabled")
        
        def testo_update(riga,text,update = False):
            
            self.testo.config(state="normal")
            if not update:
                self.testo.delete(f"{riga}.0", f"{riga}.end")
                self.testo.insert(f"{riga}.", text)
            else:
                self.testo.insert(f"{riga}.end", text)
            self.testo.config(state="disabled")

            

        def avvio_report():                                                                         #Funzione per l'avvio del report

            # Widget Testo
            
            Catena = catena_di_montaggio()
            Quantita_casuali = quantita_casuali()               
            Ore_produzione = ore_produzione()
            Capacita_max = capacita_max()
            Calc_prod_tot = calc_prod_tot(Quantita_casuali.values(),Ore_produzione.values(),Catena)
            
            cancella_prec()
            text_catena_di_montaggio(Catena)
            text_quantita_casuali(Quantita_casuali)
            text_ore_produzione(Ore_produzione.items())

            ore = text_calc_prod_tot(Calc_prod_tot.items())
            text_capacita_max(Capacita_max)
           
            

            # Matplotlib

            MatPlot_numeri = Finale(Capacita_max,Quantita_casuali.items(),ore,Capacita_max)             #Numeri ottenuti dalle precedenti funzioni per la creazione dei grafici
            
            
            for widget in self.grafico.winfo_children():                                            #Distrugge i grafici precedenti per il nuovo report                           
                widget.destroy()

            self.image1 = FigureCanvasTkAgg(istogramma(MatPlot_numeri), master=self.grafico)        #Inserimento del primo grafico (istogramma)       
            self.image1.get_tk_widget().config(bd=1,relief="solid")
            self.image1.get_tk_widget().pack(side="top",pady=5)
            self.image1.draw()

            self.image2 = FigureCanvasTkAgg(torta(MatPlot_numeri), master=self.grafico)             #Inserimento del secondro grafico (grafico a torta)
            self.image2.get_tk_widget().config(bd=1,relief="solid") 
            self.image2.get_tk_widget().pack(side="bottom",pady=5)
            self.image2.draw()


        def cancella_prec():                                                                        #Cancella il contenuto del widget Text del report precedente

            self.testo.config(state="normal")
            self.testo.delete("1.0",END)
            self.testo.config(state="disabled")


        def catena_di_montaggio():                                                                  #Creazione di un numero casuale per il numero di catene di montaggio

            catena = rd.randint(1,5)
            return catena
        
        def quantita_casuali():                                                                     #Creazione dei numeri casuali per ogni tipo di veicolo

            selezionati = {veicolo:var.get() for veicolo,var in self.vars.items()}
            
            report_veicoli = {}

            for x,y in selezionati.items():
                if y:
                    report_veicoli[x] = rd.randint(10,100)
                else:
                    report_veicoli[x] = 0

            return report_veicoli
        
        def ore_produzione():                                                                       #Creazione dei numeri casuali per le ore necessarie per la creazione delle quantita' dei veicoli

            class Veicolo():                                                                        #Classe Veicolo con parametri che indicano le varie fasi di creazione del tipo di veicolo
                def __init__(self,corpo,saldatura,verniciatura,assemblaggio,test):
                
                   self.ore_totali = corpo+saldatura+verniciatura+assemblaggio+test                      #Calcolo ore totali per la produzione
    
            city_car= Veicolo(
                rd.randint(2,3),
                rd.randint(2,3),
                rd.randint(1,2),
                rd.randint(10,12),
                rd.randint(1,2)
            )  
            suv = Veicolo(
                rd.randint(1,3),
                rd.randint(1,3),
                rd.randint(4,8),
                rd.randint(8,12),
                rd.randint(1,2)
            )
            cabriolet = Veicolo(
                rd.randint(2,4),
                rd.randint(1,3),
                rd.randint(5,9),
                rd.randint(9,13),
                rd.randint(1,3)
            )
            berlina = Veicolo(
                rd.randint(2,4),
                rd.randint(1,2),
                rd.randint(4,8),
                rd.randint(6,10),
                rd.randint(2,4)
            )
            furgone = Veicolo(
                rd.randint(3,4),
                rd.randint(1,3),
                rd.randint(5,9),
                rd.randint(8,14),
                rd.randint(2,4)
            )

            ore_veicoli = {"City car":city_car.ore_totali,"Suv":suv.ore_totali,"Cabriolet":cabriolet.ore_totali,"Berlina":berlina.ore_totali,"Furgone":furgone.ore_totali}
            
            return ore_veicoli
        
        def calc_prod_tot(quantita,tempo,catena):                                                         #Prodotto delle quantita' per le ore totali di ogni singolo veicolo

            nomi = [v for v in self.vars.keys()]
            lista_quantita = list(quantita)
            lista_tempo = list(tempo)

            lista_totale=[0]*len(lista_quantita)

            lista_totale = [round(x*(y/catena)) for x,y in zip(lista_quantita,lista_tempo)]
            complessivo = dict(zip(nomi,lista_totale))

            return complessivo
        
        def capacita_max():                                                                        #Capacita' massima di produzione giornaliera

            if self.ordered_var.get():
                capacita = rd.randint(50,400)
            else:
                veicoli = [x for x in self.vars.keys()]
                capacita = {v:rd.randint(20,100) for v in veicoli}

            return capacita

        def text_catena_di_montaggio(catena):                                                     #Inserimento del testo della catena di montaggio nel Widget Text

            
            testo_insert(f"1. Numero di catene di montaggio attive oggi: {catena}")
            

        def text_quantita_casuali(report):                                                        #Inserimento del testo della quantita' casuale per ogni tipologia di veicolo nel Widget Text

            status = [var.get() for var in self.vars.values()]
            if not any(status):
                self.errore.config(text="Nessun veicolo selezionato",bg="red",fg="white")            
            else:
                self.errore.config(bg= color,text="")
                
            
            testo_insert(f"\n\n2. Numero di veicoli da produrre per categoria:\n")
            for veicolo,quantita in report.items():
                testo_insert(f"\t\u2022Numero di {veicolo} da produrre: {quantita}\n")

        def text_ore_produzione(ore_veicoli):                                                               #Inserimento del testo delle ore necessarie per ogni tipologia di veicolo nel Widget Text

            selezionati = {veicolo:var.get() for veicolo,var in self.vars.items()}

            
            testo_insert("\n\n3. Calcolo delle ore necessarie per la produzione di una singola unita': ")
            for veicolo,ore in ore_veicoli:
                if selezionati.get(veicolo):
                    testo_insert(f"\n\t\u2022{veicolo}: {ore} ore")
                else:
                    testo_insert(f"\n\t\u2022{veicolo}: Non selezionato")                                   #In caso il veicolo non sia stato selezionato il programma mostra "Non selezionato" anziche' '0'
                    
            
            
            
            return ore_veicoli

        def text_calc_prod_tot(prod):                                                                       #Inserimento del testo del prodotto delle quantita' casuali per numero di ore per ogni tipologia di veicolo nel Widget Text

            selezionati = {veicolo:var.get() for veicolo,var in self.vars.items()}

               
            testo_insert("\n\n4. Numero di ore complessive per la produzione delle seguenti unita': ")
            for x,y in prod:
                testo_insert(f"\n\t\u2022{x}: {y} ore")

            lista = list(sorted(prod,key=lambda x: x[1]))

            return lista
        
        
        def text_capacita_max(capacita):                                                                    #Inserimento del testo della capacita' massima di produzione giornaliera nel Widget Text

            
            if self.ordered_var.get():
                
                testo_insert(f"\n\n5. Capacita' massima di produzione giornaliera: {capacita} ")
            else:

                complessivo = 0
                
                testo_insert("\n\n5. Capacita' massima di produzione giornaliera per catena di montaggio: ")                          
                for x,y in capacita.items():                                                                    #Capacita' massima di produzione giornaliera per tipologia
                    testo_insert(f"\n\t\u2022{x}: {y} unita'")
                    complessivo+=y 

                testo_insert(f"\n\n6. Capacita' massima di produzione giornaliera totale: {complessivo}")
            

        def Finale(max,veicoli,lista_ore,cap):                                                        #Assemblaggio dei veicoli fino alla capacita' massima giornaliera
            
            complessivo = 0
            limite = 0
            non_prod = 0
            quantita = list()
            indice = 0

            selezionati = {veicolo:var.get() for veicolo,var in self.vars.items()}

            if not self.ordered_var.get():
                indice = 7
                testo_insert(f"\n\n7. Numero totale per tipologia prodotte oggi: ")
                for x,y in veicoli:
                    z = max[x]

                    complessivo+= y
                    if y <= z:
                        testo_insert(f"\n\t\u2022{x}: {y} veicoli")
                    else:
                        y = z
                        testo_insert(f"\n\t\u2022{x}: {y} veicoli (Capacita' massima di produzione giornaliera raggiunta)")

                    limite+=y
                    quantita.append(y)
                    
                non_prod = complessivo - limite
                quantita.append(non_prod)    
            else:
                indice = 6
                x = 1
                riga = 4
                temp = list()
                
                testo_insert(f"\n\n6. Numero di veicoli prodotti in ordine: ")

                ordine = {k: v for k, v in lista_ore}
                lista = sorted(veicoli, key=lambda x: ordine[x[0]])
                if any(selezionati.values()):
                    resto = cap   
                    
                    for veicolo, z in lista:
                        if selezionati.get(veicolo):
                            complessivo += z

                            if resto >= z:
                                testo_insert(f"\n\n\t{x}. {veicolo}: {z}")
                                temp.append((veicolo, z))
                                resto -= z
                                limite += z

                            elif resto > 0:
                                testo_insert(f"\n\n\t{x}. {veicolo}: {resto}")
                                temp.append((veicolo, resto))
                                limite += resto
                                resto = 0  

                            else:
                                temp.append((veicolo, 0))
                            x += 1     
                            
                        else:
                            temp.append((veicolo,0))
                              

                    for i in range(5):
                        if len(temp)<5:
                            c = 5-len(temp)
                            for x in range(c):
                                temp.append(0)
                                            
                            
                    non_prod = complessivo-limite
                    lista_def = [n for n in self.vars.keys()]
                    posizione = {x: i for i, x in enumerate(lista_def)}
                    ord_lista = sorted(temp, key=lambda x: posizione[x[0]])
                    
                    count = 0 
                    for x in ord_lista:
                        quantita.append(ord_lista[count][1])
                        count+=1
                    quantita.append(non_prod)
                else:
                    quantita = [0]*6
                    testo_insert("\tNessun veicolo selezionato")
                
            indice+=1    

            testo_insert(f"\n\n{indice}.1 Numero totale di veicoli da produrre: {complessivo} unita'")
            testo_insert(f"\n\n{indice}.2 Numero totale di veicoli prodotti in giornata: {limite} unita'")
            testo_insert(f"\n\n{indice}.3 Numero totale di veicoli rimanenti da produrre nei prossimi giorni: {non_prod} unita'")
            if non_prod > 0 and self.ordered_var:
                while 
                if giorni != 1:
                    testo_insert(f"\n\n{indice+1}. Giorni necessari per il compimento della attuale attivita': {giorni} giorni")
                else:
                    testo_insert(f"\n\n{indice+1}. Giorni necessari per il compimento della attuale attivita': {giorni} giorno")
            
            return quantita                                                        

        #======================= Matplotlib ===========================# 
        

        def istogramma(numeri):                                                                         #Creazione del grafico " Istogramma "

            nomi = [v for v in self.vars.keys()]
            nomi.append("Non Prodotte")
            fig , xy = plot.subplots(figsize=(8.5,4.2))
            xy.barh(nomi,numeri)
            xy.set_xlabel("Numero veicoli prodotti")
            xy.invert_yaxis()
            plot.close(fig)

            return fig                                                                                  #Ritorna la figura creata

        def torta(numeri):                                                                              #Creazione del grafico " Grafico a torta "
            nomi = list(self.vars.keys())
            nomi.append("Non Prodotte")

            filtrato = {x:y for x,y in dict(zip(nomi,numeri)).items() if y != 0}
            fil_veicoli = [x for x in filtrato.keys()]
            fil_numeri = [x for x in filtrato.values()]
            fig, pie = plot.subplots(figsize=(6,4))
            pie.pie(fil_numeri,labels=fil_veicoli,autopct="%.1f%%",shadow=True)
            pie.set_title("Percentuale per tipologia prodotta")
            plot.close(fig)

            return fig                                                                                  #Ritorna la figura creata
        
                                                                             

        #======================= Tkinter ===========================#  

        self.vars = {}
        self.ordered_var = BooleanVar()

        self.title("Simulazione processo produttivo, premere 'esc' per uscire")                         #Titolo del programma
        self.geometry(f"{self.winfo_screenwidth()}x{self.winfo_screenheight()}")                        #Modifica delle dimensioni della finestra
        Label(self,text="Simulazione processo produttivo",font=("Arial",20,"bold"),fg="darkblue").pack(anchor="n")      #Creazione del Paragrafo 

        self.frame_genera_report = Frame(self)                                                          #Creazione dello spazio per l'inserimento del tasto " Genera Report "
        self.frame_genera_report.pack(ipadx=500)    
        
        Label(self.frame_genera_report,text="Procedere con la selezione dei veicoli da simulare il processo:",font=10).pack(side="left",padx=20)
        self.pulsante_genera = Button(self.frame_genera_report,text="Genera nuovo report",command= avvio_report,font=("Arial",15,"italic"),bd=1,relief="solid")         #Pulsante per generare il report
        self.pulsante_genera.pack(side="right",ipadx=100)
        self.frame_ck = Frame(self)
        self.frame_ck.pack()
        
        for i in Veicoli.keys():                                                                        #Creazione delle CheckButton per ogni tipologia di veicolo
            var = BooleanVar()                                                                          #Variabile Booleana per verificare sel il checkbutton sia stato selezionato oppure no
            cb = Checkbutton(self.frame_ck, font=("Arial", 14), text=i, variable=var)
            cb.pack(side="left", padx=10)
            self.vars[i] = var
        self.frametop = Frame(self)
        self.frametop.pack(side="top",fill="x")
        self.ft_left = Frame(self.frametop)
        self.ft_left.pack(side="left",padx=100)
        self.text = Label(self.ft_left,text="Ordine di produzione: ",font=("Arial",12))
        self.text.pack(side="left")
        self.random = Checkbutton(self.ft_left,text="Casuale",font=("Arial",14),variable=self.ordered_var,onvalue=False,offvalue=True)       
        self.random.pack(side="left")
        self.ordered = Checkbutton(self.ft_left,text="Ordinato",font=("Arial",14),variable=self.ordered_var)
        self.ordered.pack(side="left")    
        self.errore = Label(self.frametop,text="",pady=5,font=("Arial",15,"bold"))                      #Inizializzazione del messaggio di errore in caso nessun veicolo sia stato selezionato
        self.errore.pack(side="left",padx=200,ipadx=100,pady=5)
        color = self.errore.cget("bg")
            
        self.frame_body = Frame(self)                                                                   #Creazione dello spazio per l'inserimento dei Widget Text e dei grafici Matplotlib
        self.frame_body.pack(fill="y")

        self.testo = Text(self.frame_body,state="disabled",width=80,height=46,font=("Arial",12),borderwidth=1,relief="solid")        #Widget Text
        self.testo.pack(side="left")
        self.grafico = Frame(self.frame_body,width=600,height=700)                                     #Creazione dello spazio per l'inserimento dei grafici Matplotlib
        self.grafico.pack(side="right",padx=20)
        

        self.bind('<Escape>',lambda close_app: self.destroy())                                         #Algoritmo per chiudere il programma in caso il tasto ' Escape ' sia stato premuto


Veicoli = {"City car":0,"Suv":0,"Cabriolet":0,"Berlina":0,"Furgone":0}                                 #Dizionario dei veicoli            

App().mainloop()                                                                                       #Avvio del programma e inizializzazione del ciclo   
