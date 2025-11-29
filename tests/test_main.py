import unittest
from unittest.mock import patch
from src import main

class TestCargaIssues(unittest.TestCase):
    @patch('src.main.crear_issue_github')
    def test_cargar_issues_desde_excel(self, mock_crear_issue):
        # Simula la creación de issues sin llamar a la API real
        mock_crear_issue.return_value = (201, {'number': 1})
        issues = [
            {'title': 'Test Issue 1', 'body': 'Descripción 1'},
            {'title': 'Test Issue 2', 'body': 'Descripción 2'}
        ]
        with patch('src.main.cargar_issues_desde_excel', return_value=issues):
            main.main()
        self.assertTrue(mock_crear_issue.called)

if __name__ == '__main__':
    unittest.main()
