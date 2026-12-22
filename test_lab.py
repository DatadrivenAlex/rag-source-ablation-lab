import unittest

from lab import *


class LabTests(unittest.TestCase):
    def test_cases(self):
        def case(name, check):
            with self.subTest(name=name):
                self.assertTrue(check())

        def error(kind, operation):
            with self.subTest(operation=operation.__code__.co_firstlineno):
                with self.assertRaises(kind):
                    operation()

        case('coverage', lambda: ablation(['a','b'], {'x':['a','b'], 'y':['a']}) == {'coverage':1, 'without_source':{'x':{'coverage':.5,'lost_claims':['b']}, 'y':{'coverage':1,'lost_claims':[]}}})
        case('duplicates', lambda: ablation(['a'], {'x':['a','a','other']})['without_source']['x']['lost_claims'] == ['a'])
        case('no evidence', lambda: ablation(['a'], {}) == {'coverage':0,'without_source':{}})
        error(ValueError, lambda: ablation([], {}))
