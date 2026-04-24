import random
from models.bet import Bet
from models.betting_session import BettingSession
from config.db import db

class BettingService:
    def __init__(self, min_bet_limit=1, max_bet_limit=10000):
        self.min_bet_limit = min_bet_limit
        self.max_bet_limit = max_bet_limit
        self.connection = db.get_connection()
        self.cursor = self.connection.cursor()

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

    def get_strategy_id(self, strategy_name):
        query = "SELECT id FROM betting_strategies WHERE strategy_code = %s"
        self.cursor.execute(query, (strategy_name,))
        result = self.cursor.fetchone()
        if result:
            return result[0]

        insert_query = '''INSERT INTO betting_strategies
            (strategy_code, strategy_name, description, is_progressive)
            VALUES (%s, %s, %s, %s)'''
        self.cursor.execute(insert_query, (strategy_name, strategy_name, f"Auto-created strategy {strategy_name}", True))
        self.connection.commit()
        return self.cursor.lastrowid

    def create_session_record(self, gambler_id, strategy_id, initial_stake):
        query = '''INSERT INTO sessions
            (gambler_id, status, initial_stake, final_stake)
            VALUES (%s, %s, %s, %s)'''
        self.cursor.execute(query, (gambler_id, 'ACTIVE', initial_stake, initial_stake))
        self.connection.commit()
        return self.cursor.lastrowid

    def update_session_record(self, session_id, final_stake, total_bets, total_wins, total_losses, total_winnings, total_lost, status='ENDED'):
        query = '''UPDATE sessions SET
            final_stake = %s,
            total_bets = %s,
            total_wins = %s,
            total_losses = %s,
            total_winnings = %s,
            total_lost = %s,
            status = %s,
            end_time = CURRENT_TIMESTAMP,
            updated_at = CURRENT_TIMESTAMP
            WHERE id = %s'''
        self.cursor.execute(query, (final_stake, total_bets, total_wins, total_losses, total_winnings, total_lost, status, session_id))
        self.connection.commit()

    def add_bet_record(self, session_id, gambler_id, strategy_id, bet):
        query = '''INSERT INTO bets
            (session_id, gambler_id, strategy_id, bet_amount, win_probability, odds_value, odds_type, stake_before, stake_after)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)'''
        self.cursor.execute(
            query,
            (
                session_id,
                gambler_id,
                strategy_id,
                bet.amount,
                bet.probability,
                bet.odds,
                'PROBABILITY',
                bet.stake_before,
                bet.stake_after,
            ),
        )
        self.connection.commit()
        return self.cursor.lastrowid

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
        strategy_id = self.get_strategy_id(strategy_name)
        session_id = self.create_session_record(gambler_id, strategy_id, initial_stake)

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
            self.add_bet_record(session_id, gambler_id, strategy_id, bet)

            if bet.outcome == 'WIN':
                total_wins += 1
                total_winnings += bet.potential_win
            else:
                total_losses += 1
                total_lost += bet.amount

            if current_stake < (min_bet if min_bet is not None else self.min_bet_limit):
                break

        session.end(current_stake)
        self.update_session_record(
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

betting_service = BettingService()
