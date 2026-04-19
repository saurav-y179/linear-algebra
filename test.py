import math
import unittest

from matrix import Matrix
from vector import Vector


class TestVector(unittest.TestCase):
    def test_vector_init_stores_values_and_dimension(self) -> None:
        vector = Vector([1, 2, 3])

        self.assertEqual(vector.values, [1, 2, 3])
        self.assertEqual(vector.n, 3)

    def test_vector_init_rejects_non_list(self) -> None:
        with self.assertRaises(TypeError):
            Vector((1, 2, 3))

    def test_vector_init_rejects_empty_list(self) -> None:
        with self.assertRaises(ValueError):
            Vector([])

    def test_vector_check_dim_accepts_matching_vectors(self) -> None:
        Vector([1, 2, 3]).check_dim(Vector([4, 5, 6]))

    def test_vector_check_dim_rejects_non_vector(self) -> None:
        with self.assertRaises(TypeError):
            Vector([1, 2, 3]).check_dim([4, 5, 6])

    def test_vector_check_dim_rejects_wrong_dimension(self) -> None:
        with self.assertRaises(ValueError):
            Vector([1, 2, 3]).check_dim(Vector([4, 5]))

    def test_vector_repr(self) -> None:
        self.assertEqual(repr(Vector([1, 2, 3])), "vector:[1, 2, 3]")

    def test_vector_add(self) -> None:
        result = Vector([1, 2, 3]).add(Vector([4, 5, 6]))

        self.assertEqual(result.values, [5, 7, 9])

    def test_vector_subtract(self) -> None:
        result = Vector([7, 8, 9]).subtract(Vector([1, 2, 3]))

        self.assertEqual(result.values, [6, 6, 6])

    def test_vector_dot_product(self) -> None:
        result = Vector([1, 2, 3]).dot_product(Vector([4, 5, 6]))

        self.assertEqual(result, 32)

    def test_vector_scale(self) -> None:
        result = Vector([1, 2, 3]).scale(3)

        self.assertEqual(result.values, [3, 6, 9])

    def test_vector_magnitude(self) -> None:
        result = Vector([3, 4]).magnitude()

        self.assertTrue(math.isclose(result, 5.0))

    def test_vector_angle(self) -> None:
        result = Vector([1, 0]).angle(Vector([0, 1]))

        self.assertTrue(math.isclose(result, 90.0))

    def test_vector_angle_rejects_zero_vector(self) -> None:
        with self.assertRaises(ValueError):
            Vector([0, 0]).angle(Vector([1, 0]))


class TestMatrix(unittest.TestCase):
    def setUp(self) -> None:
        self.matrix_a = Matrix([
            Vector([1, 2, 3]),
            Vector([4, 5, 6]),
        ])
        self.matrix_b = Matrix([
            Vector([7, 8, 9]),
            Vector([10, 11, 12]),
        ])

    def assert_matrix_values(self, matrix: Matrix, expected: list[list[int]]) -> None:
        self.assertEqual([row.values for row in matrix.rows], expected)

    def test_matrix_init_stores_shape(self) -> None:
        self.assertEqual(self.matrix_a.num_rows, 2)
        self.assertEqual(self.matrix_a.num_columns, 3)

    def test_matrix_init_rejects_non_list(self) -> None:
        with self.assertRaises(TypeError):
            Matrix((Vector([1, 2]), Vector([3, 4])))

    def test_matrix_init_rejects_empty_rows(self) -> None:
        with self.assertRaises(ValueError):
            Matrix([])

    def test_matrix_init_rejects_non_vector_row(self) -> None:
        with self.assertRaises(TypeError):
            Matrix([Vector([1, 2]), [3, 4]])

    def test_matrix_init_rejects_mismatched_row_sizes(self) -> None:
        with self.assertRaises(ValueError):
            Matrix([Vector([1, 2, 3]), Vector([4, 5])])

    def test_matrix_repr(self) -> None:
        self.assertEqual(
            repr(self.matrix_a),
            "Matrix[vector:[1, 2, 3], vector:[4, 5, 6]]",
        )

    def test_matrix_check_dim_accepts_matching_shapes(self) -> None:
        self.matrix_a.check_dim(self.matrix_b)

    def test_matrix_check_dim_rejects_non_matrix(self) -> None:
        with self.assertRaises(TypeError):
            self.matrix_a.check_dim(Vector([1, 2, 3]))

    def test_matrix_check_dim_rejects_shape_mismatch(self) -> None:
        other = Matrix([
            Vector([1, 2]),
            Vector([3, 4]),
        ])

        with self.assertRaises(ValueError):
            self.matrix_a.check_dim(other)

    def test_matrix_add(self) -> None:
        result = self.matrix_a.add(self.matrix_b)

        self.assert_matrix_values(result, [[8, 10, 12], [14, 16, 18]])

    def test_matrix_subtract(self) -> None:
        result = self.matrix_b.subtract(self.matrix_a)

        self.assert_matrix_values(result, [[6, 6, 6], [6, 6, 6]])

    def test_matrix_transpose(self) -> None:
        result = self.matrix_a.transpose()

        self.assert_matrix_values(result, [[1, 4], [2, 5], [3, 6]])

    def test_matrix_multiply(self) -> None:
        left = Matrix([
            Vector([1, 2, 3]),
            Vector([4, 5, 6]),
        ])
        right = Matrix([
            Vector([7, 8]),
            Vector([9, 10]),
            Vector([11, 12]),
        ])

        result = left.multiply(right)

        self.assert_matrix_values(result, [[58, 64], [139, 154]])

    def test_matrix_multiply_rejects_bad_shapes(self) -> None:
        left = Matrix([
            Vector([1, 2]),
            Vector([3, 4]),
        ])
        right = Matrix([
            Vector([5, 6, 7]),
        ])

        with self.assertRaises(ValueError):
            left.multiply(right)


if __name__ == "__main__":
    unittest.main()






