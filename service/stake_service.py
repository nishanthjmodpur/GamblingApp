from config.db import db

class StakeService:
    def __init__(self):
        self.connection = db.get_connection()
        self.cursor = self.connection.cursor()

    def create_session(self, gambler_id, initial_stake):
        query = '''INSERT INTO sessions (gambler_id, initial_stake, final_stake)
                   VALUES (%s, %s, %s)'''
        self.cursor.execute(query, (gambler_id, initial_stake, initial_stake))
        self.connection.commit()
        return self.cursor.lastrowid
    
    def get_session(self, session_id):
        query = '''SELECT * FROM sessions WHERE id = %s'''
        self.cursor.execute(query, (session_id,))
        result = self.cursor.fetchone()
        if result:
            print(f"Session: {result}")
            return True
        else:
            print("Session not found.")
            return False
    
    def end_session(self, session_id, final_stake, end_reason):
        if not self.get_session(session_id):
            return False
        query = '''UPDATE sessions SET final_stake = %s, end_reason = %s, status = 'ENDED_MANUAL', is_active = FALSE
                   WHERE id = %s'''
        self.cursor.execute(query, (final_stake, end_reason, session_id))
        self.connection.commit()
        return True
    
    def update_session(self, session_id, final_stake):
        if not self.get_session(session_id):
            return False
        query = '''UPDATE sessions SET final_stake = %s, updated_at = CURRENT_TIMESTAMP
                   WHERE id = %s'''
        self.cursor.execute(query, (final_stake, session_id))
        self.connection.commit()
        return True
    
    def get_active_sessions_for_gambler(self, gambler_id):
        if not self.get_session(gambler_id):
            return False
        query = '''SELECT * FROM sessions WHERE gambler_id = %s AND is_active = TRUE'''
        self.cursor.execute(query, (gambler_id,))
        return self.cursor.fetchall()

    def record_stake_transaction(self, session_id, gambler_id, transaction_type, amount, balance_before, balance_after, bet_id, reason):
        if not self.get_session(gambler_id):
            return False
        if not self.get_session(session_id):
            return False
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
        if not self.get_session(session_id):
            return False
        query = '''SELECT * FROM stake_transactions WHERE session_id = %s'''
        self.cursor.execute(query, (session_id,))
        return self.cursor.fetchall()

stake_service = StakeService()