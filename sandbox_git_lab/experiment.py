"""Day 1 Git 存档与时光倒流演练脚本：单摆周期计算器。"""

import math


def pendulum_period(length_m: float, g: float = 9.80665) -> float:
    """根据单摆小角近似公式 T = 2 * pi * sqrt(L / g) 计算周期（秒）。"""
    if length_m <= 0:
        raise ValueError("摆长 length_m 必须大于 0")
    return 2 * math.pi * math.sqrt(length_m / g)


if __name__ == "__main__":
    for length in [0.25, 0.5, 1.0]:
        period = pendulum_period(length)
        print(f"摆长 L = {length:.2f} m -> 理论周期 T = {period:.4f} s")
