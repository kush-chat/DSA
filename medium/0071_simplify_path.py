"""71. Simplify Path — Medium.

https://leetcode.com/problems/simplify-path/
Constraints: absolute Unix path, length 1..3000; letters, digits, '.', '/', '_'.
Only complete components '.' and '..' are special; '...' is an ordinary name.
"""

from itertools import product
import posixpath


def simplify_path_straightforward(path: str) -> str:
    """Build the canonical string directly. O(n^2) time, O(n) space."""
    canonical = ""
    index = 0
    while index < len(path):
        # Read one complete name, ignoring any run of separators.
        while index < len(path) and path[index] == "/":
            index += 1
        start = index
        while index < len(path) and path[index] != "/":
            index += 1
        name = path[start:index]
        if name == "" or name == ".":
            continue
        if name == "..":
            # Removing the last slash and suffix also handles a root child.
            if canonical:
                last_slash = canonical.rfind("/")
                canonical = canonical[:last_slash]
        else:
            # Repeated immutable-string copies make this quadratic in general.
            canonical = canonical + "/" + name
    return canonical if canonical else "/"


def simplify_path_optimal(path: str) -> str:
    """Keep surviving components on a stack. O(n) time, O(n) space."""
    directories: list[str] = []
    for name in path.split("/"):
        if name == "" or name == ".":
            continue
        if name == "..":
            if directories:
                directories.pop()
        else:
            directories.append(name)
    # Join once instead of repeatedly copying an ever-growing path.
    return "/" + "/".join(directories)


class Solution:
    def simplifyPath(self, path: str) -> str:
        return simplify_path_optimal(path)


def main() -> None:
    solvers = (simplify_path_straightforward, simplify_path_optimal,
               Solution().simplifyPath)
    examples = [
        ("/home/", "/home"),
        ("/home//foo/", "/home/foo"),
        ("/home/user/Documents/../Pictures", "/home/user/Pictures"),
        ("/../", "/"),
        ("/.../a/../b/c/../d/./", "/.../b/d"),
        ("/", "/"), ("////", "/"),
        ("/a/../../b/../c//.//", "/c"),
        ("/.hidden/..name/..../_A9", "/.hidden/..name/..../_A9"),
    ]
    for path, expected in examples:
        for solve in solvers:
            assert solve(path) == expected, (solve.__name__, path)

    # Independent standard-library oracle. Collapse leading slashes first:
    # POSIX permits special treatment of exactly two; LeetCode does not.
    checked = 0
    for size in range(7):
        for parts in product(("", ".", "..", "a", "b", "..."), repeat=size):
            path = "/" + "/".join(parts)
            expected = posixpath.normpath("/" + path.lstrip("/"))
            for solve in solvers:
                assert solve(path) == expected, (solve.__name__, path)
            checked += 1
    for path in ("/" * 3000, "/" + "a" * 2999, "/a" * 1500,
                 "/a/.." * 600):
        expected = posixpath.normpath("/" + path.lstrip("/"))
        for solve in solvers:
            assert solve(path) == expected
    print(f"Simplify Path: examples, {checked} exhaustive paths, and bounds passed.")


if __name__ == '__main__':
    main()
