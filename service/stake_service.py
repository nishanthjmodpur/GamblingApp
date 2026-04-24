from config.db import db

class StakeService:
    def __init__(self):
        self.connection = db.get_connection()
        self.cursor = self.connection.cursor()

    def record_stake_transaction(self, session_id, gambler_id, transaction_type, amount, balance_before, balance_after, bet_id, reason):
        query = '''INSERT INTO stake_transactions
            (session_id, gambler_id, transaction_type, amount, balance_before, balance_after, bet_id, reason)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)'''
        self.cursor.execute(
            query,
            (
                session_id,
                gambler_id,
                transaction_type,
                amount,
                balance_before,
                balance_after,
                bet_id,
                reason,
            ),
        )
        self.connection.commit()
        return self.cursor.lastrowid
    
    def get_stake_transactions(self, session_id):
        query = '''SELECT * FROM stake_transactions WHERE session_id = %s'''
        self.cursor.execute(query, (session_id,))
        return self.cursor.fetchall()

stake_service = StakeService()