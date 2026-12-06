from unittest import TestCase, main

from project3.hero import Hero


class HeroTests(TestCase):
    username = "test"
    level = 1
    health = 100.0
    damage = 150.0

    def setUp(self):
        self.hero = Hero(self.username, self.level, self.health, self.damage)

    def test_class_attributes_types(self):
        self.assertIsInstance(self.hero.username, str)
        self.assertIsInstance(self.hero.level, int)
        self.assertIsInstance(self.hero.health, float)
        self.assertIsInstance(self.hero.damage, float)

    def test_init(self):
        self.assertEqual(self.username, self.hero.username)
        self.assertEqual(self.level, self.hero.level)
        self.assertEqual(self.health, self.hero.health)
        self.assertEqual(self.damage, self.hero.damage)

    def test_battle_you_cannot_fight_yourself(self):
        enemy = Hero(self.username, self.level, self.health, self.damage)
        with self.assertRaises(Exception) as ex:
            self.hero.battle(enemy)
        self.assertEqual("You cannot fight yourself", str(ex.exception))

    def test_battle_your_health_zero_or_less(self):
        self.hero.health = 0
        enemy = Hero("Enemy", self.level, self.health, self.damage)

        with self.assertRaises(ValueError) as ex:
            self.hero.battle(enemy)
        self.assertEqual("Your health is lower than or equal to 0. You need to rest", str(ex.exception))

        self.hero.health = -1
        with self.assertRaises(ValueError) as ex:
            self.hero.battle(enemy)
        self.assertEqual("Your health is lower than or equal to 0. You need to rest", str(ex.exception))

    def test_battle_enemy_health_zero_or_less(self):
        enemy = Hero("enemy", self.level, 0, self.damage)
        with self.assertRaises(ValueError) as ex:
            self.hero.battle(enemy)
        self.assertEqual("You cannot fight enemy. He needs to rest", str(ex.exception))

        enemy2 = Hero("enemy", self.level, -2, self.damage)
        with self.assertRaises(ValueError) as ex:
            self.hero.battle(enemy2)
        self.assertEqual("You cannot fight enemy. He needs to rest", str(ex.exception))

    def test_draw(self):
        enemy = Hero("Enemy", self.level, self.health, self.damage)
        result = self.hero.battle(enemy)
        self.assertEqual("Draw", result)
        self.assertEqual(1, self.hero.level)
        self.assertEqual(-50, self.hero.health)
        self.assertEqual(150, self.hero.damage)


    def test_win(self):
        enemy = Hero("Enemy", self.level, self.health, 50)
        result = self.hero.battle(enemy)
        self.assertEqual("You win", result)
        self.assertEqual(2, self.hero.level)
        self.assertEqual(55, self.hero.health)
        self.assertEqual(155, self.hero.damage)

    def test_lose(self):
        self.hero.damage = 1
        enemy = Hero("Enemy", self.level, self.health, 150)
        result = self.hero.battle(enemy)
        self.assertEqual("You lose", result)
        self.assertEqual(1, self.hero.level)
        self.assertEqual(-50, self.hero.health)
        self.assertEqual(1, self.hero.damage)

    def test_str(self):
        expected = f"Hero {self.username}: {self.level} lvl\n" \
               f"Health: {self.health}\n" \
               f"Damage: {self.damage}\n"

        self.assertEqual(expected, self.hero.__str__())



if __name__ == '__main__':
    main()