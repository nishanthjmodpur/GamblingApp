from config.db import db

cursor = db.get_connection().cursor()

def create_gamblers_table():
    query = '''CREATE TABLE IF NOT EXISTS gamblers (
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(50) NOT NULL UNIQUE,
        email VARCHAR(100) NOT NULL UNIQUE,
        full_name VARCHAR(100) NOT NULL,
        initial_stake DECIMAL(10, 2) NOT NULL,
        current_stake DECIMAL(10, 2) NOT NULL,
        win_threshold DECIMAL(10, 2) NOT NULL,
        loss_threshold DECIMAL(10, 2) NOT NULL,
        is_active BOOLEAN DEFAULT TRUE,
        total_bets INT DEFAULT 0,
        total_wins INT DEFAULT 0,
        total_losses INT DEFAULT 0,
        total_winnings DECIMAL(10, 2) DEFAULT 0,
        total_lost DECIMAL(10, 2) DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
    );'''
    cursor.execute(query)

def create_betting_preferences_table():
    query = '''CREATE TABLE IF NOT EXISTS betting_preferences (
        id INT AUTO_INCREMENT PRIMARY KEY,
        gambler_id INT NOT NULL,
        min_bet DECIMAL(10, 2) NOT NULL,
        max_bet DECIMAL(10, 2) NOT NULL,
        strategy VARCHAR(50) NOT NULL,
        auto_play BOOLEAN DEFAULT FALSE,
        session_limit INT DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        FOREIGN KEY (gambler_id) REFERENCES gamblers(id) ON DELETE CASCADE
    );'''
    cursor.execute(query)

def create_all_tables():
    create_gamblers_table()
    create_betting_preferences_table()
    db.get_connection().commit()