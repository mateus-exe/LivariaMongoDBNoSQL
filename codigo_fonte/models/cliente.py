from database import get_db, get_next_sequence


def criar(nome, cpf, email, telefone):
    db = get_db()
    doc = {
        '_id': get_next_sequence('clientes'),
        'nome': nome,
        'cpf': cpf,
        'email': email,
        'telefone': telefone,
        'indicador_cancelado': False
    }
    db.clientes.insert_one(doc)


def listar():
    db = get_db()
    return [
        (d['_id'], d.get('nome', ''), d.get('cpf', ''), d.get('email', ''), d.get('telefone', ''))
        for d in db.clientes.find({'indicador_cancelado': {'$ne': True}}).sort('_id', 1)
    ]


def atualizar(id_cliente, nome, cpf, email, telefone):
    db = get_db()
    db.clientes.update_one(
        {'_id': id_cliente},
        {'$set': {'nome': nome, 'cpf': cpf, 'email': email, 'telefone': telefone}}
    )


def deletar(id_cliente):
    db = get_db()
    db.clientes.update_one(
        {'_id': id_cliente},
        {'$set': {'indicador_cancelado': True}}
    )
