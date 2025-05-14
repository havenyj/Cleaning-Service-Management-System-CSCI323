# helper_function.py

from entity.service import Service
import logging

logger = logging.getLogger(__name__)

def get_service_details(service_id):
    return Service.get_service_with_category(service_id)

def update_service_category(service_id, category_id):
    try:
        # Remove existing associations
        Service.disassociate_from_category(service_id)

        if category_id and category_id != '0':
            Service.associate_with_category(service_id, category_id)
        return True
    except Exception as e:
        logger.error(f"Category update failed: {str(e)}")
        return False
