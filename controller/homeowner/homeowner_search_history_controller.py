from entity.service import Service

class HomeownerSearchHistoryController:
    @staticmethod
    def search_history_for_homeowner(homeowner_id, filters) -> list[Service]:
        try:
            return Service.search_history_for_homeowner(
                homeowner_id=homeowner_id,
                service_title=filters.get('service_title'),
                start_date=filters.get('start_date'),
                end_date=filters.get('end_date')
            )
        except Exception as e:
            raise Exception(f"Failed to search homeowner history: {str(e)}")
