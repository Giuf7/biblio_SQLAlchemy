from datetime import date
from decimal import Decimal

from dal.database import get_session, init_db, test_connexion
from dal.models import Auteur, Livre, DetailLivre, Genre
from sqlalchemy import column, Integer, String, Date, DECIMAL, ForeignKey
from sqlalchemy.orm import joinedload

def seed(session):
	
    """Ajouter des données de test à la base de données."""
	
    # Création d'un auteur
    auteur = Auteur(
		nom="J.K. Rowling",
		pays="Royaume-Uni"
	)
	
    session.add(auteur)
    session.flush()
	
    # Création d'un livre
    livre = Livre(
		titre="Harry Potter à l'école des sorciers",
		date_sortie=date(1997, 6, 26),
		prix=19.99,
		auteur_id=auteur.auteur_id
	)
	
    # Création des détails du livre
    livre.detail = DetailLivre(
		resume="Un jeune garçon découvre qu'il est un sorcier et fréquente une école de magie.",
		nb_page=309,
		note=19
	)
	
    session.add(livre.detail)
    session.commit()

	# Création genres
    genre = Genre(
		nom="Fantastique"
	)

    livre.genres.append(genre)
	
    session.add(livre)
    session.commit()
    print("Données initiales crées avec succès 😊💦🍆")
	
def lister_livres(session):
    livres = session.query(Livre).options(
		joinedload(Livre.auteur),
		joinedload(Livre.detail),
		joinedload(Livre.genres)
	).all()

    for livre in livres:
        print(f"\n {livre.titre} (ID:{livre.livre_id})")
        print(f"   => Auteur		: {livre.auteur.nom if livre.auteur else 'N/A'}")
        print(f"   => Prix				: {livre.prix} €")
        print(f"   => Note          	: {livre.detail.note}/20")
        print(f"   => Genre(s)		    : {[p.nom for p in livre.genres]}")

def creer_livre(session):
    """
    Fonction pour créer un nouveau livre de manière interactive.
    On demande à l'utilisateur toutes les infos nécessaires (titre, date, prix, auteur, détails, genres).
    On crée les objets et on les lie entre eux grâce aux relations SQLAlchemy.
    """
    print("\n" + "=" * 50)
    print("CRÉATION D'UN NOUVEAU LIVRE")
    print("=" * 50)

    # === 1. Récupération des infos de base du livre ===
    titre = input("Titre du livre : ").strip()
    date_str = input("Date de sortie (format AAAA-MM-JJ) : ").strip()
    date_sortie = date.fromisoformat(date_str)          # Conversion string → objet date
    prix = Decimal(input("Prix du livre (ex: 19.99) : ").strip())

    # === 2. Choix ou création de l'auteur ===
    print("\n--- Auteurs existants ---")
    auteurs = session.query(Auteur).all()
    for auteur in auteurs:
        print(f"  {auteur.auteur_id} - {auteur.nom} ({auteur.pays})")

    choix_auteur = input("\nID de l'auteur existant ou tape 'n' pour en créer un nouveau : ").strip().lower()

    if choix_auteur == "n":
        # Création d'un nouveau auteur
        nom_auteur = input("Nom de l'auteur : ").strip()
        pays_auteur = input("Pays de l'auteur : ").strip()
        auteur = Auteur(nom=nom_auteur, pays=pays_auteur)
        session.add(auteur)
        session.flush()   # On flush pour avoir l'ID tout de suite
        print(f"Nouvel auteur créé avec l'ID {auteur.auteur_id}")
    else:
        # Récupération de l'auteur existant
        auteur = session.query(Auteur).get(int(choix_auteur))

    # === 3. Création de l'objet Livre ===
    nouveau_livre = Livre(
        titre=titre,
        date_sortie=date_sortie,
        prix=prix,
        auteur=auteur   # On lie directement l'auteur grâce à la relation
    )

    # === 4. Ajout des détails du livre (relation One-to-One) ===
    print("\n--- Détails du livre ---")
    resume = input("Résumé du livre : ").strip()
    nb_page = int(input("Nombre de pages : ").strip())
    note = int(input("Note (0-20) : ").strip())

    nouveau_livre.detail = DetailLivre(
        resume=resume,
        nb_page=nb_page,
        note=note
    )

    # === 5. Ajout des genres (relation Many-to-Many) ===
    print("\n--- Genres existants ---")
    genres = session.query(Genre).all()
    for genre in genres:
        print(f"  {genre.genre_id} - {genre.nom}")

    ids_genres = input("\nIDs des genres à ajouter (séparés par des virgules, ex: 1,3) : ").strip()

    if ids_genres:
        for pid in ids_genres.split(","):
            pid = pid.strip()
            if pid:
                genre = session.query(Genre).get(int(pid))
                if genre:
                    nouveau_livre.genres.append(genre)   # On ajoute via la relation Many-to-Many

    # === 6. Sauvegarde en base ===
    session.add(nouveau_livre)
    session.commit()
    print(f"\n✅ Livre '{titre}' créé avec succès ! (ID: {nouveau_livre.livre_id})")

def modifier_livre(session):
    """
    Fonction pour modifier un livre existant.
    On affiche d'abord la liste, on demande l'ID, puis on propose de modifier les champs un par un.
    On met à jour directement les attributs de l'objet.
    """
    print("\n" + "=" * 50)
    print("MODIFICATION D'UN LIVRE")
    print("=" * 50)

    # On réutilise la fonction lister_livres pour afficher la liste
    lister_livres(session)

    livre_id = int(input("\nID du livre à modifier : ").strip())
    livre = session.query(Livre).get(livre_id)

    if not livre:
        print("❌ Livre non trouvé !")
        return

    print(f"\nModification du livre : {livre.titre} (ID: {livre.livre_id})")
    print("(Appuie sur Entrée pour garder la valeur actuelle)")

    # === Modification des champs de base ===
    nouveau_titre = input(f"Nouveau titre [{livre.titre}] : ").strip()
    if nouveau_titre:
        livre.titre = nouveau_titre

    nouvelle_date = input(f"Nouvelle date de sortie [{livre.date_sortie}] (AAAA-MM-JJ) : ").strip()
    if nouvelle_date:
        livre.date_sortie = date.fromisoformat(nouvelle_date)

    nouveau_prix = input(f"Nouveau prix [{livre.prix}] : ").strip()
    if nouveau_prix:
        livre.prix = Decimal(nouveau_prix)

    # === Modification des détails (si le livre en a) ===
    if livre.detail:
        print("\n--- Détails actuels ---")
        nouvelle_desc = input(f"Nouvelle description [{livre.detail.resume}] : ").strip()
        if nouvelle_desc:
            livre.detail.resume = nouvelle_desc

        nouvelle_note = input(f"Nouvelle note Metacritic [{livre.detail.note}] : ").strip()
        if nouvelle_note:
            livre.detail.note = int(nouvelle_note)

    # === Sauvegarde des modifications ===
    session.commit()
    print(f"\n✅ Livre ID {livre.livre_id} mis à jour avec succès !")



def supprimer_livre(session):
    """
    Fonction pour supprimer un livre.
    On affiche la liste, on demande l'ID, on demande confirmation,
    puis on utilise session.delete() qui supprime aussi les détails et les liaisons
    grâce aux cascades qu'on a configurées dans les modèles.
    """
    print("\n" + "=" * 50)
    print("SUPPRESSION D'UN LIVRE")
    print("=" * 50)

    # On affiche la liste des livres
    lister_livres(session)

    livre_id = int(input("\nID du livre à supprimer : ").strip())
    livre = session.query(Livre).get(livre_id)

    if not livre:
        print("❌ Livre non trouvé !")
        return

    # Demande de confirmation
    confirmation = input(f"\n⚠️  Tu es sûr de vouloir supprimer '{livre.titre}' ? (o/n) : ").strip().lower()

    if confirmation == "o":
        # Suppression de l'objet (les détails et les liaisons Many-to-Many sont supprimés automatiquement grâce aux cascades)
        session.delete(livre)
        session.commit()
        print(f"✅ Livre '{livre.titre}' (ID: {livre.livre_id}) supprimé avec succès !")
    else:
        print("Suppression annulée.")

def main():
	if not test_connexion():
		return

	session = get_session()

	init_db(delete=True)
	seed(session)
	retry = True
	while retry:
		print("\n" + "*" * 50)

		print("MENU BIBLIOTHEQUE")
		print( "*" * 30)
		print("[1] Lister tout les livres")
		print("[2] Créer un nouveau livre")
		print("[3] Modifier un livre")
		print("[4] Supprimer un livre")
		print("[5] Reset (drop + create)")
		print("[0] Quitter")
		print( "*" * 30)

		choix = int(input("\nVotre choix :"))

		if choix == 1:
			lister_livres(session)
		elif choix == 2 :
			creer_livre(session)
		elif choix == 3 :
			modifier_livre(session)
		elif choix == 4:
			supprimer_livre(session)
		elif choix == 5:
			validation = input("Reinitilialiser toutes les tables ? (o/n) : ").lower()
			if validation == 'o':
				init_db(delete=True)
				seed(session)
		elif choix == 0:
			print("Bye bye !!!")
			retry = False
		else:
			print("Choix invalide")


if __name__ == "__main__":
	main()