import unittest
from validate import validate


def model(*positions):
    return {'blocks': [dict(zip(('x','y','z'), p)) for p in positions]}


class TestValidation(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(validate(model((0,0,0),(0,1,0),(1,1,0))), [])
    def test_duplicate(self):
        self.assertIn('duplicate', validate(model((0,0,0),(0,0,0)))[0])
    def test_below_ground(self):
        self.assertIn('below ground', validate(model((0,-1,0)))[0])
    def test_floating(self):
        self.assertIn('path to ground', validate(model((0,0,0),(0,2,0)))[0])
    def test_diagonal_not_connected(self):
        self.assertTrue(validate(model((0,0,0),(1,1,0))))
    def test_bad_schema(self):
        self.assertTrue(validate({'blocks':[{'x':True,'y':0,'z':0}]}))
    def test_empty(self):
        self.assertEqual(validate(model()), [])
