from config.db import db

class GamblerProfileService:
    def __init__(self):
        self.connection = db.get_connection()
        self.cursor = self.connection.cursor()
    
    def create_gambler_profile(self, username, full_name, email, initial_stake, win_threshold, loss_threshold):
        query = '''INSERT INTO gamblers (username, full_name, email, initial_stake, current_stake, win_threshold, loss_threshold)
                   VALUES (%s, %s, %s, %s, %s, %s, %s)'''
        self.cursor.execute(query, (username, full_name, email, initial_stake, initial_stake, win_threshold, loss_threshold))
        self.connection.commit()
        return self.cursor.lastrowid
    
    def get_gambler_profile(self, gambler_id):
        query = '''SELECT * FROM gamblers WHERE id = %s'''
        self.cursor.execute(query, (gambler_id,))
        result = self.cursor.fetchone()
        if result:
            print(f"Gambler Profile: {result}")
            return True
        else:
            print("Gambler not found.")
            return False
    
    def delete_gambler_profile(self, gambler_id):
        if not self.get_gambler_profile(gambler_id):
            return False
        query = '''DELETE FROM gamblers WHERE id = %s'''
        self.cursor.execute(query, (gambler_id,))
        self.connection.commit()
        return True
    
    def update_gambler_profile(self, gambler_id, username):
        if not self.get_gambler_profile(gambler_id):
            return False
        query = '''UPDATE gamblers SET username = %s WHERE id = %s'''
        self.cursor.execute(query, (username, gambler_id))
        self.connection.commit()
        return True

    def create_betting_preferences(self, gambler_id, min_bet_amount, max_bet_amount, strategy, auto_play, session_limit):
        if not self.get_gambler_profile(gambler_id):
            return False
        query = '''INSERT INTO betting_preferences (gambler_id, min_bet, max_bet, strategy, auto_play, session_limit)
                   VALUES (%s, %s, %s, %s, %s, %s)'''
        self.cursor.execute(query, (gambler_id, min_bet_amount, max_bet_amount, strategy, auto_play, session_limit))
        self.connection.commit()
        return self.cursor.lastrowid
    
    def get_betting_preferences(self, gambler_id):
        if not self.get_gambler_profile(gambler_id):
            return False
        query = '''SELECT * FROM betting_preferences WHERE gambler_id = %s'''
        self.cursor.execute(query, (gambler_id,))
        result = self.cursor.fetchone()
        if result:
            print(f"Betting Preferences: {result}")
            return True
        else:
            print("Betting preferences not found.")
            return False
    
    def delete_betting_preferences(self, gambler_id):
        if not self.get_betting_preferences(gambler_id):
            return False
        query = '''DELETE FROM betting_preferences WHERE gambler_id = %s'''
        self.cursor.execute(query, (gambler_id,))
        self.connection.commit()
        return True
    
    def get_current_stake(self, gambler_id):
        query = '''SELECT current_stake FROM gamblers WHERE id = %s'''
        self.cursor.execute(query, (gambler_id,))
        result = self.cursor.fetchone()
        if result:
            return result[0]
        return None
    
    def update_current_stake(self, gambler_id, new_stake):
        query = '''UPDATE gamblers SET current_stake = %s WHERE id = %s'''
        self.cursor.execute(query, (new_stake, gambler_id))
        self.connection.commit()
        return True

gambler_profile_service = GamblerProfileService()