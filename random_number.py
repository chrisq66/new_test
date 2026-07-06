#!/usr/bin/env python3
"""随机数生成程序

用法:
    python random_number.py                # 生成 1 个 1~100 的随机整数
    python random_number.py -n 5           # 生成 5 个随机整数
    python random_number.py --min 1 --max 6   # 模拟掷骰子
    python random_number.py --float        # 生成 0~1 之间的随机小数
"""

import argparse
import random


def main():
    parser = argparse.ArgumentParser(description="随机数生成器")
    parser.add_argument("-n", "--count", type=int, default=1, help="生成随机数的个数 (默认: 1)")
    parser.add_argument("--min", type=int, default=1, help="最小值 (默认: 1)")
    parser.add_argument("--max", type=int, default=100, help="最大值 (默认: 100)")
    parser.add_argument("--float", dest="use_float", action="store_true",
                        help="生成 0~1 之间的随机小数，而不是整数")
    args = parser.parse_args()

    if args.count < 1:
        parser.error("个数必须大于等于 1")
    if not args.use_float and args.min > args.max:
        parser.error(f"最小值 ({args.min}) 不能大于最大值 ({args.max})")

    for _ in range(args.count):
        if args.use_float:
            print(random.random())
        else:
            print(random.randint(args.min, args.max))


if __name__ == "__main__":
    main()
