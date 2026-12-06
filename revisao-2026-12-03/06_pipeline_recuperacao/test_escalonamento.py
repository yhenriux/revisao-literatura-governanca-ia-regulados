import datetime as dt,json,tempfile,unittest
from pathlib import Path
from escalonamento import LEVELS,Scale,distribute,next_test_level,sustained_denial
from watchdog import check
def r(n,h=None,d=None):return dict(id=str(n),host=h or 'host'+str(n),doc=d or 'doc'+str(n))
class Tests(unittest.TestCase):
    def test_unique_lease_at_all_levels(self):
        roles=[r(1),r(2,'host1'),r(3,d='doc1')]+[r(i) for i in range(4,90)]
        for cap in LEVELS:
            a=[r(1)]
            got=a+distribute(roles,a,cap)
            self.assertEqual(len(got),cap)
            for key in ('id','host','doc'):self.assertEqual(len(got),len({v[key] for v in got}))
    def test_dont_invent_best_in_source_bottleneck(self):
        s=Scale(seconds=10,started=0)
        for i,c in enumerate(LEVELS):
            for n in range(12):s.observe(1,2,2,2);s.completed(1,True,False,1)
            self.assertEqual(s.decide(11*(i+1))['teto'],c)
        self.assertEqual(s.chosen,8)
        self.assertFalse(s.results[-1]['comparavel'])
    def test_measured_yield_wins_not_max_number(self):
        s=Scale(seconds=10,started=0)
        for i,c in enumerate(LEVELS):
            for n in range(12):s.observe(1,40,40,c);s.completed(1,n<(5,9,6)[i],False,1)
            s.decide(11*(i+1))
        self.assertEqual(s.chosen,16)
    def test_rebenchmark_when_next_tier_can_run(self):
        self.assertEqual(next_test_level(8),16)
        self.assertEqual(next_test_level(16),32)
        self.assertIsNone(next_test_level(32))
        self.assertIsNone(next_test_level(8,8))
        self.assertIsNone(next_test_level(None))
    def test_pause_only_after_repeated_distinct_denials(self):
        self.assertTrue(sustained_denial([('a','403'),('b',401),('c','403')]))
        self.assertFalse(sustained_denial([('a','403'),('a',401),('c','403')]))
        self.assertFalse(sustained_denial([('a','403'),('b',200),('c','403')]))
        self.assertFalse(sustained_denial([('a','403'),('b',401)]))
    def test_watchdog_checks_ownership_and_age(self):
        with tempfile.TemporaryDirectory() as d:
            f=Path(d)/'heartbeat'; at=dt.datetime.fromtimestamp(50,dt.timezone.utc).isoformat()
            f.write_text(json.dumps({'pid':210,'utc':at}))
            self.assertFalse(check(f,210,100,0,60))
            self.assertTrue(check(f,210,120,0,60))
            self.assertTrue(check(f,211,100,0,60))
if __name__=='__main__':unittest.main()
