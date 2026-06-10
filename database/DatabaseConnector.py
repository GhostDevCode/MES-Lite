import pymongo
import json
from bson.decimal128 import Decimal128
from bson.objectid import ObjectId

database = None

def databaseConnect() -> pymongo.MongoClient:
    global database

    with open('config/config.json', 'r') as f:
        config = json.load(f)

    database = pymongo.MongoClient(config['databaseAddress'])
    return database

def get_db():
    client = databaseConnect()
    return client["MES-Lite_DEV"]



def mongo_sanitize(doc):
    if isinstance(doc, list):
        return [mongo_sanitize(i) for i in doc]

    if isinstance(doc, dict):
        return {k: mongo_sanitize(v) for k, v in doc.items()}

    if isinstance(doc, Decimal128):
        return float(doc.to_decimal())

    if isinstance(doc, ObjectId):
        return str(doc)

    return doc