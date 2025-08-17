from pymongo import MongoClient

# Configuración de MongoDB
uri = "mongodb+srv://Max:1234@cluster0.fo4lgsw.mongodb.net/"
db_name = "restaurante"

# Crear cliente y base de datos
client = MongoClient(uri)
db = client[db_name]

# Función para obtener la base de datos
def get_db():
    return db
