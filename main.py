# Import des classes
from kivymd.app import MDApp
from kivy.lang import Builder
from kivy.core.window import Window

# import la la logique python (pour chaque page de l'app)

from controllers.Template import AppScreen
from controllers.Budget import BudgetScreen
from controllers.Categorie import CategorieScreen
from controllers.Transaction import TransacScreen

# Import de la base de donnees

from data.initialiser_bdd import init_database


#--- CONFIGUER LA TAILLE DE L'ÉCRAN (MOBILE)---
#Window.size = (360, 640)
Window.size = (288, 640)



class MainApp(MDApp):
    def build(self):
        #--- CHARGER LES FICHIER .KV---
        #a. Charger le parrent d'abord !!

        Builder.load_file("Views/Template.kv")
        # 2. Charger les enfants
        Builder.load_file("Views/Budget_Screen.kv")
        Builder.load_file("Views/Categorie_Screen.kv")
        Builder.load_file("Views/Transac_Screen.kv")


        return AppScreen()


if __name__ == "__main__":

    # 1. Creation de la base donnees si elle n'existe pas
    init_database()

    print("🧘 Base de donnees initialisee avec succes.")

    # 2. lancement de l'application 
    MainApp().run()