from dispatcher import RideDispatcher
from driver import DriverAccount
from passenger import PassengerAccount
from premium_ride import PremiumRide
from standard_ride import StandardRide

# Rides (Friday night queue: 2 Standard, 2 Premium)
ride1 = StandardRide(10)
ride2 = StandardRide(15)
ride3 = PremiumRide(8, "Croissant")
ride4 = PremiumRide(20, "Water")

friday_night_queue = [ride1, ride2, ride3, ride4]

dispatcher = RideDispatcher()
dispatcher.process_ride_queue(friday_night_queue)

# Passenger & Driver test
passenger = PassengerAccount("James")
passenger.top_up_wallet(100)
passenger.pay_for_ride(ride1.calculate_fare())

driver = DriverAccount("John", "ABC-1234")
driver.add_rating(5)
print(driver.get_rating_info())