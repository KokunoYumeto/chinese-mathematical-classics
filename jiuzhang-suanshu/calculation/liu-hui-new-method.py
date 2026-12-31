"""Liu Hui's new method for the five grains (35.9, 35.16 to 35.19 of this edition), step by step, with the places of the print restored as this edition marks them.
One calculation (算) is one number on the board that is replaced by another. With the five rates of the prices at the end the count is 124, as Liu Hui says.
Written and run by Claude Opus 5.6 (Anthropic) at effort max, 31 December 2026. CC0."""
NAMES = ("hemp seed", "wheat", "soybeans", "small beans", "glutinous millet", "cash")
right, second, third, fourth, left = [9, 7, 3, 2, 5, 140], [7, 6, 4, 5, 3, 128], [3, 5, 7, 6, 4, 116], [2, 5, 3, 9, 4, 112], [1, 3, 2, 8, 5, 95]
PRICES = (7, 4, 3, 5, 6); count = 0


def balance(c): return sum(a * p for a, p in zip(c, PRICES)) == c[5]      # every column stays a true equation


def take(c, d, k, what):
    """take k times column d from column c; every number that changes counts once"""
    global count
    n = 0
    for i in range(6):
        if k * d[i]: c[i] -= k * d[i]; n += 1
    count += n; assert balance(c); print("%-74s %s   %d, together %d" % (what, c, n, count))


def reduce(c, k, what):
    global count
    n = sum(1 for x in c if x); assert all(x % k == 0 for x in c); c[:] = [x // k for x in c]
    count += n; print("%-74s %s   %d, together %d" % (what, c, n, count))


assert all(balance(c) for c in (right, second, third, fourth, left))
take(third, fourth, 1, "fourth from third")
for c, k, w in ((right, 35, "right"), (second, 32, "second"), (fourth, 28, "fourth"), (left, 23, "left, until there is not enough")): take(c, third, k, "third, %d times, from the lower place of %s" % (k, w))
take(third, left, 1, "left from third"); take(left, third, 3, "third, 3 times, from left; the third column is discarded")
take(left, fourth, 5, "fourth, 5 times, from the lower place of left"); take(right, fourth, 1, "fourth from right")
take(second, right, 3, "right, 3 times, from second"); take(fourth, right, 4, "right, 4 times, from fourth")
take(fourth, second, 1, "second from the head of fourth"); take(left, second, -1, "second with the head of left (opposite signs)")
take(left, fourth, 3, "fourth, 3 times, from the soybean place of left"); take(second, left, -1, "left with the head of second (opposite signs)"); reduce(second, 4, "second, halved twice")
take(left, fourth, -17, "fourth removes the head of left"); take(second, fourth, 2, "fourth removes the head of second")
take(left, second, -11, "second removes the head of left"); reduce(left, 62, "left, reduced: 5 of soybeans match 3 of small beans"); assert left == [0, 0, -5, 3, 0, 0]
take(second, left, 19, "left removes the soybean place of second"); take(fourth, left, -8, "left from the soybean place of fourth"); take(right, left, 5, "left from the soybean place of right")
take(second, right, 2, "right, 2 times, from the head of second"); take(right, second, 2, "second removes the head of right")
take(right, left, 3, "left removes the head of right: 6 of small beans match 5 of millet"); assert right == [0, 0, 0, -6, 5, 0]
take(right, left, -2, "left removes the small-bean place of right"); reduce(right, 5, "right, reduced: 2 of soybeans match 1 of millet"); assert right == [0, 0, -2, 0, 1, 0]
take(second, right, -2, "right removes the lower place of second"); take(fourth, second, -1, "second removes the lower place of fourth"); take(left, second, -1, "second with the lower place of left")
take(second, left, -2, "left removes the lower place of second: 3 of wheat match 4 of soybeans"); assert second == [0, 3, -4, 0, 0, 0]
take(fourth, second, -1, "second with the lower place of fourth"); take(second, fourth, -4, "fourth removes the lower place of second: 4 of hemp seed match 7 of wheat"); assert second == [-4, 7, 0, 0, 0, 0]
print("numbers replaced: %d; with the five rates %s: %d" % (count, dict(zip(NAMES, PRICES)), count + 5)); assert (count, count + 5) == (119, 124)
