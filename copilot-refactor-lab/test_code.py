import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([], []),
        ([1], [1]),
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([4, -1, 2, -3, 0], [-3, -1, 0, 2, 4]),
        ([2.5, 1.25, 3.75], [1.25, 2.5, 3.75]),
    ],
)
def test_bubble_sort(values, expected):
    assert bubble_sort(values) == expected


def test_bubble_sort_does_not_modify_original_list():
    values = [3, 1, 2]

    assert bubble_sort(values) == [1, 2, 3]
    assert values == [3, 1, 2]


def test_bubble_sort_preserves_equal_item_order():
    values = [
        {"value": 2, "position": "first"},
        {"value": 1, "position": "middle"},
        {"value": 2, "position": "last"},
    ]

    result = bubble_sort(values)

    assert [item["position"] for item in sorted(result, key=lambda item: item["value"])] == [
        "middle",
        "first",
        "last",
    ]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([], 0),
        ([1], 1),
        ([1, 2, 3], 14),
        ([-2, 3], 13),
        ([0, 0, 0], 0),
        ([1.5, 2], 6.25),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_iterable():
    numbers = (number for number in range(1, 5))

    assert sum_of_squares(numbers) == 30