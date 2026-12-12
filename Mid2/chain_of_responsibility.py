class BillDispenser:


    def __init__(self, denomination, next_handler=None):
        self._denomination = denomination
        self._next_handler = next_handler

    def handle(self, amount):
        count, remainder = divmod(amount, self._denomination)
        bills = {self._denomination: count} if count else {}

        if remainder:
            if self._next_handler is None:
                raise ValueError("This amount cannot be paid with the available bills.")
            bills.update(self._next_handler.handle(remainder))

        return bills


class ATM:
    def __init__(self, first_handler: BillDispenser):
        self._first_handler = first_handler

    def withdraw(self, amount):
        if type(amount) is not int or amount <= 0:
            raise ValueError("Enter a positive whole-dollar amount.")
        return self._first_handler.handle(amount)


if __name__ == "__main__":
    tens = BillDispenser(10)
    twenties = BillDispenser(20, tens)
    fifties = BillDispenser(50, twenties)
    atm = ATM(fifties)

    for amount in (530, 545):
        print(f"Withdrawal request: ${amount}")
        try:
            bills = atm.withdraw(amount)
        except ValueError as error:
            print(error)
        else:
            for denomination, count in bills.items():
                print(f"  {count} x ${denomination}")


# Help example
# class HelpHandler:
#     def __init__(self, name, topic=None, next_handler=None):
#         self._name = name
#         self._topic = topic
#         self._next_handler = next_handler
#
#     def handle_help(self):
#         if self._topic is not None:
#             return f"{self._name}: {self._topic}"
#         if self._next_handler is not None:
#             return self._next_handler.handle_help()
#         return "No help available."
#
#
# if __name__ == "__main__":
#     application = HelpHandler("Application", "Show all help topics.")
#     print_dialog = HelpHandler("Print dialog", "How to print.", application)
#     orientation_button = HelpHandler(
#         "Orientation button", "How to change paper orientation.", print_dialog
#     )
#     copies_button = HelpHandler("Copies button", next_handler=print_dialog)
#     unnamed_dialog = HelpHandler("Dialog", next_handler=application)
#     cancel_button = HelpHandler("Cancel button", next_handler=unnamed_dialog)
#
#     for button in (orientation_button, copies_button, cancel_button):
#         print(button.handle_help())
