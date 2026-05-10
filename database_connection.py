import pyodbc

connection_str = (
    r'DRIVER={ODBC Driver 17 for SQL Server};'
    r'SERVER=localhost;'
    r'DATABASE=database_design;'
    r'Trusted_Connection=yes;'
)

try:
    conn = pyodbc.connect(connection_str)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM Book")

    for row in cursor.fetchall():
        print(row)

except Exception as e:
    print(f"Error: {e}")
    
finally:
    if 'conn' in locals():
        conn.close()