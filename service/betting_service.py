import random
from models.bet import Bet
from models.betting_session import BettingSession
from config.db import db
from service.session_service import SessionService

class BettingService:
    def __init__(self, min_bet_limit=1, max_bet_limit=10000):
        self.min_bet_limit = min_bet_limit
        self.max_bet_limit = max_bet_limit
        self.connection = db.get_connection()
        self.cursor = self.connection.cursor()
        self.session_service = SessionService()

    def validate_bet_amount(self, amount, current_stake, min_bet=None, max_bet=None):
        if amount <= 0:
            raise ValueError("Bet amount must be greater than zero.")

        min_bet = min_bet if min_bet is not None else self.min_bet_limit
        max_bet = max_bet if max_bet is not None else self.max_bet_limit

        if amount < min_bet:
            raise ValueError(f"Bet amount {amount} is below the minimum bet of {min_bet}.")
        if amount > max_bet:
            raise ValueError(f"Bet amount {amount} is above the maximum bet of {max_bet}.")
        if amount > current_stake:
            raise ValueError(f"Bet amount {amount} exceeds current stake of {current_stake}.")

        return True

    def determine_bet_outcome(self, probability):
        if probability < 0 or probability > 1:
            raise ValueError("Probability must be between 0 and 1.")
        return random.random() < probability

    def place_bet(self, amount, probability, current_stake, min_bet=None, max_bet=None):
        self.validate_bet_amount(amount, current_stake, min_bet, max_bet)
        return Bet(amount=amount, probability=probability, stake_before=current_stake)

    def settle_bet(self, bet):
        won = self.determine_bet_outcome(bet.probability)
        new_stake = bet.settle(won)
        return bet, new_stake

    def place_bet_with_strategy(self, strategy, current_stake, probability, min_bet=None, max_bet=None):
        amount = strategy.next_bet_amount(current_stake)
        bet = self.place_bet(amount, probability, current_stake, min_bet, max_bet)
        bet, new_stake = self.settle_bet(bet)
        strategy.on_result(bet.outcome == 'WIN')
        return bet, new_stake

    def place_consecutive_bets(self, gambler_id, strategy, initial_stake, probability, bet_count, min_bet=None, max_bet=None):
        strategy_name = strategy.__class__.__name__
        strategy_id = self.session_service.get_strategy_id(strategy_name)
        session_id = self.session_service.create_session_record(gambler_id, strategy_id, initial_stake)

        session = BettingSession(strategy_name)
        session.id = session_id
        session.initial_stake = initial_stake

        current_stake = initial_stake
        total_wins = 0
        total_losses = 0
        total_winnings = 0.0
        total_lost = 0.0

        for _ in range(bet_count):
            if current_stake <= 0:
                break

            try:
                bet, current_stake = self.place_bet_with_strategy(
                    strategy,
                    current_stake,
                    probability,
                    min_bet,
                    max_bet,
                )
            except ValueError:
                break

            session.add_bet(bet)
            self.session_service.add_bet_record(session_id, gambler_id, strategy_id, bet)

            if bet.outcome == 'WIN':
                total_wins += 1
                total_winnings += bet.potential_win
            else:
                total_losses += 1
                total_lost += bet.amount

            if current_stake < (min_bet if min_bet is not None else self.min_bet_limit):
                break

        session.end(current_stake)
        self.session_service.update_session_record(
            session_id,
            session.final_stake,
            session.total_bets(),
            total_wins,
            total_losses,
            round(total_winnings, 2),
            round(total_lost, 2),
            status='COMPLETED',
        )
        return session

    def place_single_bet(self, gambler_id, session_id, strategy_id, amount, probability, current_stake, min_bet=None, max_bet=None):
        bet = self.place_bet(amount, probability, current_stake, min_bet, max_bet)
        bet, new_stake = self.settle_bet(bet)
        self.session_service.add_bet_record(session_id, gambler_id, strategy_id, bet)
        return bet, new_stake

betting_service = BettingService()