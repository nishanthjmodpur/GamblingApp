class BettingStrategy:
    def next_bet_amount(self, current_stake):
        raise NotImplementedError("Strategy must implement next_bet_amount")

    def on_result(self, won):
        pass

    def reset(self):
        pass


class FixedAmountStrategy(BettingStrategy):
    def __init__(self, amount):
        self.amount = amount

    def next_bet_amount(self, current_stake):
        return min(self.amount, current_stake)


class PercentageStrategy(BettingStrategy):
    def __init__(self, percent):
        self.percent = percent

    def next_bet_amount(self, current_stake):
        amount = int(current_stake * self.percent / 100)
        return max(1, min(amount, current_stake))


class MartingaleStrategy(BettingStrategy):
    def __init__(self, base_amount):
        self.base_amount = base_amount
        self.current_amount = base_amount

    def next_bet_amount(self, current_stake):
        return min(self.current_amount, current_stake)

    def on_result(self, won):
        if won:
            self.current_amount = self.base_amount
        else:
            self.current_amount = min(self.current_amount * 2, self.current_amount * 2)

    def reset(self):
        self.current_amount = self.base_amount


class ReverseMartingaleStrategy(BettingStrategy):
    def __init__(self, base_amount):
        self.base_amount = base_amount
        self.current_amount = base_amount

    def next_bet_amount(self, current_stake):
        return min(self.current_amount, current_stake)

    def on_result(self, won):
        if won:
            self.current_amount = self.current_amount * 2
        else:
            self.current_amount = self.base_amount

    def reset(self):
        self.current_amount = self.base_amount


class FibonacciStrategy(BettingStrategy):
    def __init__(self, base_amount):
        self.base_amount = base_amount
        self.sequence = [1, 1, 2, 3, 5, 8, 13]
        self.position = 0

    def next_bet_amount(self, current_stake):
        amount = self.sequence[self.position] * self.base_amount
        return min(amount, current_stake)

    def on_result(self, won):
        if won:
            self.position = 0
        else:
            self.position = min(self.position + 1, len(self.sequence) - 1)

    def reset(self):
        self.position = 0


class DAlembertStrategy(BettingStrategy):
    def __init__(self, base_amount, increment=1):
        self.base_amount = base_amount
        self.increment = increment
        self.current_amount = base_amount

    def next_bet_amount(self, current_stake):
        return min(self.current_amount, current_stake)

    def on_result(self, won):
        if won:
            self.current_amount = max(self.base_amount, self.current_amount - self.increment)
        else:
            self.current_amount = self.current_amount + self.increment

    def reset(self):
        self.current_amount = self.base_amount
