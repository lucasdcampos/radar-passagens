import sqlite3
import json

con = sqlite3.connect("passhub.db")
cur = con.cursor()

ultima_data = cur.execute("SELECT MAX(data) FROM precos").fetchone()[0]
rotas = cur.execute("SELECT id, origem, destino FROM rotas ORDER BY origem, destino").fetchall()

dados = []

for rota_id, origem, destino in rotas:
    media_30d = cur.execute("""
        SELECT AVG(p.preco)
        FROM precos p
        JOIN voos v ON p.voo_id = v.id
        WHERE v.rota_id = ? AND p.data >= date(?, '-30 days')
    """, (rota_id, ultima_data)).fetchone()[0]

    historico = cur.execute("""
        SELECT p.data, ROUND(MIN(p.preco), 2) AS menor_preco
        FROM precos p
        JOIN voos v ON p.voo_id = v.id
        WHERE v.rota_id = ?
        GROUP BY p.data
        ORDER BY p.data DESC
    """, (rota_id,)).fetchall()

    preco_atual = historico[0][1]

    if preco_atual <= media_30d * 0.90:
        status = "Bom preço"
    elif preco_atual >= media_30d * 1.10:
        status = "Caro"
    else:
        status = "Preço normal"

    dados.append({
        "rota": f"{origem} -> {destino}",
        "preco_atual": preco_atual,
        "media_30d": round(media_30d, 2),
        "status": status,
        "historico": [{"data": d, "preco": p} for d, p in historico]
    })

with open("dados.json", "w", encoding="utf-8") as f:
    json.dump(dados, f, ensure_ascii=False, indent=2)

con.close()
print("json gerado com sucesso")
