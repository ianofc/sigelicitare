from flask import Blueprint

bp = Blueprint('processos', __name__, url_prefix='/processos')

@bp.route('/ping')
def ping():
    return {'status': 'processos ok'}