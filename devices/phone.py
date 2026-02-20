from .base_device import Base_Device

class Phone(Base_Device):
    def __init__(self, name, brand, owner, number):
        super().__init__(name, brand, owner)
        self.number = number