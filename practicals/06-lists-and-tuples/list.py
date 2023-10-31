def my_len(input):
    count=0
    while input != []:
        count += 1
        input.pop()
        return count

    ny_list =[1,2,3,4,5]
    print(my_len(my_list))

    my_str = 'hello world'
    my_str = my_str + "!"
    print(my_str)
