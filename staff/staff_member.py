from datetime import datetime

from devices import Phone, Computer

from utils import add_call_log

class Staff_Member():
    def __init__(self, name, department, role):
        self.name = name
        self.department = department
        self.role = role
        self.devices = None

    def add_device(self, device):
        if self.devices is None:
            self.devices = []
        self.devices.append(device)

    def show_devices(self):
        for device in self.devices:
            print(f"{device.name} made by {device.brand}")

    def work(self):
        computer = None
        for device in self.devices:
            if isinstance(device, Computer):
                computer = device
        
        if computer:
            print(f"{self.name} is currently {computer.compute()}")
        else:
            print("No computer to work with")

    def call(self, target):
        phone = None
        for device in self.devices:
            if isinstance(device, Phone):
                phone = device
        
        target_phone = None
        for device in target.devices:
            if isinstance(device, Phone):
                target_phone = device

        if phone and target_phone:
            call_log = {
                "time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "caller": self.name,
                "caller_number": phone.number,
                "target": target.name,         
                "target_number": target_phone.number       
            }

            add_call_log(self, call_log)
            print(f"{self.name} calling {target.name} on {target_phone.number}")