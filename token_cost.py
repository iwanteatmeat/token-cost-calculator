#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: MIT

"""Token 成本估算工具，价格单位为美元/百万 Tokens。"""

import argparse
import math
from decimal import Decimal
from fractions import Fraction


PRESETS = {
    "small": (1000, 1000),
    "medium": (5000, 2000),
    "large": (50000, 10000),
}

TOKENS_PER_MILLION = 1_000_000


def estimate_cost(
    input_tokens,
    output_tokens,
    input_price=8.0,
    output_price=40.0,
    balance=100.0,
    runs_per_day=20,
):
    """
    估算单次调用成本、余额可用次数和预计可用天数。

    参数：
        input_tokens: 单次输入 Token 数量。
        output_tokens: 单次输出 Token 数量。
        input_price: 每百万输入 Tokens 的价格（美元）。
        output_price: 每百万输出 Tokens 的价格（美元）。
        balance: 当前余额（美元）。
        runs_per_day: 每天调用次数。

    返回：
        {
            "cost_usd": 单次调用成本（美元），
            "remaining_runs": 剩余可调用次数（向下取整），
            "days_left": 预计剩余可用天数，
        }

    单次成本为零时，剩余次数和天数均为 math.inf。
    """
    for name, value in (
        ("input_tokens", input_tokens),
        ("output_tokens", output_tokens),
        ("runs_per_day", runs_per_day),
    ):
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError(f"{name} 必须是整数")

    if input_tokens < 0 or output_tokens < 0:
        raise ValueError("Token 数量不能为负数")

    if runs_per_day < 0:
        raise ValueError("每天调用次数不能为负数")

    amounts = {}
    for name, value in (
        ("input_price", input_price),
        ("output_price", output_price),
        ("balance", balance),
    ):
        try:
            amount = Decimal(str(value))
        except (ArithmeticError, ValueError, TypeError):
            raise ValueError(f"{name} 必须是有效数字") from None

        if not amount.is_finite() or amount < 0:
            raise ValueError(f"{name} 必须是非负有限数字")

        amounts[name] = Fraction(amount)

    # 使用精确分数计算，避免浮点误差导致剩余次数少算。
    cost = (
        input_tokens * amounts["input_price"]
        + output_tokens * amounts["output_price"]
    ) / TOKENS_PER_MILLION

    if cost == 0:
        remaining_runs = math.inf
        days_left = math.inf
    else:
        remaining_runs = amounts["balance"] // cost
        days_left = remaining_runs / runs_per_day if runs_per_day else math.inf

    return {
        "cost_usd": float(cost),
        "cost_per_run": float(cost),
        "daily_cost": float(cost) * runs_per_day,
        "remaining_runs": remaining_runs,
        "affordable_runs": remaining_runs,
        "days_left": days_left,
    }


def non_negative_int(value):
    """解析非负整数。"""
    try:
        number = int(value)
    except ValueError:
        raise argparse.ArgumentTypeError("请输入有效整数") from None

    if number < 0:
        raise argparse.ArgumentTypeError("数值不能为负数")

    return number


def positive_int(value):
    """解析正整数。"""
    number = non_negative_int(value)

    if number == 0:
        raise argparse.ArgumentTypeError("数值必须大于 0")

    return number


def non_negative_decimal(value):
    """解析非负有限小数。"""
    try:
        number = Decimal(value)
    except (ArithmeticError, ValueError):
        raise argparse.ArgumentTypeError("请输入有效数字") from None

    if not number.is_finite() or number < 0:
        raise argparse.ArgumentTypeError("请输入非负有限数字")

    return number


def build_parser():
    """创建命令行参数解析器。"""
    parser = argparse.ArgumentParser(
        description="Token 成本估算工具（价格单位：美元/百万 Tokens）",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""\
预设配置：
  small       输入 1,000     输出 1,000
  medium      输入 5,000     输出 2,000
  large       输入 50,000    输出 10,000

使用示例：
  python token_cost.py --preset small
  python token_cost.py --preset medium --balance 200
  python token_cost.py --input 5000 --output 2000
  python token_cost.py --input 10000 --output 3000 --runs-per-day 50
  python token_cost.py --preset large --input-price 8 --output-price 40

说明：
  未指定预设时，默认使用 small。
  显式指定的 --input 和 --output 优先于预设配置。
""",
    )

    parser.add_argument(
        "--input",
        dest="input_tokens",
        type=non_negative_int,
        metavar="TOKENS",
        help="单次输入 Token 数量",
    )
    parser.add_argument(
        "--output",
        dest="output_tokens",
        type=non_negative_int,
        metavar="TOKENS",
        help="单次输出 Token 数量",
    )
    parser.add_argument(
        "--input-price",
        type=non_negative_decimal,
        default=Decimal("8.0"),
        metavar="USD",
        help="每百万输入 Tokens 的价格（默认：8.0）",
    )
    parser.add_argument(
        "--output-price",
        type=non_negative_decimal,
        default=Decimal("40.0"),
        metavar="USD",
        help="每百万输出 Tokens 的价格（默认：40.0）",
    )
    parser.add_argument(
        "--balance",
        type=non_negative_decimal,
        default=Decimal("100.0"),
        metavar="USD",
        help="当前美元余额（默认：100.0）",
    )
    parser.add_argument(
        "--runs-per-day",
        type=positive_int,
        default=20,
        metavar="N",
        help="每天调用次数（默认：20）",
    )
    parser.add_argument(
        "--preset",
        choices=tuple(PRESETS),
        default="small",
        help="Token 用量预设（默认：small）",
    )

    return parser


def main():
    """命令行入口。"""
    parser = build_parser()
    args = parser.parse_args()

    preset_input, preset_output = PRESETS[args.preset]

    input_tokens = (
        args.input_tokens if args.input_tokens is not None else preset_input
    )
    output_tokens = (
        args.output_tokens if args.output_tokens is not None else preset_output
    )

    try:
        result = estimate_cost(
            input_tokens=input_tokens,
            output_tokens=output_tokens,
            input_price=args.input_price,
            output_price=args.output_price,
            balance=args.balance,
            runs_per_day=args.runs_per_day,
        )
    except ValueError as exc:
        parser.error(str(exc))

    cost_usd = result["cost_usd"]
    remaining_runs = result["remaining_runs"]
    days_left = result["days_left"]

    print("=" * 48)
    print("              Token 成本估算工具")
    print("=" * 48)
    print(f"  输入 Tokens     : {input_tokens:,}")
    print(f"  输出 Tokens     : {output_tokens:,}")
    print(f"  输入单价        : ${args.input_price:,.2f} / 百万 Tokens")
    print(f"  输出单价        : ${args.output_price:,.2f} / 百万 Tokens")
    print(f"  当前余额        : ${args.balance:,.2f}")
    print(f"  每天调用次数    : {args.runs_per_day:,} 次")
    print("-" * 48)
    print(f"  单次调用成本    : ${cost_usd:,.6f}")
    print(f"  每日预计成本    : ${cost_usd * args.runs_per_day:,.6f}")
    print(f"  每月预计成本    : ${cost_usd * args.runs_per_day * 30:,.2f}（30 天）")

    if remaining_runs == math.inf:
        print("  剩余可调用次数  : 无限")
        print("  预计可用天数    : 无限")
    else:
        print(f"  剩余可调用次数  : {remaining_runs:,} 次")
        print(f"  预计可用天数    : {days_left:,.2f} 天")

    print("=" * 48)

    if remaining_runs == 0:
        print("提示：当前余额不足以完成一次调用。")
    elif remaining_runs == math.inf:
        print("提示：当前配置下单次调用成本为零。")


if __name__ == "__main__":
    main()
