from unittest import TestCase, main

from project3.vehicle import Vehicle


class VehicleTests(TestCase):
    def setUp(self) -> None:
        self.vehicle = Vehicle(30, 120)

    def test_class_attributes_types(self):
        self.assertIsInstance(self.vehicle.DEFAULT_FUEL_CONSUMPTION, float)
        self.assertIsInstance(self.vehicle.fuel_consumption, float)
        self.assertIsInstance(self.vehicle.fuel, float)
        self.assertIsInstance(self.vehicle.capacity, float)
        self.assertIsInstance(self.vehicle.horse_power, float)


    def test_init(self):
        self.assertEqual(30, self.vehicle.fuel)
        self.assertEqual(30, self.vehicle.capacity)
        self.assertEqual(120, self.vehicle.horse_power)
        self.assertEqual(1.25, self.vehicle.fuel_consumption)

    def test_drive_success(self):
        self.vehicle.drive(5)
        self.assertEqual(23.75, self.vehicle.fuel)

    def test_drive_fail(self):
        self.vehicle.fuel = 1
        with self.assertRaises(Exception) as ex:
            self.vehicle.drive(5)
        self.assertEqual("Not enough fuel", str(ex.exception))

    def test_refuel_success(self):
        self.vehicle.fuel = 1
        self.vehicle.refuel(2.5)
        self.assertEqual(3.5, self.vehicle.fuel)

    def test_refuel_fail(self):
        self.vehicle.fuel = 35
        with self.assertRaises(Exception) as ex:
            self.vehicle.refuel(2)
        self.assertEqual("Too much fuel", str(ex.exception))

    def test_str(self):
        expected = f"The vehicle has {self.vehicle.horse_power} " \
               f"horse power with {self.vehicle.fuel} fuel left and {self.vehicle.fuel_consumption} fuel consumption"

        self.assertEqual(expected, str(self.vehicle.__str__()))



if __name__ == '__main__':
    main()