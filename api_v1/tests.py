from django.test import TestCase
from unittest.mock import patch

class UnifiedApiTest(TestCase):
    
    @patch('api_v1.services.requests.get')
    def test_successful_integration(self, mock_get):
        
        mock_get.side_effect = [
            # Mock Country API Response
            type('Mock', (object,), {
                "status_code": 200, 
                "json": lambda: [{"name": {"common": "Philippines"}, "capital": ["Manila"], "population": 115000000}]
            }),
            # Mock Weather API Response
            type('Mock', (object,), {
                "status_code": 200, 
                "json": lambda: {"main": {"temp": 30, "humidity": 70}, "weather": [{"description": "sunny"}]}
            })
        ]
        
        # Call actual endpoint
        response = self.client.get('/api/v1/country-weather-summary/?location=Philippines')
        
        # Assertions: Checking if the data is correct
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['location'], 'Manila')
        self.assertEqual(response.json()['country'], 'Philippines')
        self.assertIn('temperature_celsius', response.json())
        print("\n✅ Test Passed: Data integrated and transformed correctly!")