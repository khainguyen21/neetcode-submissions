def add_two_numbers() -> int:
    user_input = input()

    split_into_list = user_input.split(",")
    
    for i, item in enumerate(split_into_list): 
        split_into_list[i] = int(item)

    return sum(split_into_list)
        
# do not modify below this line
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
print(add_two_numbers())
