import psycopg2
import pandas as pd

#  إعدادات الاتصالة
db_config = {
    "user": "postgres",
    "password": "", 
    "host": "127.0.0.1",
    "port": "5432",
    "database": "db"
}

def set_password(pwd):
    db_config["password"] = pwd

def get_connection():
    return psycopg2.connect(**db_config)

print("Successfully imported stap.py")