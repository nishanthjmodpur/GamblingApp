from config.db import db

cursor = db.get_connection().cursor()

class GamblerProfileService:
    def create_gambler_profile(self, username, full_name, email, initial_stake, win_threshold, loss_threshold):
        query = '''INSERT INTO gamblers (username, full_name, email, initial_stake, current_stake, win_threshold, loss_threshold)
                   VALUES (%s, %s, %s, %s, %s, %s, %s)'''
        cursor.execute(query, (username, full_name, email, initial_stake, initial_stake, win_threshold, loss_threshold))
        db.get_connection().commit()
        return cursor.lastrowid
    
    def get_gambler_profile(self, gambler_id):
        query = '''SELECT * FROM gamblers WHERE id = %s'''
        cursor.execute(query, (gambler_id,))
        result = cursor.fetchone()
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
        cursor.execute(query, (gambler_id,))
        db.get_connection().commit()
        return True
    
    def update_gambler_profile(self, gambler_id, username):
        if not self.get_gambler_profile(gambler_id):
            return False
        query = '''UPDATE gamblers SET username = %s WHERE id = %s'''
        cursor.execute(query, (username, gambler_id))
        db.get_connection().commit()
        return True

    def create_betting_preferences(self, gambler_id, min_bet_amount, max_bet_amount, strategy, auto_play, session_limit):
        if not self.get_gambler_profile(gambler_id):
            return False
        query = '''INSERT INTO betting_preferences (gambler_id, min_bet, max_bet, strategy, auto_play, session_limit)
                   VALUES (%s, %s, %s, %s, %s, %s)'''
        cursor.execute(query, (gambler_id, min_bet_amount, max_bet_amount, strategy, auto_play, session_limit))
        db.get_connection().commit()
        return cursor.lastrowid
    
    def get_betting_preferences(self, gambler_id):
        if not self.get_gambler_profile(gambler_id):
            return False
        query = '''SELECT * FROM betting_preferences WHERE gambler_id = %s'''
        cursor.execute(query, (gambler_id,))
        result = cursor.fetchone()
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
        cursor.execute(query, (gambler_id,))
        db.get_connection().commit()
        return True
    
    def update_betting_preferences(self, gambler_id, min_bet_amount, max_bet_amount, strategy, auto_play, session_limit):
        if not self.get_betting_preferences(gambler_id):
            return False
        query = '''UPDATE betting_preferences SET min_bet = %s, max_bet = %s, strategy = %s, auto_play = %s, session_limit = %s WHERE gambler_id = %s'''
        cursor.execute(query, (min_bet_amount, max_bet_amount, strategy, auto_play, session_limit, gambler_id))
        db.get_connection().commit()

gambler_profile_service = GamblerProfileService()