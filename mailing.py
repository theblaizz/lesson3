from address import Address

class Mailing:
    def __init__(self, to_address, from_address, cost, track):
        self.to_address = to_address
        self.from_address = from_address
        self.cost = cost
        self.track = track

    def __str__(self):
        from_address_str = ", ".join([str(from_address) for from_address in self.from_address])
        return f"{self.to_address} стоимость : {from_address_str}"