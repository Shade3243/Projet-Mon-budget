from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.card import MDCard
from kivy.clock import Clock
from kivy.properties import StringProperty, NumericProperty, OptionProperty, DictProperty, ListProperty,ColorProperty
from kivymd.uix.menu import MDDropdownMenu


from kivymd.uix.screenmanager import MDScreenManager
from kivymd.uix.screen import MDScreen


#from kivymd.uix.picker import MDDatePicker
from kivymd.uix.pickers import MDDatePicker
from datetime import datetime
from kivy.core.window import Window
from kivy.metrics import dp
from kivymd.uix.button import MDFlatButton
from kivymd.uix.dialog import MDDialog
from kivymd.uix.textfield import MDTextField
from kivymd.uix.button import MDRaisedButton



#importation des données
from Controllers.Categorie import Categorie_Card

# LE SCREEN MANAGER POUR NAVIGUER ENTRE LES DEUX PAGES (TRANSACTION ET AJOUTER TRANSACTION)
class TransacScreen_Manager(MDScreenManager):
    pass


# LA PAGE POUR AJOUTER UNE NOUVELLE TRANSACTION
class TransacAddScreen(MDScreen):

    # CHOISIR LE TYPE DE LA TRANSACTION
    def choisir_type(self, type):
        type_transac= type
        if type_transac =="Revenu":
            btn_revenu=self.ids.btn_revenu
            btn_revenu.md_bg_color= 0.45, 1, 0.35, 1
            btn_revenu.theme_text_color= "Custom"
            btn_revenu.text_color= 1,1,1,1
            btn_revenu.elevation=2

            btn_depense= self.ids.btn_depense
            btn_depense.md_bg_color= 0.95, 0.95, 0.95, 1
            btn_depense.theme_text_color= "Custom"
            btn_depense.text_color= 0.4, 0.4, 0.5, 1
            btn_depense.elevation=0

        else:
            btn_depense = self.ids.btn_depense
            btn_depense.md_bg_color = 1, 0.35, 0.45, 1
            btn_depense.theme_text_color = "Custom"
            btn_depense.text_color = 1, 1, 1, 1
            btn_depense.elevation = 2

            btn_revenu = self.ids.btn_revenu
            btn_revenu.md_bg_color = 0.95, 0.95, 0.95, 1
            btn_revenu.theme_text_color = "Custom"
            btn_revenu.text_color = 0.4, 0.4, 0.5, 1
            btn_revenu.elevation = 0

        return type_transac


    # OUVRIR LE MENU DES CATEGORIE
    def ouvrir_menu_cat(self):
        liste = list(Categorie_Card.dictionnaire_cat.keys())
        declencheur= self.ids.menu_categories2
        Items = []
        for i in liste:
            Items.append({
                'viewclass': 'OneLineListItem',
                'text': i,
                'on_release': lambda x=i: self.select_cat(x, declencheur)
            })
        self.menu = MDDropdownMenu(
            items=Items,
            caller=declencheur,
            # width_mult=2,
        )
        self.menu.open()

    # SÉLÉCTIONNER UNE CATÉGORIE
    def select_cat(self, cat, declencheur):
        declencheur.text = cat
        self.menu.dismiss()


    # MISE EN PLACE DE LA BOITE DE DIALOGUE POUR SAISIR LA DATE DE LA TRANSACTION
    dialog=None
    input_date=None

    def saisir_date(self):
        if not self.dialog:
            self.input_date=MDTextField(
            hint_text= "Date de la transaction",
            helper_text= "Enter une date valide (dd/mm/yyyy)",
            validator= "date",
            date_format= "dd/mm/yyyy",
            #max_text_length= 10,
            date_interval= ('01/01/1900', '01/01/2100')
            )

            self.dialog = MDDialog(
                title='Ajouter une Catégorie',
                type='custom',
                content_cls=self.input_date,
                buttons=[
                    MDRaisedButton(
                        text='Annuler',
                        on_release=self.fermer_dialogue,
                    ),
                    MDRaisedButton(
                        text='Confirmer',
                        on_release=self.confirmer_date,
                    )
                ],

            )
            self.dialog.open()

    # CONFIRMER LA DATE DE LA TRANSACTION
    def confirmer_date(self, *args):
        input_date_text=self.input_date.text
        date_transac= self.ids.date_transac
        date_transac.text= input_date_text
        self.dialog.dismiss()
        self.dialog = None
    # FERMER LA BOITE DE DIALOGUE
    def fermer_dialogue(self, *args):
        self.dialog.dismiss()
        self.dialog=None

    def ajouter_transaction(self):
        pass

# LA CLASSE QUI VA SERVIR DE MODEL POUR CHAQUE TRANSACTION
class Transaction_card(MDCard):
    #self.id=NumericProperty(0)
    nom_=StringProperty('')
    type_= OptionProperty("Dépenses",options=["Dépenses", "Revenu"])       # Il peut être 'Dépense' ou 'Revenu' (debit/crédit)
    montant_= NumericProperty(0)
    devise=StringProperty('FC')
    date_= StringProperty('')
    mois_=StringProperty('')
    note_= StringProperty('')
    categorie_=StringProperty('')
    icon_=StringProperty('')
    couleur_=ColorProperty([0, 0, 0, 1])


# LA PAGE TRANSACATION
class TransacScreen(MDScreen):
    # On définit nos propriétés
    repertoire_transactions=DictProperty()
    dictionnaire_categories= DictProperty()
    list_categories= ListProperty()
    list_mois= ListProperty()

    # On initialise nos propriétés
    def __init__(self,**kwargs):
        super().__init__(**kwargs)
        # On initialise nos propriétése
        self.repertoire_transactions={
            1: {"nom": "Salaire Novembre", "categorie": "Salaire", "montant": 450000, "type": "Revenu", "date": "25 novembre 2025", "mois": "Novembre"},
            2: {"nom": "Courses Carrefour", "categorie": "Alimentation", "montant": 55000, "type": "Dépense", "date": "24 novembre 2025", "mois": "Novembre"},
            3: {"nom": "Loyer Décembre", "categorie": "Logement", "montant": 120000, "type": "Dépense", "date": "01 décembre 2025", "mois": "Décembre"},
            4: {"nom": "Abonnement Netflix", "categorie": "Loisirs", "montant": 12500, "type": "Dépense", "date": "05 décembre 2025", "mois": "Décembre"},
            5: {"nom": "Vente Ordinateur", "categorie": "Business", "montant": 300000, "type": "Revenu", "date": "10 décembre 2025", "mois": "Décembre"},
            6: {"nom": "Facture SNEL", "categorie": "Énergie", "montant": 25000, "type": "Dépense", "date": "12 décembre 2025", "mois": "Décembre"},
            7: {"nom": "Taxi Travail", "categorie": "Transport", "montant": 2500, "type": "Dépense", "date": "14 décembre 2025", "mois": "Décembre"},
            8: {"nom": "Restaurant Midi", "categorie": "Alimentation", "montant": 15000, "type": "Dépense", "date": "15 décembre 2025", "mois": "Décembre"},
            9: {"nom": "Prime de fin d'année", "categorie": "Salaire", "montant": 100000, "type": "Revenu", "date": "20 décembre 2025", "mois": "Décembre"},
            10: {"nom": "Achat Pharmacie", "categorie": "Santé", "montant": 8500, "type": "Dépense", "date": "21 décembre 2025", "mois": "Décembre"},
            11: {"nom": "Frais Scolaires", "categorie": "Éducation", "montant": 50000, "type": "Dépense", "date": "02 janvier 2026", "mois": "Janvier"},
            12: {"nom": "Réparation Voiture", "categorie": "Transport", "montant": 85000, "type": "Dépense", "date": "05 janvier 2026", "mois": "Janvier"},
            13: {"nom": "Cadeau Anniversaire", "categorie": "Loisirs", "montant": 20000, "type": "Dépense", "date": "07 janvier 2026", "mois": "Janvier"},
            14: {"nom": "Dividendes Actions", "categorie": "Business", "montant": 15000, "type": "Revenu", "date": "10 janvier 2026", "mois": "Janvier"},
            15: {"nom": "Abonnement Internet", "categorie": "Énergie", "montant": 30000, "type": "Dépense", "date": "12 janvier 2026", "mois": "Janvier"}
        }

        self.dictionnaire_categories=dict(Categorie_Card.dictionnaire_cat)
        self.list_categories=['Toutes'] + list(Categorie_Card.dictionnaire_cat.keys())
        self.list_mois=['Tous','Janvier','Février','Mars','Avril','Mai','Juin','Juillet','Aout','Septembre','OCtobre','Novembre','Décembre']

        self.menu=None

        Clock.schedule_once(lambda dt: self.afficher_transactions(self.repertoire_transactions))

    # AFFICHAGE DES TRANSACTION (CARD)
    def afficher_transactions(self, repertoire):

        nbr_transaction=len(repertoire)
        if nbr_transaction <=1:
            self.ids.nb_transaction.text=f'Nous avons trouvé {nbr_transaction} transaction '
        else:
            self.ids.nb_transaction.text=f'Nous avons trouvé {nbr_transaction} transactions '

        conteneur_transaction= self.ids.conteneur_transaction
        conteneur_transaction.clear_widgets()


        for id_transac, info_transac in repertoire.items():
            nom= info_transac["nom"]
            montant= info_transac["montant"]
            date= info_transac["date"]
            mois= info_transac["mois"]

            categorie= info_transac["categorie"]
            icon= self.dictionnaire_categories[categorie][0]

            type= info_transac["type"]
            if type=='Revenu':
                couleur=(0.1, 0.9, 0.3, 1)
            else:
                couleur=(0.9, 0.1, 0.1, 1)

            transaction=Transaction_card(
                icon_=icon,
                couleur_= couleur,
                nom_= nom,
                categorie_= categorie,
                montant_= montant,
                date_= date,
                mois_= mois
            )

            conteneur_transaction.add_widget(transaction)

    # FILTRER LES TRANSACTION (barre de recherche, catégorie, mois)
    def  filtrer_transaction(self):
        # 1. Récupérer le contenu de la barre de recherche et des différents filtres
        lettre_saisie= self.ids.barre_recherche.text.lower()
        categorie_filtre= self.ids.menu_categories.text
        mois_filtre= self.ids.menu_mois.text


        # 2. Comparer les éléments avec aux filtres

        resultat_filtre={}
        for id_transac, info_transac in self.repertoire_transactions.items():
            lettre_trouvee=False
            categorie_trouvee=False
            mois_trouvee=False
            if lettre_saisie in info_transac["nom"].lower():
                lettre_trouvee= True

            if categorie_filtre == "Toutes" or info_transac["categorie"] == categorie_filtre:
                categorie_trouvee=True

            if mois_filtre == "Tous" or info_transac["mois"] == mois_filtre:
                mois_trouvee=True


            # 3. Récupérer les éléments qui respectent au filtre
            if lettre_trouvee and categorie_trouvee and mois_trouvee:
                resultat_filtre[id_transac]= info_transac

        self.afficher_transactions(resultat_filtre)

    # OUVIR LES MENUS (catégories ou mois)
    def ouvrir_menu(self,liste, widget_declencheur):
        Items=[]
        for i in liste:
            Items.append({
                'viewclass':'OneLineListItem',
                'text': i,
                'on_release': lambda x=i:self.selectionner_item(x,widget_declencheur)
            })
        self.menu=MDDropdownMenu(
            items=Items,
            caller=widget_declencheur,
            #width_mult=2,
        )
        self.menu.open()

    # SELECTIONNER UN ÉLÉMENTS DANS LE MENU (catégorie ou mois)
    def selectionner_item(self,x,widget_declencheur):
        widget_declencheur.text=x
        self.filtrer_transaction()
        self.menu.dismiss()

    # RÉINITIALISER LES FILTRES ( barre de recherche, categories, mois)
    def reinitialiser_filtres(self):
        self.ids.barre_recherche.text=''
        self.ids.menu_categories.text='Toutes'
        self.ids.menu_mois.text='Tous'
        self.afficher_transactions(self.repertoire_transactions)


