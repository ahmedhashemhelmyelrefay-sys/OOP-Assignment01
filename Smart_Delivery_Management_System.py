# Classes

import copy


# Create Class
class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number} {self.street}, {self.city}"


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self._tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self._delivery_fee = 0
        self.update_delivery_fee(delivery_fee)
        self.destination = destination

    @property
    def tracking_code(self):
        return self._tracking_code

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if isinstance(value, str) and value.strip() != "":
            self._description = value
        else:
            raise ValueError("Description cannot be empty.")

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if value > 0:
            self._weight = value
        else:
            raise ValueError("Weight must be greater than 0.")

    @property
    def delivery_fee(self):
        return self._delivery_fee

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5)

    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self._delivery_fee = new_fee

    def print_shipment(self):
        print("\n--- Shipment Information ---")
        print(f"Tracking Code: {self.tracking_code}")
        print(f"Description: {self.description}")
        print(f"Weight: {self.weight} KG")
        print(f"Delivery Fee: {self.delivery_fee} EGP")
        print(f"Destination: {self.destination.get_full_address()}")
        print(f"Estimated Cost: {self.estimated_cost} EGP")


class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10

    def __getitem__(self, index):
        if 0 <= index < len(self.__shipments):
            return self.__shipments[index]
        return None

    def __setitem__(self, index, shipment):
        if 0 <= index < len(self.__shipments):
            self.__shipments[index] = shipment

    def add_shipment(self, shipment):
        for i in range(len(self.__shipments)):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False


# main
def main():
    # Console Application Code
    delivery_center = DeliveryCenter()

    for i in range(3):
        print(f"\nEnter Shipment {i + 1} Data")

        tracking_code = input("Tracking Code: ")
        description = input("Description: ")

        while True:
            try:
                weight = float(input("Weight: "))
                if weight <= 0:
                    raise ValueError
                break
            except ValueError:
                print("Please enter a weight greater than 0.")

        while True:
            try:
                delivery_fee = float(input("Delivery Fee: "))
                if delivery_fee <= 0:
                    raise ValueError
                break
            except ValueError:
                print("Please enter a fee greater than 0.")

        city = input("City: ")
        street = input("Street: ")

        while True:
            try:
                building_number = int(input("Building Number: "))
                break
            except ValueError:
                print("Please enter a valid building number.")

        address = DeliveryAddress(city, street, building_number)

        shipment = Shipment(
            tracking_code, description, weight, delivery_fee, address
        )

        if delivery_center.add_shipment(shipment):
            print("Shipment added successfully.")
        else:
            print("Delivery center is full.")

    print("\n--- All Shipments ---")
    for i in range(3):
        shipment = delivery_center[i]
        if shipment is not None:
            shipment.print_shipment()

    search_code = input("\nEnter a tracking code to search: ")
    found = False

    for i in range(10):
        shipment = delivery_center[i]
        if shipment is not None and shipment.tracking_code == search_code:
            print(
                f"\nShipment found: {shipment.tracking_code} - "
                f"{shipment.description}"
            )
            found = True
            break

    if not found:
        print("Shipment not found.")

    # Demonstrate DeliveryAddress copy behavior
    print("\n--- DeliveryAddress Copy Demonstration ---")
    address1 = DeliveryAddress("Cairo", "Tahrir Street", 15)
    address2 = copy.copy(address1)

    address2.city = "Alexandria"
    address2.street = "Corniche Street"
    address2.building_number = 20

    print("Original Address:", address1.get_full_address())
    print("Copied Address:", address2.get_full_address())


main()
