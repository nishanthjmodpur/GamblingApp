import time

class BettingSession:
    _next_id = 1

    def __init__(self, strategy_name):
        self.id = BettingSession._next_id
        BettingSession._next_id += 1

        self.strategy_name = strategy_name
        self.start_time = time.time()
        self.end_time = None
        self.bets = []
        self.initial_stake = 0
        self.final_stake = 0

    def add_bet(self, bet):
        self.bets.append(bet)

    def end(self, final_stake):
        self.end_time = time.time()
        self.final_stake = final_stake

    def total_bets(self):
        return len(self.bets)

    def total_wins(self):
        return sum(1 for bet in self.bets if bet.outcome == "WIN")

    def total_losses(self):
        return sum(1 for bet in self.bets if bet.outcome == "LOSS")

    def total_profit(self):
        return round(sum(bet.stake_after - bet.stake_before for bet in self.bets), 2)

    def summary(self):
        return {
            "session_id": self.id,
            "strategy": self.strategy_name,
            "initial_stake": self.initial_stake,
            "final_stake": self.final_stake,
            "bets_placed": self.total_bets(),
            "wins": self.total_wins(),
            "losses": self.total_losses(),
            "profit": self.total_profit(),
            "started_at": self.start_time,
            "ended_at": self.end_time,
            "bets": [bet.to_dict() for bet in self.bets],
        }
