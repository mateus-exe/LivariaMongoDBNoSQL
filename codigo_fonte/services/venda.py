import datetime
from database import get_db, get_next_sequence


def registrar_venda(id_cliente, id_funcionario, itens):
    """
    itens: lista de tuplas (id_livro, quantidade)
    """
    db = get_db()
    data_venda = datetime.date.today().isoformat()

    itens_docs = []
    for id_livro, qtde in itens:
        livro = db.livros.find_one({'_id': id_livro, 'indicador_cancelado': {'$ne': True}})
        if not livro or livro.get('estoque', 0) < qtde:
            raise ValueError(f"Estoque insuficiente ou livro {id_livro} não encontrado.")
        itens_docs.append({
            'id_livro': id_livro,
            'quantidade': int(qtde),
            'preco_unitario': float(livro['preco'])
        })

    for item in itens_docs:
        db.livros.update_one(
            {'_id': item['id_livro']},
            {'$inc': {'estoque': -item['quantidade']}}
        )

    id_venda = get_next_sequence('vendas')
    db.vendas.insert_one({
        '_id': id_venda,
        'id_cliente': id_cliente,
        'id_funcionario': id_funcionario,
        'data_venda': data_venda,
        'itens': itens_docs
    })
    return id_venda
