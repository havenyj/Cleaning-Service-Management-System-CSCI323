


from entity.service import Service
import logging

logger = logging.getLogger(__name__)

class UpdateServiceController:
    def update(self, service_id, title, price):
            logging.info("update called")
            try:
                price = float(price)
            except ValueError:
                logger.warning("Invalid price format.")
                return False

            if price < 0:
                logger.warning("Price cannot be negative.")
                return False

            return Service.update_service(service_id, title, price)