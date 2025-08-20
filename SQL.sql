-- tables.sql

-- Drop tables if they exist to start with a clean slate
DROP TABLE IF EXISTS transactions;
DROP TABLE IF EXISTS assets;
DROP TABLE IF EXISTS asset_classes;
DROP TABLE IF EXISTS accounts;
DROP TABLE IF EXISTS users;

-- Create users table
CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    username VARCHAR(50) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Create accounts table
CREATE TABLE accounts (
    account_id SERIAL PRIMARY KEY,
    user_id INT REFERENCES users(user_id),
    account_name VARCHAR(100) NOT NULL,
    account_type VARCHAR(50)
);

-- Create asset_classes table
CREATE TABLE asset_classes (
    asset_class_id SERIAL PRIMARY KEY,
    class_name VARCHAR(50) UNIQUE NOT NULL
);

-- Create assets table
CREATE TABLE assets (
    asset_id SERIAL PRIMARY KEY,
    asset_class_id INT REFERENCES asset_classes(asset_class_id),
    ticker_symbol VARCHAR(20) UNIQUE NOT NULL,
    company_name VARCHAR(255),
    current_price NUMERIC(15, 2) -- This would be updated by a data pipeline
);

-- Create transactions table
CREATE TABLE transactions (
    transaction_id SERIAL PRIMARY KEY,
    account_id INT REFERENCES accounts(account_id),
    asset_id INT REFERENCES assets(asset_id),
    transaction_type VARCHAR(20) NOT NULL, -- 'buy', 'sell', 'dividend'
    transaction_date DATE NOT NULL,
    quantity NUMERIC(15, 5),
    price_per_unit NUMERIC(15, 2),
    total_amount NUMERIC(15, 2)
);

-- Insert some initial data for testing
INSERT INTO users (username, email) VALUES ('john_doe', 'john.doe@example.com');
INSERT INTO accounts (user_id, account_name, account_type) VALUES (1, 'Brokerage Account', 'Brokerage');
INSERT INTO asset_classes (class_name) VALUES ('Equities'), ('Fixed Income'), ('Crypto');
INSERT INTO assets (asset_class_id, ticker_symbol, company_name, current_price) VALUES
(1, 'AAPL', 'Apple Inc.', 170.00),
(1, 'GOOGL', 'Alphabet Inc.', 135.00),
(3, 'BTC', 'Bitcoin', 42000.00);