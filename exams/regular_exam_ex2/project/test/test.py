
import unittest
from project.star_system import StarSystem


class TestStarSystem(unittest.TestCase):

    def setUp(self):
        self.system = StarSystem("Solar System","Yellow dwarf","Single",8,(1.0, 5.0))

    def test_init_valid_data(self):
        self.assertEqual(self.system.name, "Solar System")
        self.assertEqual(self.system.star_type, "Yellow dwarf")
        self.assertEqual(self.system.system_type, "Single")
        self.assertEqual(self.system.num_planets, 8)
        self.assertEqual(self.system.habitable_zone_range, (1.0, 5.0))

    def test_init_without_habitable_zone(self):
        system = StarSystem("Alpha", "Red dwarf", "Binary", 3)
        self.assertIsNone(system.habitable_zone_range)

    def test_name_valid(self):
        self.system.name = "Andromeda"
        self.assertEqual(self.system.name, "Andromeda")

    def test_name_empty(self):
        with self.assertRaises(ValueError) as error:
            self.system.name = ""
        self.assertEqual(str(error.exception),"Name must be a non-empty string.")

    def test_name_whitespace(self):
        with self.assertRaises(ValueError):
            self.system.name = "   "

    def test_star_type_valid(self):
        for star_type in StarSystem._STAR_TYPES:
            self.system.star_type = star_type
            self.assertEqual(self.system.star_type, star_type)

    def test_star_type_invalid(self):
        with self.assertRaises(ValueError) as error:
            self.system.star_type = "Green giant"
        self.assertEqual(str(error.exception),f"Star type must be one of {sorted(StarSystem._STAR_TYPES)}.")

    def test_system_type_valid(self):
        for system_type in StarSystem._STAR_SYSTEM_TYPES:
            self.system.system_type = system_type
            self.assertEqual(self.system.system_type, system_type)

    def test_system_type_invalid(self):
        with self.assertRaises(ValueError) as error:
            self.system.system_type = "Double"

        self.assertEqual(str(error.exception),f"System type must be one of {sorted(StarSystem._STAR_SYSTEM_TYPES)}.")

    def test_num_planets_valid(self):
        self.system.num_planets = 10
        self.assertEqual(self.system.num_planets, 10)

    def test_num_planets_zero(self):
        self.system.num_planets = 0
        self.assertEqual(self.system.num_planets, 0)

    def test_num_planets_negative(self):
        with self.assertRaises(ValueError) as error:
            self.system.num_planets = -1

        self.assertEqual(str(error.exception),"Number of planets must be a non-negative integer.")

    def test_habitable_zone_valid(self):
        self.system.habitable_zone_range = (2.0, 8.0)
        self.assertEqual( self.system.habitable_zone_range, (2.0, 8.0) )

    def test_habitable_zone_none(self):
        self.system.habitable_zone_range = None
        self.assertIsNone(self.system.habitable_zone_range)

    def test_habitable_zone_invalid_length(self):
        with self.assertRaises(ValueError) as error:
            self.system.habitable_zone_range = (1.0, 2.0, 3.0)

        self.assertEqual(str(error.exception), "Habitable zone range must be a tuple of two numbers (start, end) where start < end." )

    def test_habitable_zone_equal_values(self):
        with self.assertRaises(ValueError):
            self.system.habitable_zone_range = (3.0, 3.0)

    def test_habitable_zone_reversed_values(self):
        with self.assertRaises(ValueError):
            self.system.habitable_zone_range = (5.0, 2.0)

    def test_is_habitable_true(self):
        self.assertTrue(self.system.is_habitable)

    def test_is_habitable_without_zone(self):
        self.system.habitable_zone_range = None
        self.assertFalse(self.system.is_habitable)

    def test_is_habitable_without_planets(self):
        self.system.num_planets = 0
        self.assertFalse(self.system.is_habitable)


    def test_gt_first_system_has_wider_zone(self):
        system_two = StarSystem("Alpha", "Red dwarf", "Binary", 3,(1.0, 4.0))
        self.assertTrue(self.system > system_two)

    def test_gt_second_system_has_wider_zone(self):
        system_two = StarSystem("Alpha", "Red dwarf","Binary",3,(1.0, 8.0))

        self.assertFalse(self.system > system_two)

    def test_gt_equal_zones(self):
        system_two = StarSystem("Alpha", "Red dwarf", "Binary",3,(2.0, 6.0))

        self.assertFalse(self.system > system_two)

    def test_gt_first_system_not_habitable(self):
        system_two = StarSystem("Alpha", "Red dwarf", "Binary",3,(1.0, 4.0))
        self.system.habitable_zone_range = None

        with self.assertRaises(ValueError):
            self.system > system_two

    def test_gt_second_system_not_habitable(self):
        system_two = StarSystem("Alpha", "Red dwarf", "Binary",3,(1.0, 4.0))

        with self.assertRaises(ValueError):
            self.system > system_two


    def test_compare_first_system_wider(self):
        system_two = StarSystem("Alpha", "Red dwarf", "Binary",3,(1.0, 4.0))

        result = StarSystem.compare_star_systems(self.system, system_two )

        self.assertEqual(result,"Solar System has a wider habitable zone than Alpha.")

    def test_compare_second_system_wider(self):
        system_two = StarSystem("Alpha", "Red dwarf", "Binary",3,(1.0, 8.0))

        result = StarSystem.compare_star_systems( self.system, system_two )

        self.assertEqual(result, "Alpha has a wider or equal habitable zone compared to Solar System." )

    def test_compare_equal_zones(self):
        system_two = StarSystem("Alpha", "Red dwarf", "Binary",3,(2.0, 6.0) )

        result = StarSystem.compare_star_systems(self.system, system_two )

        self.assertEqual( result,"Alpha has a wider or equal habitable zone compared to Solar System." )

    def test_compare_when_one_system_is_not_habitable(self):
        system_two = StarSystem("Alpha", "Red dwarf", "Binary", 3, (1.0, 4.0))
        system_two.habitable_zone_range = None

        result = StarSystem.compare_star_systems(self.system, system_two)
        self.assertEqual(result, "Comparison not possible: One or both systems lack a defined habitable zone or planets." )


if __name__ == "__main__":
    unittest.main()
