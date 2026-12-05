from database import get_db, get_next_sequence


def criar(titulo, isbn, ano, preco, estoque, id_editora):
    db = get_db()
    novo_id = get_next_sequence('livros')
    doc = {
        '_id': novo_id,
        'titulo': titulo,
        'isbn': isbn,
        'ano_publicacao': int(ano),
        'preco': float(preco),
        'estoque': int(estoque),
        'id_editora': id_editora,
        'autores_ids': [],
        'indicador_cancelado': False
    }
    db.livros.insert_one(doc)
    return novo_id


def listar():
    db = get_db()
    return [
        (
            d['_id'],
            d.get('titulo', ''),
            d.get('isbn', ''),
            d.get('ano_publicacao', 0),
            d.get('preco', 0.0),
            d.get('estoque', 0),
            d.get('id_editora')
        )
        for d in db.livros.find({'indicador_cancelado': {'$ne': True}}).sort('_id', 1)
    ]


def atualizar(id_livro, titulo, isbn, ano, preco, estoque, id_editora):
    db = get_db()
    db.livros.update_one(
        {'_id': id_livro},
        {
            '$set': {
                'titulo': titulo,
                'isbn': isbn,
                'ano_publicacao': int(ano),
                'preco': float(preco),
                'estoque': int(estoque),
                'id_editora': id_editora
            }
        }
    )


def deletar(id_livro):
    db = get_db()
    db.livros.update_one(
        {'_id': id_livro},
        {'$set': {'indicador_cancelado': True}}
    )


def atualizar_estoque(id_livro, novo_estoque):
    db = get_db()
    db.livros.update_one(
        {'_id': id_livro},
        {'$set': {'estoque': int(novo_estoque)}}
    )
