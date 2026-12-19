import unittest
from run import score
class ScoreTests(unittest.TestCase):
    def test_hits(self):
        self.assertEqual(score({"checks":["OK","missing"]},"ok"),{"OK":True,"missing":False})
if __name__=="__main__": unittest.main()
