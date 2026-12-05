

def read_file_brutal(file_path):
    res = ""
    with open(file_path) as file:

        lines = file.read().split("\n")

        for line in lines:            
            res += line.split(" ")[-1] + " "

    print(res[:-1])

def read_file_optimized(file_path):

    res = []

    with open(file_path) as file:
        for line in file:
            res.append(line.split(" ")[-1] + " ")

    print(res[:-1])


if __name__ == "__main__":
    # read_file_brutal("input.txt")
    read_file_brutal("input.txt")