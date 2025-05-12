
from entity.service import Service

class HomeownerViewHistoryController:
    @staticmethod
    def get_all_history(homeowner_id)->list[Service]:
        try:
            return Service.get_all_homeowner_history(homeowner_id)
        except Exception as e:
            raise Exception(f"Failed to get history: {str(e)}")