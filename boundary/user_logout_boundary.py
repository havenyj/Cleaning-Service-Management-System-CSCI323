from flask import Blueprint, redirect, url_for

import logging

logger = logging.getLogger(__name__)

user_logout_bp = Blueprint('user_logout', __name__)

@user_logout_bp.route('/logout', methods=['GET'])
def logout():
    logging.info("logout called")
    return redirect(url_for('user_login_bp.login')) 
