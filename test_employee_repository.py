import unittest
from unittest.mock import patch, MagicMock
from employee_repository import EmployeeRepository

class TestEmployeeRepository(unittest.TestCase):

    def setUp(self):
        self.repo = EmployeeRepository("https://dummyapi.com/employees")

    @patch("employee_repository.requests.get")
    def test_get_employees_success_sorted(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {"id": 3, "name": "Alice", "position": "Developer"},
            {"id": 1, "name": "Bob", "position": "Manager"},
            {"id": 2, "name": "Charlie", "position": "Designer"},
        ]
        mock_get.return_value = mock_response

        employees = self.repo.get_employees()

        expected_names = ["Bob", "Charlie", "Alice"]
        actual_names = [emp["name"] for emp in employees]
        self.assertEqual(actual_names, expected_names)
        self.assertEqual([e["id"] for e in employees], [1, 2, 3])

    @patch("employee_repository.requests.get")
    def test_employees_sorted_by_id(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 200
        mock_response.json.return_value = [
            {"id": 5, "name": "Zara", "position": "Engineer"},
            {"id": 2, "name": "Ali", "position": "Designer"},
            {"id": 4, "name": "Omar", "position": "Analyst"},
        ]
        mock_get.return_value = mock_response

        employees = self.repo.get_employees()
        sorted_ids = [emp["id"] for emp in employees]
        self.assertEqual(sorted_ids, [2, 4, 5])

    @patch("employee_repository.requests.get")
    def test_get_employees_error(self, mock_get):
        mock_response = MagicMock()
        mock_response.status_code = 500
        mock_get.return_value = mock_response

        with self.assertRaises(Exception) as context:
            self.repo.get_employees()

        self.assertIn("Failed to retrieve employees", str(context.exception))

if __name__ == "__main__":
    unittest.main()
