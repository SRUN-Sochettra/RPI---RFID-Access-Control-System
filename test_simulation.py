# test_simulation.py
"""
Unit tests for the RFID Access Control System logic.
Run this on a standard Python environment (not necessarily Pico).
"""
import unittest
import sys
from unittest.mock import MagicMock

# Mock hardware dependencies for testing
sys.modules['machine'] = MagicMock()
sys.modules['mfrc522'] = MagicMock()
sys.modules['ssd1306'] = MagicMock()
sys.modules['utime'] = MagicMock()

import config
import main

class TestAccessControl(unittest.TestCase):
    
    def test_authorization_success(self):
        # Using Srun Sochettra's credentials
        uid = [45, 251, 17, 7]
        name = "Srun Sochettra"
        self.assertTrue(main.is_authorized(uid, name))
        
    def test_authorization_failure_wrong_name(self):
        uid = [45, 251, 17, 7]
        name = "Hacker"
        self.assertFalse(main.is_authorized(uid, name))
        
    def test_authorization_failure_wrong_uid(self):
        uid = [99, 99, 99, 99]
        name = "Srun Sochettra"
        self.assertFalse(main.is_authorized(uid, name))

if __name__ == '__main__':
    unittest.main()
