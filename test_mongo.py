import pandas as pd
from pymongo import MongoClient

# koneksi ke MongoDB
client = MongoClient("mongodb://localhost:27017/")

# membuat database
db = client["kampus"]

# membuat collection
collection = db["mahasiswa"]

# membaca dataset
df = pd.read_csv("data/serving/dataset.csv")

# mengubah dataframe ke dictionary
data = df.to_dict(orient="records")

# memasukkan data ke MongoDB
collection.insert_many(data)

print("Data berhasil dimasukkan ke MongoDB!")