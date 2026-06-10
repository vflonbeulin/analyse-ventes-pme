import sqlite3
import os
import csv
import requests
import io

# ── Configuration ──────────────────────────────────────────
try:
    DB_PATH  = os.environ["DB_PATH"]
    CSV_STORES_URL  = os.environ["CSV_STORES_URL"]
    CSV_PRODUCTS_URL = os.environ["CSV_PRODUCTS_URL"]
    CSV_SALES_URL = os.environ["CSV_SALES_URL"]
except KeyError as e:
    print(f"Error: Environment variable {e} not found!")

# ── Connect to database  ──────────────────────────────────────────
try:
    conn = sqlite3.connect(DB_PATH)
except sqlite3.Error as e:
    print(f"Database connection error: {e}")
    raise

# ── Helper ─────────────────────
def download_csv(url):
    print(f"Download : {url}")
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return csv.reader(io.StringIO(response.text))
    except requests.exceptions.RequestException as e:
        print(f"Error retrieving data from the URL {url} : {e}")
        return None

# ── HTTP ─────────────────────
# Stores processing
try:
    reader = download_csv(CSV_STORES_URL)
    next(reader)

    # Cleaning columns
    rows = [
        {"city": row[1], "number_employees": row[2]}
        for row in reader
    ]

    cursor = conn.cursor()

    cursor.executemany("""
        INSERT INTO store (city, number_employees)
        VALUES (:city, :number_employees)
    """, rows)

    conn.commit()
    print("Stores data added")

except Exception as e:
    conn.rollback()
    conn.close()
    print(f"\n[Error] An error occurred; the changes have been undone : {e}")
    

# Products processing
try:
    reader = download_csv(CSV_PRODUCTS_URL)
    next(reader)

    # Cleaning columns
    rows = [{""
        "product_name": row[0],
        "ref": row[1],
        "price": row[2],
        "stock": row[3]
    } for row in reader]

    cursor = conn.cursor()

    cursor.executemany("""
        INSERT INTO product (product_name, ref, price, stock)
        VALUES (:product_name, :ref, :price, :stock)
    """, rows)

    conn.commit()
    print("Products data added")

except Exception as e:
        conn.rollback()
        conn.close()
        print(f"\n[Error] An error occurred; the changes have been undone : {e}")


# Sales processing
try:
    reader = download_csv(CSV_SALES_URL)

    # Cleaning columns
    rows = [{""
        "date_sale": row[0],
        "quantity": row[2],
        "store_id": row[3], 
        "product_ref": row[1]
    } for row in reader]

    # Specific condition : "b. Pour les données de vente, créez une condition dans le script pour n'importer que les 
    # nouvelles données qui ne sont pas déjà dans la base de données".

    cursor = conn.cursor()

    for row in rows[1:]:
            
        cursor.execute("""
            SELECT 1 FROM sale 
            WHERE date_sale = ?            
            AND product_ref = ?
            LIMIT 1
        """, (row["date_sale"],  row["product_ref"]))
        
        if_exist = cursor.fetchone()

        if not if_exist:
            # don't find, so import
            cursor.execute("""
                INSERT INTO sale (date_sale, quantity, store_id, product_ref)
                VALUES (?, ?, ?, ?)
            """, (row["date_sale"], row["quantity"], row["store_id"], row["product_ref"]))

    conn.commit()
    print("Sales data added")

except Exception as e:
    conn.rollback()
    conn.close()
    print(f"\n[Error] An error occurred; the changes have been undone : {e}")

conn.close()