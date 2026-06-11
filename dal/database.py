from sqlalchemy import create_engine, text
from sqlalchemy.orm import Session


from dal.models.base import Base

db_path = "sqlite:///bibliotheque.db"

engine = create_engine(db_path, echo=True)

def get_session():
	return Session(engine)

def init_db(delete=False):
	if delete:
		Base.metadata.drop_all(bind=engine)
		print("❌ - Toutes les tables on été supprimées.")
	Base.metadata.create_all(bind=engine)
	print("✅ - Tables créées / mise à jour.")

def test_connexion():
	try:
		with engine.connect() as conn:
			conn.execute(text("SELECT 1"))
			print("✅ Connexion établie à SQL Server 😊")
			return True
	except Exception as e:
		print(f"❌ Erreur de connexion : {e}")
		return False