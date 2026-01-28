from services.dashboard_service import DashboardService


class DashboardController:
    def __init__(self, view):
        self.view = view
        self.service = DashboardService()
        self.load()

    def load(self):
        counts = self.service.get_counts()
        self.view.set_counts(
            users=counts["users"],
            pets=counts["pets"],
            adopters=counts["adopters"],
            adoptions=counts["adoptions"],
        )

        # chart data
        pets_status = self.service.pets_by_status()
        if not pets_status:
            pets_status = {"Available": 0, "Reserved": 0, "Adopted": 0}
        self.view.set_pets_by_status_chart(pets_status)
