#!/usr/bin/env python3

#using comment lines through my code to help me work through it

# here i defined the calculation by adding all of the variables which effect the price
 def calculate_pizza_order(num_pizzas,tuesday,deliver_cost,app_discount):

     pizza_price= 12                 #here i created variables for all of the necessary components
     delivery_cost=2.5
     tuesday_discount=0.5
     discount_app=0.25

#here *= is used to make sure the discount is added properly as it updates the variable by multiplying its value and resigning it so taking away the tuesday discount it allows it to apply the discount.
     if tuesday:
     pizza_price *=(1-tuesday_discount)

     total_pizza_cost = num_pizzas * pizza_price
