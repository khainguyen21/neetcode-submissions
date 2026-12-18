from typing import List

def read_integers() -> List[int]:
    user_input = input()

    converted_to_list = user_input.split(",")
    output = []
    for item in converted_to_list: 
        output.append(int(item))

    return output

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
