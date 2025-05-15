# boundary/platform_manager/view_suspended_category_boundary.py

from flask import Blueprint, render_template, session, redirect, url_for, flash
from controller.platform_manager.suspend_category_controller import SuspendCategoryController
import logging
from support_functions.support_functions import get_suspended_categories_with_counts

logger = logging.getLogger(__name__)

support_view_suspended_category_bp = Blueprint('support_view_suspended_category', __name__)

@support_view_suspended_category_bp.route('/platform_manager/suspended')
def view_suspended():
    logger.info("Viewing suspended categories")
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        flash("You need to log in as a platform manager first", "error")
        return redirect(url_for('user_login.login'))
    
    controller = SuspendCategoryController()
    categories = get_suspended_categories_with_counts()
    
    return render_template('suspended_categories.html', categories=categories)
