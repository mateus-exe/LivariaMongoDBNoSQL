from database import get_db, get_next_sequence


def criar(nome, nacionalidade):
    db = get_db()
    doc = {
        '_id': get_next_sequence('autores'),
        'nome': nome,
        'nacionalidade': nacionalidade,
        'indicador_cancelado': False
    }
    db.autores.insert_one(doc)


def listar():
    db = get_db()
    return [
        (d['_id'], d.get('nome', ''), d.get('nacionalidade', ''))
        for d in db.autores.find({'indicador_cancelado': {'$ne': True}}).sort('_id', 1)
    ]


def atualizar(id_autor, nome, nacionalidade):
    db = get_db()
    db.autores.update_one(
        {'_id': id_autor},
        {'$set': {'nome': nome, 'nacionalidade': nacionalidade}}
    )


def deletar(id_autor):
    db = get_db()
    db.autores.update_one(
        {'_id': id_autor},
        {'$set': {'indicador_cancelado': True}}
    )
