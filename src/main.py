from scipy.spatial.distance import cityblock
from utils.manhattan import convert_to_vector, read_file_and_convert, manhattan_calculation


if __name__ == "__main__":
    a, b = read_file_and_convert("lab1/data.in")

    print(f"Folosind scipy.spatial.distance.cityblock: {cityblock(a,b)}")

    print(f"Folosind metoda proprie: {manhattan_calculation(a,b)}")