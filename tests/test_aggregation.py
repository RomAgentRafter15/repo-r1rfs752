"""Tests for dataprocessing.aggregation module."""

from src.dataprocessing.aggregation import group_by, sum_by_key, average_by_key


class TestGroupBy:
    def test_group_by_length(self):
        result = group_by(["cat", "dog", "fish", "ant"], len)
        assert result == {3: ["cat", "dog", "ant"], 4: ["fish"]}

    def test_group_by_first_char(self):
        result = group_by(["apple", "ant", "banana", "bat"], lambda x: x[0])
        assert result == {"a": ["apple", "ant"], "b": ["banana", "bat"]}

    def test_empty_list(self):
        assert group_by([], len) == {}

    def test_single_group(self):
        result = group_by([1, 2, 3], lambda x: "all")
        assert result == {"all": [1, 2, 3]}


class TestSumByKey:
    def test_basic(self):
        items = [
            {"category": "a", "value": 10},
            {"category": "b", "value": 20},
            {"category": "a", "value": 30},
        ]
        result = sum_by_key(items, lambda x: x["category"], lambda x: x["value"])
        assert result == {"a": 40.0, "b": 20.0}

    def test_empty_list(self):
        result = sum_by_key([], lambda x: x, lambda x: x)
        assert result == {}

    def test_single_item(self):
        items = [{"k": "x", "v": 5}]
        result = sum_by_key(items, lambda x: x["k"], lambda x: x["v"])
        assert result == {"x": 5.0}


class TestAverageByKey:
    def test_basic(self):
        items = [
            {"category": "a", "value": 10},
            {"category": "b", "value": 20},
            {"category": "a", "value": 30},
        ]
        result = average_by_key(items, lambda x: x["category"], lambda x: x["value"])
        assert result == {"a": 20.0, "b": 20.0}

    def test_empty_list(self):
        result = average_by_key([], lambda x: x, lambda x: x)
        assert result == {}

    def test_single_item_per_group(self):
        items = [{"k": "x", "v": 7}, {"k": "y", "v": 3}]
        result = average_by_key(items, lambda x: x["k"], lambda x: x["v"])
        assert result == {"x": 7.0, "y": 3.0}
