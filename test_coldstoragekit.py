# test_coldstoragekit.py
"""
Tests for ColdStorageKit module.
"""

import unittest
from coldstoragekit import ColdStorageKit

class TestColdStorageKit(unittest.TestCase):
    """Test cases for ColdStorageKit class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ColdStorageKit()
        self.assertIsInstance(instance, ColdStorageKit)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ColdStorageKit()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
