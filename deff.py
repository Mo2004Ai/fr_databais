import stap as s

# دالة عرض البيانات
def read_all():
    conn = s.get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tab1;")
    rows = cursor.fetchall()
    
    df = s.pd.DataFrame(rows, columns=[desc[0] for desc in cursor.description])
    cursor.close()
    conn.close()
    return df

# دالة التحديث
def update_data(record_id, new_fn, new_ln, new_age):
    conn = s.get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE tab1 SET fn = %s, ln = %s, age = %s WHERE id = %s", (new_fn, new_ln, new_age, record_id))
    conn.commit()
    cursor.close()
    conn.close()

# دالة الحذف
def delete_data(record_id):
    conn = s.get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tab1 WHERE id = %s", (record_id,))
    conn.commit()
    cursor.close()
    conn.close()

# دالة الإدخال
def insert_data(fn, ln, age):
    conn = s.get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tab1 (fn, ln, age) VALUES (%s, %s, %s)", (fn, ln, age))
    conn.commit()
    cursor.close()
    conn.close()

print("Successfully imported functions from deff.py")