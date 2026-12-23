import sqlite3

conn = sqlite3.connect('hotel_plus.db')

cursor = conn.cursor()

cursor.execute(
    """
        CREATE TABLE IF NOT EXISTS usuarios(
            id INTEGER PRIMARY KEY,
            nome TEXT,
            email TEXT UNIQUE
        )
    """
)


lista_usuarios = [("Vinicius", "vinicius.matheus@gmail.com"), ("Theo", "theo.hibe@gmail.com")]

cursor.executemany("INSERT OR IGNORE INTO usuarios(nome, email) VALUES (?, ?)", lista_usuarios)

conn.commit()

cursor.execute(
    """
        SELECT * FROM usuarios
    """
)

usuarios = cursor.fetchall()
for usuario in usuarios:
    print(usuario)

conn.close()