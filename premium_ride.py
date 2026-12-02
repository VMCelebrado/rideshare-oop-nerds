from base_ride import Ride 

class PremiumRide(Ride):
    def __init__(self, distance_km: float, complimentary_snack: str = "Sparkling Water & Truffles"):
        super().__init__(distance_km)
        self.__base_rate: float = 15.00
        self.__complimentary_snack: str = complimentary_snack

    def calculate_fare(self) -> float:
        return self.__base_rate + (self.distance_km * 3.00)

    def start_ride(self) -> None:
        print(f"Starting Premium Ride for {self.distance_km} km. Enjoy your complimentary snack: {self.__complimentary_snack}.")

    def complete_ride(self) -> None:
        self.is_completed = True
        print(
            f"=== VIP Receipt ===\n"
            f"Fare: Php{self.calculate_fare():.2f}\n"
            f"Complimentary Snack: {self.__complimentary_snack}\n"
        )
