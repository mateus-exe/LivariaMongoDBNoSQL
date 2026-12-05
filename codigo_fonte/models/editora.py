from database import get_db, get_next_sequence


def criar(nome, endereco, telefone):
    db = get_db()
    doc = {
        '_id': get_next_sequence('editoras'),
        'nome': nome,
        'endereco': endereco,
        'telefone': telefone,
        'indicador_cancelado': False
    }
    db.editoras.insert_one(doc)


def listar():
    db = get_db()
    return [
        (d['_id'], d.get('nome', ''), d.get('endereco', ''), d.get('telefone', ''))
        for d in db.editoras.find({'indicador_cancelado': {'$ne': True}}).sort('_id', 1)
    ]


def atualizar(id_editora, nome, endereco, telefone):
    db = get_db()
    db.editoras.update_one(
        {'_id': id_editora},
        {'$set': {'nome': nome, 'endereco': endereco, 'telefone': telefone}}
    )


def deletar(id_editora):
    db = get_db()
    db.editoras.update_one(
        {'_id': id_editora},
        {'$set': {'indicador_cancelado': True}}
    )
