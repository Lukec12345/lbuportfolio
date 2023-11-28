if __name__ == '__main__':

    number_of_students = int(input("How many students"))
    total_marks = 0

    for x in range(number_of_students):
        mark =int(input('Enter mark ' + str(x+1) +':'))
        total_marks = total_marks+mark

        print(f'Average Mark:{total_marks/number_of_students: .2f}')
