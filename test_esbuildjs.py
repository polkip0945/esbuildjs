# test_esbuildjs.py
"""
Tests for esbuildjs module.
"""

import unittest
from esbuildjs import esbuildjs

class Testesbuildjs(unittest.TestCase):
    """Test cases for esbuildjs class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = esbuildjs()
        self.assertIsInstance(instance, esbuildjs)
        
    def test_run_method(self):
        """Test the run method."""
        instance = esbuildjs()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
