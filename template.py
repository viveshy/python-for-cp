"""Contest template: copy this file to start every problem.

Problems whose first line is t (the number of test cases) use it as it is.
For a problem with a single test, replace the body of main() with print(solve()).
"""
import sys

input = sys.stdin.readline  # much faster than the built-in input()


def solve():
    n = int(input())  # read even when unused, to move past its line
    a = list(map(int, input().split()))
    return sum(a)  # replace with the real answer


def main():
    t = int(input())
    out = []
    for _ in range(t):
        out.append(str(solve()))
    print('\n'.join(out))


main()
