import numpy as np


def make_table(rows, columns):
    return np.arange(rows * columns).reshape(rows, columns).tolist()


def rectangle(matrix, row_start, row_stop, column_start, column_stop):
    data = np.asarray(matrix)
    return data[row_start:row_stop, column_start:column_stop].tolist()


def replace_rectangle(matrix, row_start, row_stop, column_start, column_stop, value):
    data = np.asarray(matrix, dtype=float).copy()
    data[row_start:row_stop, column_start:column_stop] = value
    return data.tolist()


def matrix_vector_product(matrix, vector):
    return (np.asarray(matrix) @ np.asarray(vector)).tolist()


def matrix_multiply(left, right):
    return (np.asarray(left) @ np.asarray(right)).tolist()


def transpose_matrix(matrix):
    return np.asarray(matrix).T.tolist()


def solve_system(matrix, vector):
    return np.linalg.solve(matrix, vector).round(6).tolist()


def tensor_channel_mean(tensor):
    return np.asarray(tensor).mean(axis=-1).tolist()


def point_distance(first, second):
    delta = np.asarray(first, dtype=float) - np.asarray(second, dtype=float)
    return round(float(np.linalg.norm(delta)), 6)
