from scipy.spatial import distance

def convert_to_vector(data: str) -> list:
    """A function that convers a string of numbers separated by spaces and converts them to a list of integers

    Args:
        data (str): String of space separated numbers

    Returns:
        list: A list of integers
    """

    return list(map(lambda x: int(x), data.split()))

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


def main():
    a, b = read_file_and_convert("data.in")

    print(f"Folosind scipy.spatial.distance.cityblock: {distance.cityblock(a,b)}")

    print(f"Folosind metoda proprie: {sum(abs(a[i] - b[i]) for i in range(len(a)))}")


if __name__ == "__main__":
    main()