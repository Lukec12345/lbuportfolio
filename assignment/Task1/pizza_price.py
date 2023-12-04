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
    num_pizzas = int(input('How many pizzas ordered?'))
    deliver_cost = int(input('Is delivery required? (y for Yes, n for No)'))
    tuesday_discount = int(input('is it tuesday? (y for Yes, n for No)'))
    discount_app = int(input('Did the customer use the app? (y for Yes, n for No)'))

    total_price = calculate_pizza_order(num_pizzas,tuesday_discount,deliver_cost,discount_app)

    print(f"\nTotal Price: £ {total_price:.2f}")

if __name__ == '__main__':
    main()