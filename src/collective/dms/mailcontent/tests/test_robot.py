"""Robot suites of tests/robot, run with the layer of their file name."""

from collective.dms.mailcontent.testing import ACCEPTANCE
from plone.app.testing import ROBOT_TEST_LEVEL
from plone.testing import layered

import os
import robotsuite
import unittest

# suites needing an optional integration layer, e.g. {'test_facetednav.robot': ADDONS_ACCEPTANCE}
SUITE_LAYERS = {}


def test_suite():
    suite = unittest.TestSuite()
    robot_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "robot")
    for name in sorted(os.listdir(robot_dir)):
        if name.startswith("test_") and name.endswith(".robot"):
            robot_suite = robotsuite.RobotTestSuite(os.path.join("robot", name))
            # not run by a plain bin/test: bin/test --all -t robot
            robot_suite.level = ROBOT_TEST_LEVEL
            suite.addTests(
                [layered(robot_suite, layer=SUITE_LAYERS.get(name, ACCEPTANCE))]
            )
    return suite
