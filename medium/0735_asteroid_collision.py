"""735. Asteroid Collision — Medium.

https://leetcode.com/problems/asteroid-collision/
Constraints: 2 <= n <= 10,000; each size is nonzero and lies in [-1000, 1000].
Positive asteroids travel right, negative ones left, all at the same speed.
"""

from itertools import product
from random import Random


def asteroid_collision_straightforward(asteroids: list[int]) -> list[int]:
    """Restart a scan after each collision: O(n^2) time, O(n) space."""
    remaining = asteroids.copy()
    while True:
        collision_found = False
        for index in range(len(remaining) - 1):
            left, right = remaining[index:index + 2]
            if left > 0 and right < 0:
                collision_found = True
                if left < -right:
                    del remaining[index]
                elif left > -right:
                    del remaining[index + 1]
                else:
                    del remaining[index:index + 2]
                # Deletion may expose a new pair on either side.
                break
        if not collision_found:
            return remaining


def asteroid_collision_optimal(asteroids: list[int]) -> list[int]:
    """Maintain the settled prefix: O(n) time and O(n) extra space."""
    survivors: list[int] = []
    for asteroid in asteroids:
        alive = True
        # Only a right-moving predecessor and a left-moving arrival can meet.
        while alive and asteroid < 0 and survivors and survivors[-1] > 0:
            if survivors[-1] < -asteroid:
                survivors.pop()
                # The incoming asteroid may now hit another predecessor.
            elif survivors[-1] == -asteroid:
                survivors.pop()
                alive = False
            else:
                alive = False
        if alive:
            survivors.append(asteroid)
    # Each asteroid enters and leaves the stack at most once.
    return survivors


class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        return asteroid_collision_optimal(asteroids)


def main() -> None:
    examples = [
        ([5, 10, -5], [5, 10]), ([8, -8], []), ([10, 2, -5], [10]),
        ([3, 5, -6, 2, -1, 4], [-6, 2, 4]), ([-2, -1, 1, 2], [-2, -1, 1, 2]),
        ([1, 2, 3, -10], [-10]), ([1000, -1000], []), ([-1, 1], [-1, 1]),
    ]
    for asteroids, expected in examples:
        assert asteroid_collision_straightforward(asteroids) == expected
        assert asteroid_collision_optimal(asteroids) == expected
        assert Solution().asteroidCollision(asteroids) == expected

    def oracle(asteroids: list[int]) -> list[int]:
        # Resolve all currently adjacent approaching pairs simultaneously.
        # Such pairs cannot overlap; repeat rounds until the system is stable.
        current = asteroids.copy()
        while True:
            destroyed = set()
            for i in range(len(current) - 1):
                if current[i] > 0 > current[i + 1]:
                    if current[i] <= -current[i + 1]:
                        destroyed.add(i)
                    if current[i] >= -current[i + 1]:
                        destroyed.add(i + 1)
            if not destroyed:
                return current
            current = [value for i, value in enumerate(current) if i not in destroyed]

    def check(asteroids: list[int]) -> None:
        original = asteroids.copy()
        expected = oracle(asteroids)
        assert asteroid_collision_straightforward(asteroids) == expected, asteroids
        assert asteroid_collision_optimal(asteroids) == expected, asteroids
        assert asteroids == original

    count = 0
    for size in range(2, 8):
        for values in product((-2, -1, 1, 2), repeat=size):
            check(list(values))
            count += 1
    rng = Random(735)
    for _ in range(200):
        check([rng.choice((-1, 1)) * rng.randint(1, 1000)
               for _ in range(rng.randint(2, 60))])
    assert asteroid_collision_optimal([1] * 9999 + [-1000]) == [-1000]
    assert asteroid_collision_optimal([1000] * 5000 + [-1000] * 5000) == []
    assert asteroid_collision_optimal([-1] * 5000 + [1] * 5000) == [-1] * 5000 + [1] * 5000
    print(f'735: examples, {count} exhaustive arrays, 200 random arrays, and bounds passed')


if __name__ == '__main__':
    main()
