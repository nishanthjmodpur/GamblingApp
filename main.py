from config.db_schema import create_all_tables
from service.gambler_profile_service import gambler_profile_service
from service.stake_service import stake_service

if __name__ == "__main__":
    create_all_tables()
    gambler_id = gambler_profile_service.create_gambler_profile(email="john.doe@example.com", username="johndoe", full_name="John Doe", initial_stake=1000, win_threshold=2000, loss_threshold=500)
    gambler_profile_service.get_gambler_profile(gambler_id)
    betting_pref_id = gambler_profile_service.create_betting_preferences(gambler_id, min_bet_amount=10, max_bet_amount=100, strategy="conservative", auto_play=True, session_limit=5)
    gambler_profile_service.get_betting_preferences(gambler_id)