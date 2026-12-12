import random


class Buster:

    def __init__(self, battery=100):
        self.battery = battery

    def use(self, amount=25):
        self.battery = max(0, self.battery - amount)


class Bebster:

    def __init__(self, price=15):
        self.price = price

    def charge_scooter(self, scooter):
        scooter.battery = 100
        print("Scooter charged to 100%")


class Dupster:

    def __init__(self, name, scooter, station, money=50, gladness=50):
        self.name = name
        self.scooter = scooter
        self.station = station
        self.money = money
        self.gladness = gladness

    def live(self, day):
        print(f"\nDay {day}: {self.name}")
        if self.scooter.battery < 20 and self.money >= self.station.price:
            self.money -= self.station.price
            self.station.charge_scooter(self.scooter)
            print("Charging")
        else:
            action = random.randint(1, 3)
            if action == 1:
                self.scooter.use(25)
                self.gladness += 10
                print("Riding")
            elif action == 2:
                self.scooter.use(20)
                self.money += 30
                self.gladness -= 5
                print("Working")
            else:
                self.gladness += 5
                print("Relaxing")

        print("Money:", self.money)
        print("Gladness:", self.gladness)
        print("Battery:", self.scooter.battery)


scooter = Buster(battery=60)
station = Bebster(price=15)
rider = Dupster("Alex", scooter, station)

for day in range(1, 6):
    rider.live(day)