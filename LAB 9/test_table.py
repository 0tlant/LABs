from table import column_sums, diagonal_pattern, row_sums, transform

m1 = [[1, 2, 3], [4, 5, 6]]
assert row_sums(m1) == [6, 15]
assert column_sums(m1) == [5, 7, 9]

m2 = [[7]]
assert row_sums(m2) == [7]
assert column_sums(m2) == [7]
assert diagonal_pattern(1) == [[0]]

m3 = [[1], [-1], [0]]
assert row_sums(m3) == [1, -1, 0]
assert column_sums(m3) == [0]

assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []

assert diagonal_pattern(3) == [
    [0, 1, 1],
    [2, 0, 1],
    [2, 2, 0],
]

sample = [[-2, 0, 3], [4, -5, 6]]
res1 = transform(sample)
assert res1 == [[0, 0, 3], [4, 0, 6]]

res1[0][0] = 999
assert sample == [[-2, 0, 3], [4, -5, 6]]

print("ОК")