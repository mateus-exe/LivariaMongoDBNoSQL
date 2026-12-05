import json
import os
from database import get_db, init_db


def importar_backup(caminho_json=None):
    if caminho_json is None:
        raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        caminho_json = os.path.join(raiz, 'backup_livraria_nosql.json')

    with open(caminho_json, 'r', encoding='utf-8') as f:
        dados = json.load(f)

    init_db()
    db = get_db()

    colecoes = ('autores', 'clientes', 'editoras', 'funcionarios', 'livros', 'vendas', 'counters')
    for col in colecoes:
        db[col].delete_many({})
        docs = dados.get(col, [])
        if docs:
            db[col].insert_many(docs)

    print("Backup NoSQL importado com sucesso para o MongoDB!")


if __name__ == '__main__':
    importar_backup()
