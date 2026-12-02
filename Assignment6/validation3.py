"""
HOW TO run this test:

From the command line:
    execute
    $ python -m unittest -v validation3.py

    You may need to execute python3 (or python3.exe on Windows)

From PyCharm:
    1) under menu item "Run" select "Run" to run validation3 once
    2) under menu item "Run" select "Edit configuration"
    3) in the "Parameters" field, enter -v
    4) run again in PyCharm
"""

import os
import unittest
import numpy as np

from plateelement import PlateElement


class TestPlateElement(unittest.TestCase):

    def setUp(self):
        csv_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'examples.csv')
        self.tests = []
        with open(csv_path, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                vals = [float(x) for x in line.split(',')]
                self.tests.append({
                    'X1': np.array(vals[0:2]),
                    'X2': np.array(vals[2:4]),
                    'X3': np.array(vals[4:6]),
                    'params': {'E': vals[6], 'nu': vals[7]},
                    'U1': np.array(vals[8:10]),
                    'U2': np.array(vals[10:12]),
                    'U3': np.array(vals[12:14]),
                    'F1': np.array(vals[14:16]),
                    'F2': np.array(vals[16:18]),
                    'F3': np.array(vals[18:20]),
                })

    def test_F1(self):
        for case in self.tests:
            el = PlateElement(case['X1'], case['X2'], case['X3'], case['params'])
            el.setDisp(case['U1'], case['U2'], case['U3'])
            F1 = el.getF1()
            self.assertAlmostEqual(F1[0], case['F1'][0])
            self.assertAlmostEqual(F1[1], case['F1'][1])
            el.setDisp()
            self.assertAlmostEqual(el.getF1()[0], 0.0)
            self.assertAlmostEqual(el.getF1()[1], 0.0)

    def test_F2(self):
        for case in self.tests:
            el = PlateElement(case['X1'], case['X2'], case['X3'], case['params'])
            el.setDisp(case['U1'], case['U2'], case['U3'])
            F2 = el.getF2()
            self.assertAlmostEqual(F2[0], case['F2'][0])
            self.assertAlmostEqual(F2[1], case['F2'][1])
            el.setDisp()
            self.assertAlmostEqual(el.getF2()[0], 0.0)
            self.assertAlmostEqual(el.getF2()[1], 0.0)

    def test_F3(self):
        for case in self.tests:
            el = PlateElement(case['X1'], case['X2'], case['X3'], case['params'])
            el.setDisp(case['U1'], case['U2'], case['U3'])
            F3 = el.getF3()
            self.assertAlmostEqual(F3[0], case['F3'][0])
            self.assertAlmostEqual(F3[1], case['F3'][1])
            el.setDisp()
            self.assertAlmostEqual(el.getF3()[0], 0.0)
            self.assertAlmostEqual(el.getF3()[1], 0.0)


if __name__ == '__main__':
    unittest.main()
