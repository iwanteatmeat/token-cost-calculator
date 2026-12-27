import unittest

from token_cost import estimate_cost


class TestEstimateCost(unittest.TestCase):
    """测试词元费用计算 / Tests for token cost estimation."""

    def test_medium_task_cost(self):
        """中活：5000 输入 + 2000 输出，单次花费 $0.12。"""
        result = estimate_cost(5000, 2000)

        self.assertAlmostEqual(result["cost_per_run"], 0.12, places=8)

    def test_medium_task_affordable_runs(self):
        """中活：余额 $100 可以完整运行 833 次。"""
        result = estimate_cost(5000, 2000, balance=100.0)

        self.assertEqual(result["affordable_runs"], 833)

    def test_medium_task_daily_cost(self):
        """中活：每天运行 20 次，花费 $2.40。"""
        result = estimate_cost(5000, 2000, runs_per_day=20)

        self.assertAlmostEqual(result["daily_cost"], 2.40, places=8)

    def test_zero_tokens(self):
        """零词元：费用为零，且不会发生除零错误。"""
        result = estimate_cost(0, 0)

        self.assertEqual(result["cost_per_run"], 0.0)
        self.assertEqual(result["daily_cost"], 0.0)
        self.assertEqual(result["affordable_runs"], float("inf"))

    def test_zero_input_tokens(self):
        """仅计算输出词元费用。"""
        result = estimate_cost(0, 2000)

        self.assertAlmostEqual(result["cost_per_run"], 0.08, places=8)

    def test_zero_output_tokens(self):
        """仅计算输入词元费用。"""
        result = estimate_cost(5000, 0)

        self.assertAlmostEqual(result["cost_per_run"], 0.04, places=8)

    def test_custom_prices(self):
        """自定义牌价：输入 $10/M，输出 $25/M。"""
        result = estimate_cost(
            input_tokens=5000,
            output_tokens=2000,
            input_price=10.0,
            output_price=25.0,
            balance=100.0,
            runs_per_day=10,
        )

        self.assertAlmostEqual(result["cost_per_run"], 0.10, places=8)
        self.assertEqual(result["affordable_runs"], 1000)
        self.assertAlmostEqual(result["daily_cost"], 1.00, places=8)

    def test_custom_balance(self):
        """自定义余额：$10 可以运行 83 次中活。"""
        result = estimate_cost(5000, 2000, balance=10.0)

        self.assertEqual(result["affordable_runs"], 83)

    def test_zero_balance(self):
        """余额为零时无法运行付费任务。"""
        result = estimate_cost(5000, 2000, balance=0.0)

        self.assertEqual(result["affordable_runs"], 0)

    def test_zero_runs_per_day(self):
        """每天运行零次时，每日费用为零。"""
        result = estimate_cost(5000, 2000, runs_per_day=0)

        self.assertEqual(result["daily_cost"], 0.0)
        self.assertAlmostEqual(result["cost_per_run"], 0.12, places=8)

    def test_zero_prices(self):
        """免费牌价下，非零词元也不产生费用。"""
        result = estimate_cost(
            5000,
            2000,
            input_price=0.0,
            output_price=0.0,
        )

        self.assertEqual(result["cost_per_run"], 0.0)
        self.assertEqual(result["daily_cost"], 0.0)
        self.assertEqual(result["affordable_runs"], float("inf"))

    def test_preset_costs(self):
        """验证轻活、中活、重活三档预置费用。"""
        presets = [
            ("light", 1000, 500, 0.028),
            ("medium", 5000, 2000, 0.12),
            ("heavy", 20000, 8000, 0.48),
        ]

        for name, input_tokens, output_tokens, expected in presets:
            with self.subTest(preset=name):
                result = estimate_cost(input_tokens, output_tokens)
                self.assertAlmostEqual(
                    result["cost_per_run"],
                    expected,
                    places=8,
                )


if __name__ == "__main__":
    unittest.main()

