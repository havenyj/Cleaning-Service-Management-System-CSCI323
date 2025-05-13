

from flask import Blueprint, render_template, session, redirect, url_for, flash
from entity.category import Category
# from entity.category_service_mapping import CategoryMapping
import logging

logger = logging.getLogger(__name__)

platform_manager_bp = Blueprint('platform_manager_dashboard', __name__, template_folder='templates')



@platform_manager_bp.route('/platform_manager/dashboard')
def dashboard():
    logging.info("dashboard called")
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        flash("You need to log in as a platform manager first", "error")
        return redirect(url_for('user_login.login'))
    
    # Only show active categories
    categories = Category.get_all_categories(status='active')
    #changed by gautam
    #categories = CategoryMapping.get_all_catserv_mapping()
    return render_template('platform_manager_dashboard.html', 
                         categories=categories, 
                         Category=Category)