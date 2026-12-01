import unittest

from compare_present_trace import GENERATED, confirmations, summary


class PresentTraceTest(unittest.TestCase):
    def test_report_uses_actual_time_deduplicates_and_orders(self):
        native = "[dm] [vk] present trace shown id=1 desired=25 actual=100 poll=140"
        generated = f"[dm] [vk] present trace shown id={GENERATED + 1} desired=120 actual=105 poll=140"
        self.assertEqual(confirmations([generated, native, native]), [(100, False), (105, True)])

    def test_mixed_sessions_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "one gameplay session"):
            confirmations(["present trace shown id=1 desired=0 actual=1",
                           "present trace shown id=1 desired=0 actual=2"])

    def test_low_fps_requires_enough_intervals(self):
        self.assertEqual(summary([0, 10_000_000, 20_000_000]), (100, 10, 10, 10, None, None))
        self.assertEqual(summary([i * 20_000_000 for i in range(1001)]), (50, 20, 20, 20, 50, 50))

    def test_slowest_samples_are_mean_frame_time_then_inverted(self):
        times = [i * 10_000_000 for i in range(999)]
        self.assertAlmostEqual(summary([*times, times[-1] + 100_000_000, times[-1] + 150_000_000])[-2],
                               1000 / 23)
