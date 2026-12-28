import unittest
from packages import current_uttaf


class ManifestTests(unittest.TestCase):
    def test_transition(self):
        for tag, current in [('2.17.1', False), ('2.18.0', True), ('2.19.1', True), ('3.0.0', True)]:
            name = f'UnderTheSand_BaronsUnderTheTweaksAndFixes_v{tag}_26_P.pak'
            self.assertEqual(current_uttaf('uttaf', name), current)
            self.assertFalse(current_uttaf('utswagon', name))
