class TaxiBooking:
    def book(self):
        print("-----------------------")
        print("Taxi Booking Confirmed.")
        print("-----------------------")

class BusBooking:
    def book(self):
        print("----------------------")
        print("Bus Booking Confirmed.")
        print("----------------------")
class TrainBooking:
    def book(self):
        print("------------------------")
        print("Train Booking Confirmed.")
        print("------------------------")

class PlaneBooking:
    def book(self):
        print("-----------------------")
        print("Plane Booking Confirmed")
        print("-----------------------")

class TransportFactory:
    def createTransport(self, transportType):
        if transportType == "Taxi":
            return TaxiBooking()
        elif transportType == "Bus":
            return BusBooking()
        elif transportType == "Train":
            return TrainBooking()
        elif transportType == "Plane":
            return PlaneBooking()
        return None


    def showTransport(self):
        transportList = ["Taxi", "Bus", "Train", "Plane"]
        print("Choose your transport method:")
        print("---------")
        for x in transportList:
            print("- ", x, " -")
        print("---------")
        print("Exit")
        print("---------")


factory = TransportFactory()
while True:
    factory.showTransport()
    selection = input("Enter the transportation that you want to book. ").capitalize()

    if selection == "Exit":
        break

    transport = factory.createTransport(selection)

    if transport is None:
        print("Invalid option.")

    transport.book()
