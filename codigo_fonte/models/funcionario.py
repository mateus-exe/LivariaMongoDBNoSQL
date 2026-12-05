from database import get_db, get_next_sequence


def criar(nome, cargo, salario):
    db = get_db()
    doc = {
        '_id': get_next_sequence('funcionarios'),
        'nome': nome,
        'cargo': cargo,
        'salario': float(salario),
        'indicador_cancelado': False
    }
    db.funcionarios.insert_one(doc)


def listar():
    db = get_db()
    return [
        (d['_id'], d.get('nome', ''), d.get('cargo', ''), d.get('salario', 0.0))
        for d in db.funcionarios.find({'indicador_cancelado': {'$ne': True}}).sort('_id', 1)
    ]


def atualizar(id_funcionario, nome, cargo, salario):
    db = get_db()
    db.funcionarios.update_one(
        {'_id': id_funcionario},
        {'$set': {'nome': nome, 'cargo': cargo, 'salario': float(salario)}}
    )


def deletar(id_funcionario):
    db = get_db()
    db.funcionarios.update_one(
        {'_id': id_funcionario},
        {'$set': {'indicador_cancelado': True}}
    )
