import sqlite3
import csv

# conectando no banco
con = sqlite3.connect("passhub.db")
cur = con.cursor()

try:
    # lendo o schema pra criar as tabelas
    with open("schema.sql", "r", encoding="utf-8") as file:
        schema = file.read()

    cur.executescript(schema)

    # lendo o csv
    with open('precos-ficticios.csv', mode='r', newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        # pra cada linha da tabela
        for row in reader:
            # lendo dados da linha
            origem = row["origem"]
            destino = row["destino"]
            companhia = row["companhia"]
            numero_voo = row["numero_voo"]
            data = row["data"]
            preco = row["preco"]

            # inserindo rotas no banco
            cur.execute(
                "INSERT OR IGNORE INTO rotas (origem, destino) VALUES (?, ?)",
                (origem, destino)
            )
            
            # inserindo voos no banco
            cur.execute(
                "SELECT id FROM rotas WHERE origem = ? AND destino = ?",
                (origem, destino)
            )
            rota_id = cur.fetchone()[0]
            cur.execute("INSERT OR IGNORE INTO voos (rota_id, companhia, numero_voo) VALUES (?, ?, ?)", 
                (rota_id, companhia, numero_voo)
            )

            # inserindo precos no banco
            cur.execute(
                "SELECT id FROM voos WHERE rota_id = ? AND companhia = ? AND numero_voo = ?",
                (rota_id, companhia, numero_voo)
            )
            voo_id = cur.fetchone()[0]
            cur.execute(
                "INSERT INTO precos (voo_id, data, preco) VALUES (?, ?, ?)",
                (voo_id, data, float(preco))
            )

    con.commit()
except Exception as e:
    con.rollback()
    print(f"Erro: {e}")
finally:
    con.close()