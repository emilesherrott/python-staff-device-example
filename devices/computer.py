from .base_device import Base_Device

class Computer(Base_Device):
    def __init__(self, name, brand, owner, storage, memory, chip):
        super().__init__(name, brand, owner)
        self.storage = storage
        self.memory = memory
        self.chip = chip
    
    def compute(self):
        return "coding...."