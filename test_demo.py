import unittest
from demo import Case, Resource, State, evaluate, record_delivery
class TestAid(unittest.TestCase):
    def test_no_consent(self):
        self.assertEqual(evaluate(Case("fiction","food",False),Resource("food",True,True)),State.POSSIBLE)
    def test_eligibility(self):
        self.assertEqual(evaluate(Case("fiction","food",True),Resource("food",True,False)),State.REVIEW)
    def test_unrelated(self):
        self.assertIsNone(evaluate(Case("fiction","food",True),Resource("transport",True,True)))
    def test_verified(self):
        self.assertEqual(evaluate(Case("fiction","food",True),Resource("food",True,True)),State.VERIFIED)
    def test_promises_not_delivery(self):
        with self.assertRaises(ValueError):record_delivery(State.VERIFIED,"promise",False)
    def test_delivery_evidence(self):
        self.assertEqual(record_delivery(State.VERIFIED,"synthetic-receipt",True),State.DELIVERED)
if __name__=="__main__": unittest.main()
