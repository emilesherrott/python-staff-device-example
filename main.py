from staff import Staff_Member
from devices import Computer, Phone

emiles_phone = Phone("iPhone 12", "Apple", "Emile", "01234567890")
emiles_laptop = Computer("MacBook Pro", "Apple", "Emile", "1086GB", "8GB", "M1")
emile = Staff_Member("Emile", "Academy", "Trainer")
emile.add_device(emiles_phone)
emile.add_device(emiles_laptop)

simons_phone = Phone("Samsung Galaxy 10", "Samsung", "Simon", "09876543210")
simon = Staff_Member("Simon", "Academy", "Training Lead")
simon.add_device(simons_phone)

emile.work()
emile.call(simon)