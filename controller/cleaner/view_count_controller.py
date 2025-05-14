from entity.service import Service

class ServiceViewCountController:
    @staticmethod
    def get_view_count(service_id):
        return Service.get_view_count(service_id)
