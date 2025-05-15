from entity.service import Service

class CleanerSearchHistoryController:
    @staticmethod
    def search_history(cleaner_id, filters)->list[Service]:
        try:
            return Service.search_history(
                cleaner_id=cleaner_id,
                service_title=filters.get('service_title'),
                start_date=filters.get('start_date'),
                end_date=filters.get('end_date')
            )
        except Exception as e:
            raise Exception(f"Failed to search history: {str(e)}")
