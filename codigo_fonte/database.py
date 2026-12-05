from pymongo import MongoClient, ReturnDocument

# CONFIGURAÇÃO DO MONGODB:
# Certifique-se de que o serviço do MongoDB está em execução (padrão: localhost:27017).
DB_CONFIG = {
    'uri': 'mongodb://localhost:27017/',
    'dbname': 'livraria_db'
}

_client = None


def get_client():
    global _client
    if _client is None:
        _client = MongoClient(DB_CONFIG['uri'])
    return _client


def get_db():
    return get_client()[DB_CONFIG['dbname']]


def get_next_sequence(collection_name):
    """Gera IDs inteiros auto-incrementais usando a coleção 'counters'."""
    db = get_db()
    counter = db.counters.find_one_and_update(
        {'_id': collection_name},
        {'$inc': {'seq': 1}},
        upsert=True,
        return_document=ReturnDocument.AFTER
    )
    return counter['seq']


def init_db():
    """Garante a existência das coleções e índices básicos no MongoDB."""
    db = get_db()
    existing = set(db.list_collection_names())
    for name in ('autores', 'editoras', 'livros', 'clientes', 'funcionarios', 'vendas', 'counters'):
        if name not in existing:
            db.create_collection(name)

    db.livros.create_index('id_editora')
    db.livros.create_index('autores_ids')
    db.vendas.create_index('id_cliente')
    db.vendas.create_index('id_funcionario')
    db.vendas.create_index('data_venda')
