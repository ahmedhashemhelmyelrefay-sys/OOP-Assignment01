class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, delivery_address):
        self.tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self.delivery_fee = delivery_fee
        self.delivery_address = delivery_address

    @property
    def tracking_code(self):
        return self._tracking_code

    @tracking_code.setter
    def tracking_code(self, val):
        if not val or not str(val).strip():
            raise ValueError("TrackingCode cannot be empty or whitespace.")
        self._tracking_code = str(val).strip()

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, val):
        if not val or not str(val).strip():
            raise ValueError("Description cannot be empty or whitespace.")
        self._description = str(val).strip()

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, val):
        if val <= 0:
            raise ValueError("Weight must be greater than 0.")
        self._weight = float(val)

    @property
    def delivery_fee(self):
        return self._delivery_fee

    @delivery_fee.setter
    def delivery_fee(self, val):
        if val <= 0:
            raise ValueError("DeliveryFee must be greater than 0.")
        self._delivery_fee = float(val)

    @property
    def delivery_address(self):
        return self._delivery_address

    @delivery_address.setter
    def delivery_address(self, val):
        if not val or not str(val).strip():
            raise ValueError("Destination cannot be empty or whitespace.")
        self._delivery_address = str(val).strip()

    @property
    def destination(self):
        return self.delivery_address

    @destination.setter
    def destination(self, val):
        self.delivery_address = val

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5)

    def update_delivery_fee(self, new_fee):
        self.delivery_fee = new_fee

    def print_shipment(self):
        print(f"Tracking Code: {self.tracking_code}")
        print(f"Description : {self.description}")
        print(f"Weight : {self.weight} KG")
        print(f"Delivery Fee: {self.delivery_fee} EGP")
        print(f"Estimated Cost: {self.estimated_cost} EGP")


class StandardShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, delivery_address):
        super().__init__(tracking_code, description, weight, delivery_fee, delivery_address)

    def print_shipment(self):
        print("Standard Shipment")
        super().print_shipment()


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, delivery_address, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, delivery_address)
        self.extra_fee = extra_fee

    @property
    def extra_fee(self):
        return self._extra_fee

    @extra_fee.setter
    def extra_fee(self, val):
        if val < 0:
            raise ValueError("ExtraFee must be greater than or equal to 0.")
        self._extra_fee = float(val)

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5) + self.extra_fee

    def print_shipment(self):
        print("Express Shipment")
        print(f"Tracking Code: {self.tracking_code}")
        print(f"Description : {self.description}")
        print(f"Weight : {self.weight} KG")
        print(f"Delivery Fee: {self.delivery_fee} EGP")
        print(f"Extra Fee : {self.extra_fee} EGP")
        print(f"Estimated Cost: {self.estimated_cost} EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee, delivery_address, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee, delivery_address)
        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def destination_country(self):
        return self._destination_country

    @destination_country.setter
    def destination_country(self, val):
        if not val or not str(val).strip():
            raise ValueError("DestinationCountry cannot be null, empty, or whitespace.")
        self._destination_country = str(val).strip()

    @property
    def customs_fee(self):
        return self._customs_fee

    @customs_fee.setter
    def customs_fee(self, val):
        if val < 0:
            raise ValueError("CustomsFee must be greater than or equal to 0.")
        self._customs_fee = float(val)

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5) + self.customs_fee

    def print_shipment(self):
        print("International Shipment")
        print(f"Tracking Code : {self.tracking_code}")
        print(f"Description : {self.description}")
        print(f"Weight : {self.weight} KG")
        print(f"Delivery Fee : {self.delivery_fee} EGP")
        print(f"Destination Country: {self.destination_country}")
        print(f"Customs Fee : {self.customs_fee} EGP")
        print(f"Estimated Cost : {self.estimated_cost} EGP")


class DeliveryCenter:
    def __init__(self, center_name):
        self._shipments = []
        self.center_name = center_name

    @property
    def center_name(self):
        return self._center_name

    @center_name.setter
    def center_name(self, val):
        if not val or not str(val).strip():
            raise ValueError("CenterName cannot be empty or whitespace.")
        self._center_name = str(val).strip()

    def __getitem__(self, key):
        if isinstance(key, int):
            return self._shipments[key]
        if isinstance(key, str):
            target = key.strip().lower()
            for item in self._shipments:
                if item.tracking_code.lower() == target:
                    return item
            return None
        raise KeyError("Invalid key")

    def __setitem__(self, key, val):
        self._shipments[key] = val

    def add_shipment(self, shipment):
        if len(self._shipments) >= 20:
            return False
        self._shipments.append(shipment)
        print("Shipment Added Successfully.")
        return True

    def remove_shipment(self, tracking_code):
        target = tracking_code.strip().lower()
        for i in range(len(self._shipments)):
            if self._shipments[i].tracking_code.lower() == target:
                self._shipments.pop(i)
                return True
        return False

    def print_all_shipments(self):
        print(f"Delivery Center {self.center_name}")
        for s in self._shipments:
            s.print_shipment()


def get_text(prompt):
    while True:
        print(f"Enter {prompt}:")
        txt = input().strip()
        if txt:
            return txt
        print(f"{prompt} cannot be empty or whitespace.")


def get_positive(prompt):
    while True:
        print(f"Enter {prompt}:")
        try:
            num = float(input().strip())
            if num > 0:
                return num
        except ValueError:
            pass
        print(f"{prompt} must be greater than 0.")


def get_zero_or_more(prompt):
    while True:
        print(f"Enter {prompt}:")
        try:
            num = float(input().strip())
            if num >= 0:
                return num
        except ValueError:
            pass
        print(f"{prompt} must be greater than or equal to 0.")


def main():
    center = DeliveryCenter(get_text("Delivery Center Name"))

    s_code = get_text("Tracking Code")
    s_desc = get_text("Description")
    s_weight = get_positive("Weight")
    s_fee = get_positive("Delivery Fee")
    s_addr = get_text("Delivery Address")
    std = StandardShipment(s_code, s_desc, s_weight, s_fee, s_addr)

    e_code = get_text("Tracking Code")
    e_desc = get_text("Description")
    e_weight = get_positive("Weight")
    e_fee = get_positive("Delivery Fee")
    e_addr = get_text("Delivery Address")
    e_extra = get_zero_or_more("Extra Fee")
    exp = ExpressShipment(e_code, e_desc, e_weight, e_fee, e_addr, e_extra)

    i_code = get_text("Tracking Code")
    i_desc = get_text("Description")
    i_weight = get_positive("Weight")
    i_fee = get_positive("Delivery Fee")
    i_addr = get_text("Delivery Address")
    i_country = get_text("Destination Country")
    i_customs = get_zero_or_more("Customs Fee")
    intl = InternationalShipment(i_code, i_desc, i_weight, i_fee, i_addr, i_country, i_customs)

    center.add_shipment(std)
    center.add_shipment(exp)
    center.add_shipment(intl)

    center.print_all_shipments()

    print("Enter Tracking Code to search:")
    found = center[input().strip()]
    if found:
        found.print_shipment()
    else:
        print("Shipment not found.")

    print("Enter Tracking Code to remove:")
    removed = center.remove_shipment(input().strip())
    print("Shipment removed." if removed else "Shipment not found.")

    center.print_all_shipments()


if __name__ == "__main__":
    main()
