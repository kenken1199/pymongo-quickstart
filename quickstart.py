from pymongo import MongoClient

uri = "mongodb+srv://kenta1199:Kenta2428@cluster0.wvemgbx.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"

client = MongoClient(uri)

db = client["testDB"]
collection = db["testCol"]
doc_count = collection.count_documents({})
print(doc_count)
