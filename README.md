# Stackoverflow challenge #13: Integer sorting in a grid

This is my submission to Stackoverflow challenge #13: Integer sorting in a grid

https://stackoverflow.com/beta/challenges/79811869/challenge-13-integer-sorting-in-a-grid

The goal of the challenge is to sort 36 random integers (between 0 and 99) into a 6x6 grid.

There are some extra rules:

- Each row is descendingly sorted (ties are not allowed). For example: 6 5 4 3 2 1 is valid but 6 5 5 5 3 2 is not valid.
- Each column is descendingly sorted (ties are not allowed)

It's also possible to declare that this is impossible.

The random number data are in the file ``RandomNumbers.txt``

## Approach

My approach is based on this algorithm:
The first step is to descendingly sort all numbers of the sequence.

Then, the ideal way to fill the number in the grid (starting with the highest number) would be by following this pattern (starting at 0):

|    |    |    |    |    |    |
|----|----|----|----|----|----|
| 0  | 1  | 4  | 9  | 16 | 25 |
| 2  | 3  | 6  | 11 | 18 | 27 |
| 5  | 7  | 8  | 13 | 20 | 29 |
| 10 | 12 | 14 | 15 | 22 | 31 |
| 17 | 19 | 21 | 23 | 24 | 33 |
| 26 | 28 | 30 | 32 | 34 | 35 |

If we have ties, we have to skip one position, but we have to stay on the same "diagonal". 
For example, let's say we have the sequence [99, 98, 98, 97, ...]

We would then place these first 4 numbers this way

|    |    |   |   |   |   |
|----|----|---|---|---|---|
| 99 | 98 |   |   |   |   |
| 98 | 97 |   |   |   |   |
|    |    |   |   |   |   |
|    |    |   |   |   |   |
|    |    |   |   |   |   |
|    |    |   |   |   |   |

So this works. But let's say we have [99, 98, 98, 98, 97, ...]

We would place the first 3 numbers this way

|    |    |   |   |   |   |
|----|----|---|---|---|---|
| 99 | 98 |   |   |   |   |
| 98 |    |   |   |   |   |
|    |    |   |   |   |   |
|    |    |   |   |   |   |
|    |    |   |   |   |   |
|    |    |   |   |   |   |

And then placing the third '98' would be impossible, because either a row or a column would have ties. 
Same thing if we have [99, 98, 98, 97, 97, 97, 96, 96, ...]. We would have

|    |    |    |   |   |   |
|----|----|----|---|---|---|
| 99 | 98 | 97 |   |   |   |
| 98 | 97 | 96 |   |   |   |
| 97 | 96 |    |   |   |   |
|    |    |    |   |   |   |
|    |    |    |   |   |   |
|    |    |    |   |   |   |

So this works. But [99, 98, 98, 97, 97, 97, 97, 96, ...] we would place the first number this way


|    |    |    |   |   |   |
|----|----|----|---|---|---|
| 99 | 98 | 97 |   |   |   |
| 98 | 97 |    |   |   |   |
| 97 |    |    |   |   |   |
|    |    |    |   |   |   |
|    |    |    |   |   |   |
|    |    |    |   |   |   |

But at the fourth 97 there is no space left on the "diagonal" so this tie is impossible. 

So what I mean here is the number of ties allowed for a number is only the cases left on the diagonal

My code is versatile in the way that you can specify the grid size.


# Execution

The code is done using Python 3.13.7. To execute, simply run ``main.py``. Numpy library is needed

# Result
There are 53 impossible sequence, their number being [0, 1, 4, 5, 6, 7, 10, 11, 12, 14, 15, 16, 17, 18, 19, 20, 22, 23, 24, 25, 27, 32, 35, 37, 38, 43, 44, 47, 49, 50, 51, 52, 55, 56, 57, 58, 60, 66, 67, 68, 69, 70, 73, 79, 80, 84, 85, 87, 90, 93, 97, 98, 99]

