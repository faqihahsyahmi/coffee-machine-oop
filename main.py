from menu import Menu
from coffee_maker import CoffeeMaker
from money_machine import MoneyMachine

money_machine = MoneyMachine()
machineOn = True

#create an instance : var = Class()
coffee_maker = CoffeeMaker()
menu = Menu()
payment = MoneyMachine()

while machineOn:
    options = menu.get_items() #get list of items avail
    user_choice = input(f"What would you like to drink {options}?: ").lower()
    if user_choice == "off":
        machineOn = False
    elif user_choice == "report":
        coffee_maker.report()
        money_machine.report()
    else:
        drink = menu.find_drink(user_choice)
        if coffee_maker.is_resource_sufficient(drink):
            #payment.process_coins()
            if money_machine.make_payment(drink.cost):
                coffee_maker.make_coffee(drink)