import math
import unittest
from power_model import delivered_energy,target_capacity,required_input,recharge_mean_kw,margin,phase_gate

class TestModel(unittest.TestCase):
    def test_survival_baseline_and_target(self):
        self.assertAlmostEqual(required_input(37.463,.313),119.6900958466)
        self.assertAlmostEqual(required_input(37.463,.40),93.6575)
        self.assertAlmostEqual(target_capacity(37.463,.20,.8)[0],44.9556)
        self.assertAlmostEqual(target_capacity(37.463,.20,.8)[1],56.1945)
        self.assertAlmostEqual(margin(40,37.463),.06772015055)
    def test_emergency_distinct_full_load(self):
        self.assertAlmostEqual(delivered_energy(1.4,336),470.4)
        self.assertAlmostEqual(delivered_energy(1.4,336,10,5,1),471.1166666667)
        self.assertAlmostEqual(target_capacity(delivered_energy(1.4,336,10,5,1),.2,.8)[0],565.34)
        self.assertAlmostEqual(target_capacity(delivered_energy(1.4,336,10,5,1),.2,.8)[1],706.675)
    def test_recharge_monotonicity(self):
        self.assertGreater(required_input(37.463,.313),required_input(37.463,.35))
        self.assertGreater(required_input(37.463,.40),required_input(37.463,.45))
        self.assertAlmostEqual(recharge_mean_kw(37.463,.4,240),.3902395833)
    def test_no_credit_for_unknown(self):
        self.assertTrue(phase_gate(None,37.463,.2,True,True).startswith('HOLD'))
        self.assertTrue(phase_gate(40,37.463,.2,True,True).startswith('HOLD'))
        self.assertTrue(phase_gate(50,37.463,.2,False,True).startswith('HOLD'))
        self.assertTrue(phase_gate(50,37.463,.2,True,False).startswith('HOLD'))
        self.assertTrue(phase_gate(50,37.463,.2,True,True).startswith('SCREEN PASS'))
        with self.assertRaises(ValueError): phase_gate(math.nan,37.463,.2,True,True)
    def test_invalid_inputs(self):
        for fn,args in [(required_input,(1,0)),(required_input,(1,1.1)),(required_input,(math.nan,.4)),(recharge_mean_kw,(1,.4,0)),(delivered_energy,(1.4,1,10,61,1)),(delivered_energy,(1.4,10,1,5,1)),(delivered_energy,(1.4,336,10,5,1.5)),(target_capacity,(1,.2,0))]:
            with self.assertRaises(ValueError): fn(*args)

if __name__=='__main__': unittest.main()
