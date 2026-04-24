import time

class Bet:
    _next_id = 1

    def __init__(self, amount, probability, stake_before):
        self.id = Bet._next_id
        Bet._next_id += 1

        self.amount = amount
        self.probability = probability
        self.stake_before = stake_before
        self.stake_after = stake_before
        self.outcome = None
        self.odds = self.calculate_odds()
        self.potential_win = round(self.amount * self.odds, 2)
        self.settled = False
        self.created_at = time.time()

    def calculate_odds(self):
        if self.probability <= 0:
            return 0.0
        return round(max(1.0, 1.0 / self.probability), 2)

    def settle(self, won):
        self.outcome = "WIN" if won else "LOSS"
        if won:
            self.stake_after = self.stake_before + self.potential_win
        else:
            self.stake_after = self.stake_before - self.amount
        self.settled = True
        return self.stake_after

    def to_dict(self):
        return {
            "id": self.id,
            "amount": self.amount,
            "probability": self.probability,
            "odds": self.odds,
            "potential_win": self.potential_win,
            "stake_before": self.stake_before,
            "stake_after": self.stake_after,
            "outcome": self.outcome,
            "settled": self.settled,
            "created_at": self.created_at,
        }
