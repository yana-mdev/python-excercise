from unittest import TestCase, main

from project3.mammal import Mammal


class MammalTests(TestCase):
    def setUp(self):
        self.mammal = Mammal("test mammal", "test type", "test sound")

    def test_init(self):
        self.assertEqual("test mammal", self.mammal.name)
        self.assertEqual("test type", self.mammal.type)
        self.assertEqual("test sound", self.mammal.sound)
        self.assertEqual("animals", self.mammal._Mammal__kingdom)

    def test_make_sound(self):
        result = self.mammal.make_sound()
        self.assertEqual("test mammal makes test sound", result)

    def test_get_kingdom(self):
        result = self.mammal.get_kingdom()
        self.assertEqual("animals", result)

    def test__info(self):
        result = self.mammal.info()
        self.assertEqual("test mammal is of type test type", result)

if __name__ == "__main__":
    main()