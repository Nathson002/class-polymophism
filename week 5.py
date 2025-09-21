# ------------------------
# Base Classes
# ------------------------

class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.__battery = 100  # encapsulated attribute

    def call(self, number):
        print(f"📞 {self.brand} {self.model} is calling {number}...")

    def charge(self, amount):
        self.__battery = min(100, self.__battery + amount)
        print(f"🔋 Battery charged to {self.__battery}%")

    def get_battery(self):
        return self.__battery

    def info(self):
        print(f"📱 {self.brand} {self.model} ({self.storage}GB) | Battery: {self.__battery}%")


class iPhone(Smartphone):
    def __init__(self, model, storage, face_id=True):
        super().__init__("Apple", model, storage)
        self.face_id = face_id

    def unlock(self):
        if self.face_id:
            print("🔓 iPhone unlocked with Face ID")
        else:
            print("🔓 iPhone unlocked with passcode")


class AndroidPhone(Smartphone):
    def __init__(self, brand, model, storage, fingerprint=True):
        super().__init__(brand, model, storage)
        self.fingerprint = fingerprint

    def unlock(self):
        if self.fingerprint:
            print("🔓 Android unlocked with fingerprint")
        else:
            print("🔓 Android unlocked with PIN")


# ------------------------
# Vehicle Classes (Polymorphism)
# ------------------------

class Vehicle:
    def move(self):
        print("This vehicle moves somehow.")

class Car(Vehicle):
    def move(self):
        print("🚗 Driving on the road.")

class Plane(Vehicle):
    def move(self):
        print("✈️ Flying in the sky.")

class Boat(Vehicle):
    def move(self):
        print("⛵ Sailing on the water.")


# ------------------------
# Person Class (Brings Everything Together)
# ------------------------

class Person:
    def __init__(self, name, phone, vehicle):
        self.name = name
        self.phone = phone
        self.vehicle = vehicle

    def travel(self):
        print(f"\n👤 {self.name} is starting a journey...")
        self.vehicle.move()

    def communicate(self, friend_name, friend_number):
        print(f"\n👤 {self.name} wants to call {friend_name}")
        self.phone.unlock()
        self.phone.call(friend_number)

    def status(self):
        print(f"\n📌 Status of {self.name}:")
        self.phone.info()


# ------------------------
# Simulation
# ------------------------

if __name__ == "__main__":
    # Create phones
    alice_phone = iPhone("14 Pro", 256)
    bob_phone = AndroidPhone("Samsung", "Galaxy S22", 128)

    # Create vehicles
    alice_vehicle = Car()
    bob_vehicle = Plane()

    # Create people
    alice = Person("Alice", alice_phone, alice_vehicle)
    bob = Person("Bob", bob_phone, bob_vehicle)

    # Run simulation
    alice.status()
    bob.status()

    alice.travel()
    bob.travel()

    alice.communicate("Bob", "555-1234")
    bob.communicate("Alice", "555-5678")

    # Show encapsulation in action
    print("\n🔋 Battery check:")
    print(f"Alice's phone battery: {alice.phone.get_battery()}%")
    print(f"Bob's phone battery: {bob.phone.get_battery()}%")

    # Charge phones
    alice.phone.charge(20)
    bob.phone.charge(10)
