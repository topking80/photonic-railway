import unittest
from study import cycle,BAT,RFC,S1
class Study(unittest.TestCase):
    def test_balance(self):
        for h in [0,.25,.5]:
            for b in [.25,.5,.75,1]:
                r,t=cycle('test',h,b)
                self.assertAlmostEqual(sum(r[k] for k in ['battery_out','rfc_out','heat_credit','unmet_night']),S1)
                self.assertTrue(all(-1e-7<=p['battery']<=BAT+1e-7 and -1e-7<=p['cell']<=RFC+1e-7 for p in t))
    def test_reference(self):
        r,t=cycle('test')
        self.assertEqual(r['screen'],'BALANCED')
        self.assertEqual(len(t),1126)
        self.assertAlmostEqual(r['recharge_input'],126.606378,5)
    def test_offline(self):
        r,_=cycle('test',store=0,budget=1)
        self.assertAlmostEqual(r['unmet_night'],S1-BAT)
        self.assertEqual(r['heat_credit'],0)
    def test_efficiency(self):
        a,_=cycle('a')
        b,_=cycle('b',rte=.370)
        self.assertLess(b['recharge_input'],a['recharge_input'])
        self.assertEqual(a['rfc_out'],b['rfc_out'])
    def test_recovery(self):
        self.assertEqual(cycle('a',heat=0)[0]['screen'],'SHORT')
        self.assertEqual(cycle('a',heat=0,budget=1)[0]['screen'],'BALANCED')
    def test_solar(self):
        r,_=cycle('a',solar=.5)
        self.assertAlmostEqual(r['day_load_gap'],210)
        self.assertAlmostEqual(r['recharge_input_gap'],r['recharge_input'])

class Reserve(unittest.TestCase):
    def test_balanced_draw(self):
        from reserve import plan
        self.assertEqual(plan("normal")["action"],"ROUTINE")
        for heat in [0,.25]:
            r=plan('test',heat)
            self.assertAlmostEqual(r['battery_out']/BAT,r['rfc_out']/RFC)
            self.assertAlmostEqual(r['unmet_night'],0)
    def test_exhaustion(self):
        from reserve import plan
        r=plan('test',0,aux=3)
        self.assertEqual(r['action'],'SHORT')
        self.assertAlmostEqual(r['unmet_night'],S1+3*.3544-BAT-RFC)
