from entity.service import Service

class HomeownerSearchHistoryController:
    @staticmethod
    def search_history_for_homeowner(homeowner_id, filters) -> list[Service]:
        """
        Search homeowner's past bookings with filters.
        Args:
            homeowner_id: ID of the homeowner.
            filters: Dictionary containing 'service_title', 'start_date', 'end_date'.
        Returns:
            List of matching service history records.
        """
        try:
            return Service.search_history_for_homeowner(
                homeowner_id=homeowner_id,
                service_title=filters.get('service_title'),
                start_date=filters.get('start_date'),
                end_date=filters.get('end_date')
            )
        except Exception as e:
            raise Exception(f"Failed to search homeowner history: {str(e)}")
