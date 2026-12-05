from database import get_db


def vendas_por_periodo_e_funcionario(data_inicio, data_fim, id_funcionario):
    db = get_db()
    pipeline = [
        {
            '$match': {
                'id_funcionario': id_funcionario,
                'data_venda': {'$gte': data_inicio, '$lte': data_fim}
            }
        },
        {
            '$lookup': {
                'from': 'clientes',
                'localField': 'id_cliente',
                'foreignField': '_id',
                'as': 'cliente'
            }
        },
        {
            '$unwind': {
                'path': '$cliente',
                'preserveNullAndEmptyArrays': True
            }
        },
        {
            '$project': {
                '_id': 1,
                'data_venda': 1,
                'cliente_nome': {'$ifNull': ['$cliente.nome', 'Desconhecido']},
                'total': {
                    '$sum': {
                        '$map': {
                            'input': {'$ifNull': ['$itens', []]},
                            'as': 'item',
                            'in': {'$multiply': ['$$item.quantidade', '$$item.preco_unitario']}
                        }
                    }
                }
            }
        },
        {'$sort': {'_id': 1}}
    ]
    return [
        (d['_id'], d['data_venda'], d['cliente_nome'], float(d['total']))
        for d in db.vendas.aggregate(pipeline)
    ]


def livros_mais_vendidos():
    db = get_db()
    pipeline = [
        {'$unwind': '$itens'},
        {
            '$group': {
                '_id': '$itens.id_livro',
                'total_vendido': {'$sum': '$itens.quantidade'}
            }
        },
        {
            '$lookup': {
                'from': 'livros',
                'localField': '_id',
                'foreignField': '_id',
                'as': 'livro'
            }
        },
        {'$unwind': '$livro'},
        {
            '$project': {
                '_id': 0,
                'titulo': '$livro.titulo',
                'total_vendido': 1
            }
        },
        {'$sort': {'total_vendido': -1}}
    ]
    return [
        (d['titulo'], int(d['total_vendido']))
        for d in db.vendas.aggregate(pipeline)
    ]


def faturamento_por_cliente():
    db = get_db()
    pipeline = [
        {'$unwind': '$itens'},
        {
            '$group': {
                '_id': '$id_cliente',
                'faturamento': {
                    '$sum': {'$multiply': ['$itens.quantidade', '$itens.preco_unitario']}
                }
            }
        },
        {
            '$lookup': {
                'from': 'clientes',
                'localField': '_id',
                'foreignField': '_id',
                'as': 'cliente'
            }
        },
        {'$unwind': '$cliente'},
        {
            '$project': {
                '_id': 0,
                'nome': '$cliente.nome',
                'faturamento': 1
            }
        },
        {'$sort': {'faturamento': -1}}
    ]
    return [
        (d['nome'], float(d['faturamento']))
        for d in db.vendas.aggregate(pipeline)
    ]
