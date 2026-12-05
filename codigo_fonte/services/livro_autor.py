from database import get_db


def associar(id_livro, id_autor):
    db = get_db()
    livro = db.livros.find_one({'_id': id_livro}, {'autores_ids': 1})
    if livro and id_autor in livro.get('autores_ids', []):
        raise ValueError("Autor já está associado a este livro.")
    db.livros.update_one(
        {'_id': id_livro},
        {'$addToSet': {'autores_ids': id_autor}}
    )


def listar_por_livro(id_livro):
    db = get_db()
    livro = db.livros.find_one({'_id': id_livro}, {'autores_ids': 1})
    if not livro:
        return []
    autores_ids = livro.get('autores_ids', [])
    if not autores_ids:
        return []
    return [
        (a['_id'], a.get('nome', ''), a.get('nacionalidade', ''))
        for a in db.autores.find({'_id': {'$in': autores_ids}, 'indicador_cancelado': {'$ne': True}}).sort('_id', 1)
    ]


def desassociar(id_livro, id_autor):
    db = get_db()
    db.livros.update_one(
        {'_id': id_livro},
        {'$pull': {'autores_ids': id_autor}}
    )
