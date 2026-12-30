from toycalc import chunk, clamp, discount, is_palindrome, mean, slugify


class TestClamp:
    def test_within_range(self):
        assert clamp(5, 0, 10) == 5

    def test_below_low(self):
        assert clamp(-3, 0, 10) == 0

    def test_above_high(self):
        assert clamp(42, 0, 10) == 10


class TestMean:
    def test_two_rows(self):
        assert mean([1, 3]) == 2

    def test_empty_is_zero(self):
        assert mean([]) == 0


class TestChunk:
    def test_even_split(self):
        assert chunk([1, 2, 3, 4], 2) == [[1, 2], [3, 4]]

    def test_keeps_last_partial_chunk(self):
        assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]


class TestPalindrome:
    def test_simple(self):
        assert is_palindrome("level")

    def test_phrase(self):
        assert is_palindrome("Never odd or even")

    def test_not(self):
        assert not is_palindrome("hello")


class TestDiscount:
    def test_ten_percent(self):
        assert discount(200, 10) == 180

    def test_no_discount(self):
        assert discount(50, 0) == 50


class TestSlugify:
    def test_words(self):
        assert slugify("Hello Wide World") == "hello-wide-world"
