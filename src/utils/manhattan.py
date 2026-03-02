def convert_to_vector(data: str) -> list:
    """A function that convers a string of numbers separated by spaces and converts them to a list of floats

    Args:
        data (str): String of space separated numbers

    Returns:
        list: A list of floats
    """

    return list(map(lambda x: float(x), data.split()))

def read_file_and_convert(file: str) -> tuple:
    """Function that reads from a file and returns the two vectors.

    Args:
        file (str): Name of the file that the data is stored in.

    Returns:
        tuple: Vector a and b.
    """
    with open(file, "r+") as f:
        a = convert_to_vector(f.readline())
        b = convert_to_vector(f.readline())
        print(f"Se citeste din fisier {a=}, {b=}")
        
        assert len(a) == len(b) # Both vectors must have the same length
        return a, b

def manhattan_calculation(a: list, b: list) -> float:
    """Calculates the distance using the manhattan algorithm

    Args:
        a (list): Vector number one
        b (list): Vector number two

    Returns:
        int: the result of the algorithm
    """
    return sum(abs(a[i] - b[i]) for i in range(len(a)))