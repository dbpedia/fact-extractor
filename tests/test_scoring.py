import unittest

from lib.scoring import compute_score


def sentence(*fes):
    return {'FEs': [{'type': t, 'score': s} for t, s in fes]}


class WeightedMeanTest(unittest.TestCase):

    def test_extra_fe_contributes_its_own_score(self):
        score = compute_score(sentence(('core', 0.8), ('extra', 0.1)),
                              'weighted-mean', 2)
        self.assertAlmostEqual(score, (0.8 * 2 + 0.1) / 3)

    def test_only_extra_fes(self):
        score = compute_score(sentence(('extra', 0.2), ('extra', 0.4)),
                              'weighted-mean', 2)
        self.assertAlmostEqual(score, 0.3)

    def test_only_core_fes(self):
        score = compute_score(sentence(('core', 0.2), ('core', 0.4)),
                              'weighted-mean', 2)
        self.assertAlmostEqual(score, 0.3)


if __name__ == '__main__':
    unittest.main()
