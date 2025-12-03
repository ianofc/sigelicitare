from flask import Blueprint

bp = Blueprint('editor', __name__, url_prefix='/editor')

@bp.route('/ping')
def ping():
    return {'status': 'editor ok'}