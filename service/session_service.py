from config.db import db

class SessionService:
    def __init__(self):
        self.connection = db.get_connection()
        self.cursor = self.connection.cursor()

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

    def get_session_summary(self, session_id):
        query = '''SELECT * FROM sessions WHERE id = %s'''
        self.cursor.execute(query, (session_id,))
        result = self.cursor.fetchone()
        if result:
            return result
        return None
