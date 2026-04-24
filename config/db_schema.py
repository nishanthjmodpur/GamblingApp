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

def create_session_table():
    query = '''CREATE TABLE IF NOT EXISTS sessions (
        id INT AUTO_INCREMENT PRIMARY KEY,
        gambler_id INT NOT NULL,
        status VARCHAR(30) DEFAULT 'INITIALIZED',
        start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        end_time TIMESTAMP NULL,
        end_reason VARCHAR(255) NULL,
        games_played INT DEFAULT 0,
        total_pause_seconds INT DEFAULT 0,
        total_bets INT DEFAULT 0,
        total_wins INT DEFAULT 0,
        total_losses INT DEFAULT 0,
        total_winnings DECIMAL(10, 2) DEFAULT 0,
        total_lost DECIMAL(10, 2) DEFAULT 0,
        initial_stake DECIMAL(10, 2) NOT NULL,
        final_stake DECIMAL(10, 2) NOT NULL,
        is_active BOOLEAN DEFAULT TRUE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        FOREIGN KEY (gambler_id) REFERENCES gamblers(id) ON DELETE CASCADE
    );'''
    cursor.execute(query)


def create_stake_transactions_table():
    query = '''CREATE TABLE IF NOT EXISTS stake_transactions (
        id INT AUTO_INCREMENT PRIMARY KEY,
        session_id INT NOT NULL,
        gambler_id INT NOT NULL,
        transaction_type VARCHAR(30) NOT NULL,
        amount DECIMAL(10, 2) NOT NULL,
        balance_before DECIMAL(10, 2) NOT NULL,
        balance_after DECIMAL(10, 2) NOT NULL,
        bet_id INT NULL,
        reason VARCHAR(255) NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (session_id) REFERENCES sessions(id) ON DELETE CASCADE,
        FOREIGN KEY (gambler_id) REFERENCES gamblers(id) ON DELETE CASCADE
    );'''
    cursor.execute(query)


def create_game_records_table():
    query = '''CREATE TABLE IF NOT EXISTS game_records (
        id INT AUTO_INCREMENT PRIMARY KEY,
        session_id INT NOT NULL,
        gambler_id INT NOT NULL,
        bet_amount DECIMAL(10, 2) NOT NULL,
        outcome VARCHAR(20) NOT NULL,
        stake_before DECIMAL(10, 2) NOT NULL,
        stake_after DECIMAL(10, 2) NOT NULL,
        duration_seconds INT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (session_id) REFERENCES sessions(id) ON DELETE CASCADE,
        FOREIGN KEY (gambler_id) REFERENCES gamblers(id) ON DELETE CASCADE
    );'''
    cursor.execute(query)


def create_pause_records_table():
    query = '''CREATE TABLE IF NOT EXISTS pause_records (
        id INT AUTO_INCREMENT PRIMARY KEY,
        session_id INT NOT NULL,
        gambler_id INT NOT NULL,
        reason VARCHAR(255) NULL,
        pause_started_at TIMESTAMP NOT NULL,
        pause_ended_at TIMESTAMP NULL,
        duration_seconds INT DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (session_id) REFERENCES sessions(id) ON DELETE CASCADE,
        FOREIGN KEY (gambler_id) REFERENCES gamblers(id) ON DELETE CASCADE
    );'''
    cursor.execute(query)

def create_bet_table():
    query = '''CREATE TABLE IF NOT EXISTS bets (
        id INT AUTO_INCREMENT PRIMARY KEY,
        session_id INT NOT NULL,
        gambler_id INT NOT NULL,
        strategy_id INT NOT NULL,
        bet_amount DECIMAL(10, 2) NOT NULL,
        win_probability DECIMAL(5, 2) NOT NULL,
        odds_value DECIMAL(10, 2) NOT NULL,
        odds_type VARCHAR(20) NOT NULL,
        stake_before DECIMAL(10, 2) NOT NULL,
        stake_after DECIMAL(10, 2) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        FOREIGN KEY (session_id) REFERENCES sessions(id) ON DELETE CASCADE,
        FOREIGN KEY (gambler_id) REFERENCES gamblers(id) ON DELETE CASCADE,
        FOREIGN KEY (strategy_id) REFERENCES betting_strategies(id) ON DELETE CASCADE
    );'''
    cursor.execute(query)

def create_betting_strategies_table():
    query = '''CREATE TABLE IF NOT EXISTS betting_strategies (
        id INT AUTO_INCREMENT PRIMARY KEY,
        strategy_code VARCHAR(50) NOT NULL UNIQUE,
        strategy_name VARCHAR(50) NOT NULL UNIQUE,
        description TEXT NULL,
        is_progressive BOOLEAN DEFAULT FALSE,
        is_active BOOLEAN DEFAULT TRUE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
    );'''
    cursor.execute(query)

def create_game_records_table():
    query = '''CREATE TABLE IF NOT EXISTS game_records (
        id INT AUTO_INCREMENT PRIMARY KEY,
        session_id INT NOT NULL,
        gambler_id INT NOT NULL,
        bet_amount DECIMAL(10, 2) NOT NULL,
        outcome VARCHAR(20) NOT NULL,
        stake_before DECIMAL(10, 2) NOT NULL,
        stake_after DECIMAL(10, 2) NOT NULL,
        duration_seconds INT NOT NULL,
        payout DECIMAL(10, 2) NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
        FOREIGN KEY (session_id) REFERENCES sessions(id) ON DELETE CASCADE,
        FOREIGN KEY (gambler_id) REFERENCES gamblers(id) ON DELETE CASCADE
    );'''
    cursor.execute(query)


def create_all_tables():
    create_gamblers_table()
    create_betting_preferences_table()
    create_session_table()
    create_stake_transactions_table()
    create_game_records_table()
    create_pause_records_table()
    create_bet_table()
    create_betting_strategies_table()
    db.get_connection().commit()