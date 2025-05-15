
from flask import Blueprint, redirect, request, flash, url_for, session
from controller.platform_manager.suspend_category_controller import SuspendCategoryController
import logging
from urllib.parse import urlparse


logger = logging.getLogger(__name__)

suspend_category_bp = Blueprint('suspend_category', __name__)

@suspend_category_bp.route('/suspend_category/<int:category_id>', methods=['POST'])
def toggle_status(category_id):
    logger.info(f"Toggle status request for category {category_id}")
    
    if 'user_id' not in session or session.get('role') != 'platform_manager':
        flash("You need to log in as a platform manager first", "error")
        return redirect(url_for('user_login.login'))
    
    referrer = request.referrer

    # Optional: Prevent redirection to external sites
    if referrer:
        parsed = urlparse(referrer)
        if parsed.netloc and parsed.netloc != request.host:
            referrer = None

    controller = SuspendCategoryController()

    try:
        if controller.toggle_category_status(category_id):
            flash('Category status updated successfully', 'success')
        else:
            flash('Failed to update category status', 'error')
    except Exception as e:
        logger.error(f"Error toggling category status: {str(e)}")
        flash('An error occurred while updating category status', 'error')
    
    # Redirect back to referrer if available, else fallback to dashboard
    if referrer and 'suspended' in referrer:
        return redirect(url_for('support_view_suspended_category.view_suspended'))
    
    return redirect(referrer or url_for('platform_manager_dashboard.dashboard'))
