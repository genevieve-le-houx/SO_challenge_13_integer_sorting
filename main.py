import copy
import time
from pathlib import Path
from typing import List, Tuple, Dict

import numpy as np


def read_file(filename: Path) -> List[List[int]]:
    """
    Read the file and return the list of sequences
    :param filename: The path to the file
    :return: sequences: A list of sequences
    """
    sequences = []
    with open(filename) as f:
        for line in f:
            line = line.strip()
            line = line.replace("[", "")
            line = line.replace("]", "")
            sequences.append([int(x) for x in line.split(",")])

    return sequences

def validate_row_col_before(result: np.ndarray, position_fill: Tuple[int, int], value: int) -> bool:
    """
    Validate that the value we are about to place is lower than the numbers already there higher up on the same row/column
    :param result: The filled matrix so far
    :param position_fill: The position in the matrix we are about to fill
    :param value: The value we are about to place
    :return: Boolean if okay to fill the position with the value
    """
    i, j = position_fill
    row_before = result[i, :j][np.logical_not(np.isnan(result[i, :j]))].astype(int)
    column_before = result[:i, j][np.logical_not(np.isnan(result[:i, j]))].astype(int)

    if len(row_before) != 0 and len(column_before) != 0:
        return value < min(row_before) and value < min(column_before)

    if len(row_before) != 0:
        return value < min(row_before)

    elif len(column_before):
        return value < min(column_before)

    else:
        return True


def validate_row_after(result: np.ndarray, position_fill: Tuple[int, int], value: int) -> bool:
    """
    Validate that the value we are about to place is higher than the numbers already there lower down on the same row/column
    :param result: The filled matrix so far
    :param position_fill: The position in the matrix we are about to fill
    :param value: The value we are about to place
    :return: Boolean if okay to fill the position with the value
    """
    i, j = position_fill
    row_after = result[i, j+1:][np.logical_not(np.isnan(result[i, j+1:]))]
    column_after = result[i+1:, j][np.logical_not(np.isnan(result[i+1:, j]))]

    if len(row_after) != 0 and len(column_after) != 0:
        return value > max(row_after) and value > max(column_after)

    if len(row_after) != 0:
        return value > max(row_after)

    elif len(column_after) != 0:
        return value > max(column_after)

    else:
        return True


def solve_for_sequence(
    sequence_number: int, values: List[int], grid_size: int,
    fill_order: List[Tuple[int, int]], diagonals: Dict[int, List[Tuple[int, int]]]
) -> Tuple[np.ndarray, List[int]]:
    """
    Find the solution for the given sequence
    :param sequence_number: The sequence number (each sequence gets given a number)
    :param values: The values in the sequence
    :param grid_size: The size of the grid
    :param fill_order: The fill order of the numbers on the grid
    :param diagonals: The dictionnary of the position for each diagonal on the grid
    :return: The filled matrix so far and the values that couldn't be placed on the grid
    """
    result = np.tile(np.nan, (grid_size, grid_size))


    if len(values) != grid_size ** 2:
        print(f"Sequence number {sequence_number} does not have {grid_size ** 2} elements")
        result[np.isnan(result)] = -1
        return result.astype(int), values

    ordered_list = sorted(values, reverse=True)

    fill_order_copy = fill_order.copy()

    diagonals_left = copy.deepcopy(diagonals)
    diagonal_index = 0
    diagonal_size = diagonal_index + 1

    for index_value, value in enumerate(ordered_list):
        try_find_fill_index = 0
        found = False
        while try_find_fill_index < len(fill_order_copy):
            next_fill = fill_order_copy[try_find_fill_index]

            same_copies_of_value = sum([x == value for x in ordered_list])

            if same_copies_of_value > diagonal_size:
                break


            valid_before = validate_row_col_before(result, next_fill, value)
            if valid_before:
                valid_after = validate_row_after(result, next_fill, value)
                if valid_after:
                    result[*next_fill] = value
                    fill_order_copy.pop(try_find_fill_index)
                    found = True

                    diagonals_left[sum(next_fill)].remove(next_fill)
                    if len(diagonals_left[diagonal_index]) == 0:
                        diagonal_index += 1
                        diagonal_size += 1

                    break
                else:
                    try_find_fill_index += 1
                    continue
            else:
                try_find_fill_index += 1
                continue

        if not found:
            result[np.isnan(result)] = -1
            return result.astype(int), ordered_list[index_value:]

    # All filled
    return result.astype(int), []

def write_result_in_file(result_file: Path, results: List[np.ndarray], impossible_sequence_index: List[int]) -> None:
    """
    Write the result in a .txt file
    :param result_file: The path to the result file
    :param results: The results
    :param impossible_sequence_index: The impossible sequence index
    :return: None
    """
    file_lines = []

    for i, result in enumerate(results):
        if i not in impossible_sequence_index:
            file_lines.append(f"{i}: {result.tolist()}\n")

    with open(result_file, "w") as f:
        f.writelines(file_lines)


def get_fill_order_and_diagonals(
    grid_size: int
) -> Tuple[List[Tuple[int, int]], Dict[int, List[Tuple[int, int]]]]:
    """
    Find the ideal fill order of the numbers on the grid
    :param grid_size: The size of the grid
    :returns: The fill order of the numbers on the grid and the position for each diagonals.
    Diagonals is a dictionnary where each key is a diagonal numbers, and each value is the list of the position number part of that diagonal
    """
    fill_order: List[Tuple[int, int]] = []
    diagonals: Dict[int, List[Tuple[int, int]]] = {x: [] for x in range((grid_size-1)*2 + 1)}

    for n in range(grid_size):
        i, j = 0, n

        while i <= n:
            if i == j:
                fill_order.append((i, j))
                diagonals[i + j].append((i, j))
                break

            fill_order.append((i, j))
            diagonals[i + j].append((i, j))

            i, j = j, i
            fill_order.append((i, j))
            diagonals[i + j].append((i, j))

            i, j = j, i
            i += 1

    return fill_order, diagonals


def main():
    tic = time.time()
    grid_size = 6
    values = read_file(Path("RandomNumbers.txt"))

    fill_order, diagonals= get_fill_order_and_diagonals(grid_size)

    all_results = []
    all_values_left = []
    impossible_sequence_index = []
    for i, sequence_ in enumerate(values):
        result, values_left = solve_for_sequence(i, sequence_, grid_size, fill_order, diagonals)
        all_results.append(result)
        all_values_left.append(values_left)

        if len(values_left) != 0:
            impossible_sequence_index.append(i)


    tac = time.time()

    print(f"Time taken: {tac - tic}s")
    print("")

    print(f"{len(impossible_sequence_index)} impossible sequences")
    print(f"Impossible sequences are {impossible_sequence_index}")
    print("")

    for i, result in enumerate(all_results):
        if i not in impossible_sequence_index:
            print(f"Result for sequence #{i} is ")
            print(result)
            print("")

    write_result_in_file(Path("results.txt"), all_results, impossible_sequence_index)


if __name__ == '__main__':
    main()