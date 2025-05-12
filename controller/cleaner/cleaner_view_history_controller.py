from entity.service import Service

class CleanerViewHistoryController:
    @staticmethod
    def get_all_history(cleaner_id)->list[Service]:
        try:
            return Service.get_all_history(cleaner_id)
        except Exception as e:
            raise Exception(f"Failed to get history: {str(e)}")