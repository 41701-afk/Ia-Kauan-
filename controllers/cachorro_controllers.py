from models.cachorro_models import Cachorro
from db import db
import json
from flask import make_response, request

def get_cachorro():
    cachorro = Cachorro.query.all()
    response = make_response(
        json.dumps({
            'mensagem': 'Lista de cachorros.',
            'dados': [cachorro.json() for cachorro in cachorro]
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'
    return response

def get_cachorro_by_id(cachorro_id):
    cachorro = Cachorro.query.get(cachorro_id)
    if cachorro:
        response = make_response(
            json.dumps({
                'mensagem': 'Cachorro encontrado.',
                'dados': cachorro.json()
            }, ensure_ascii=False, sort_keys=False)
        )
        response.headers['Content-Type'] = 'application/json'
        return response
    else:
        response = make_response(
            json.dumps({'mensagem': 'Cachorro não encontrado.', 'dados': {}}, ensure_ascii=False),
            404
        )
        response.headers['Content-Type'] = 'application/json'
        return response
    
def create_cachorro(cachorro_data):
    novo_cachorro = Cachorro(
        nome=cachorro_data['nome'],
        raca=cachorro_data['raca'],
        idade=cachorro_data['idade']
    )
    db.session.add(novo_cachorro)
    db.session.commit()
    response = make_response(
        json.dumps({
            'mensagem': 'Cachorro cadastrado com sucesso.',
            'cachorro': novo_cachorro.json()
        }, ensure_ascii=False, sort_keys=False)
    )
    response.headers['Content-Type'] = 'application/json'
    return response