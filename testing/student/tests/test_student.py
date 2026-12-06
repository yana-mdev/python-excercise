from unittest import TestCase, main

from project3.student import Student


class StudentTests(TestCase):
    def setUp(self):
        self.student1 = Student("student1", {"Python": ["n1", "n2", "n3"], "Java": ["n1", "n2"]})
        self.student2 = Student("student2")

    def test_init_with_courses(self):
        self.assertEqual("student1", self.student1.name)
        self.assertEqual({"Python": ["n1", "n2", "n3"], "Java": ["n1", "n2"]}, self.student1.courses)
        self.assertIsInstance(self.student1.name, str)
        self.assertIsInstance(self.student1.courses, dict)

    def test_init_without_courses(self):
        self.assertEqual("student2", self.student2.name)
        self.assertEqual(None, self.student2.courses)
        self.assertIsInstance(self.student2.name, str)
        self.assertIsInstance(self.student2.courses, dict)

    def test_enroll_in_existing_course(self):
        result = self.student1.enroll("Python", ["n4", "n5"])
        self.assertEqual("Course already added. Notes have been updated.", result)
        self.assertEqual({"Python": ["n1", "n2", "n3", "n4", "n5"], "Java": ["n1", "n2"]}, self.student1.courses)

        result = self.student1.enroll("Python", ["n6", "n7"], "N")
        self.assertEqual("Course already added. Notes have been updated.", result)
        self.assertEqual({"Python": ["n1", "n2", "n3", "n4", "n5", "n6", "n7"], "Java": ["n1", "n2"]}, self.student1.courses)

    def test_enroll_not_existing_course_with_y(self):
        result = self.student1.enroll("JS", ["n1", "n2"], "Y")
        self.assertEqual("Course and course notes have been added.", result)
        self.assertIn("JS", self.student1.courses)
        self.assertEqual({"Python": ["n1", "n2", "n3"], "Java": ["n1", "n2"], "JS": ["n1", "n2"]}, self.student1.courses)

    def test_enroll_not_existing_course_with_empty_string(self):
        result = self.student1.enroll("JS", ["n1", "n2"], "")
        self.assertEqual("Course and course notes have been added.", result)
        self.assertIn("JS", self.student1.courses)
        self.assertEqual({"Python": ["n1", "n2", "n3"], "Java": ["n1", "n2"], "JS": ["n1", "n2"]},
                         self.student1.courses)

    def test_enroll_not_existing_course_without_notes(self):
        result = self.student1.enroll("JS", ["n1", "n2"], "Z")
        self.assertEqual("Course has been added.", result)
        self.assertIn("JS", self.student1.courses)
        self.assertEqual({"Python": ["n1", "n2", "n3"], "Java": ["n1", "n2"], "JS": []},
                         self.student1.courses)

    def test_add_notes_course_not_found(self):
        with self.assertRaises(Exception) as ex:
            self.student1.add_notes("C#", "n3")
        self.assertEqual("Cannot add notes. Course not found.", str(ex.exception))

    def test_add_notes(self):
        result = self.student1.add_notes("Java", "n3")
        self.assertEqual("Notes have been updated", result)
        self.assertEqual(['n1', 'n2', 'n3'], self.student1.courses["Java"])

    def test_leave_course_not_found(self):
        with self.assertRaises(Exception) as ex:
            self.student1.leave_course("C#")
        self.assertEqual("Cannot remove course. Course not found.", str(ex.exception))

    def test_leave_notes(self):
        result = self.student1.leave_course("Java")
        self.assertEqual("Course has been removed", result)
        self.assertEqual({"Python": ["n1", "n2", "n3"]}, self.student1.courses)

if __name__ == '__main__':
    main()