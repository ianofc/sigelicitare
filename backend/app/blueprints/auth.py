from flask import Blueprint

bp = Blueprint('auth', __name__, url_prefix='/auth')

@bp.route('/ping')
def ping():
    return {'status': 'auth ok'}