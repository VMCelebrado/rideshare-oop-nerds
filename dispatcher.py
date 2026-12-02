class RideDispatcher:
    def process_ride_queue(self, ride_list):
        print(" Dispatching Ride Queue ")
        total_revenue = 0.0

        # Create a for loop through ride list
        for ride in ride_list:

            # Call start_ride(), add calculated_fare() to total_revenue()
            ride.start_ride()
            total_revenue += ride.calculate_fare()

        print(f"\nTotal Revenue for this batch: ₱{total_revenue:.2f}")
