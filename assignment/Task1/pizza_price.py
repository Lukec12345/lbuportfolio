#!/usr/bin/env python3

def calculate_pizza_order(num_pizzas, tuesday, deliver_cost, discount_app):
    pizza_price = 12
    deliver_cost = 2.5
    tuesday_discount = 0.5
    discount_app = 0.25

    if tuesday:
        pizza_price *= (1-tuesday_discount)

    total_pizza_cost = num_pizzas * pizza_price

    if deliver_cost and num_pizzas <5:
        total_deliver_cost = deliver_cost
    else:
        total_deliver_cost = 0

    total_before_discount= total_deliver_cost + total_pizza_cost

    if discount_app:
        total_before_discount *= (1 - discount_app)

    return total_before_discount

def main():
    print("BPP Pizza Price Calculator")
    print("--------------------------")

    while True:
        try:
            num_pizzas = int(input('How many pizzas ordered?'))
            if num_pizzas <0:
                raise ValueError("Please enter a positive integer !")
            break
        except ValueError as e:
            print(e)

    while True:
        deliver_cost = input('Is delivery required? y for Yes, n for No:')
        if deliver_cost.lower() == 'y' or deliver_cost.lower() == 'n':
            break
        else:
            print('Valid input is either Y or N')

    while True:
        tuesday_discount = input('is it tuesday? y for Yes, n for No:')
        if tuesday_discount.lower() == 'y' or tuesday_discount.lower() == 'n':
            break
        else:
            print('Valid input is either Y or N')

    while True:
         discount_app = input('Did the customer use the app? y for Yes, n for No:')
         if discount_app.lower() == 'y' or discount_app.lower() == 'n':
            break
         else:
            print('Valid input is either Y or N')


    total_price = calculate_pizza_order(num_pizzas,tuesday_discount,deliver_cost,discount_app)

    print(f"\nTotal Price: £ {total_price:.2f}")

if __name__ == '__main__':
    main()