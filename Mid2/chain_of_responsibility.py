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
