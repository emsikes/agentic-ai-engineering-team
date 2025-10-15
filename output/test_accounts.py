import unittest
from unittest.mock import patch, MagicMock
from accounts import Account, get_share_price

class TestAccount(unittest.TestCase):
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.account = Account("test_user")

    def test_account_initialization(self):
        """Test the initialization of an Account object."""
        self.assertEqual(self.account.user_id, "test_user")
        self.assertEqual(self.account.balance, 0.0)
        self.assertEqual(self.account.initial_deposit, 0.0)
        self.assertEqual(self.account.holdings, {})
        self.assertEqual(self.account.transactions, [])

    def test_deposit_funds(self):
        """Test depositing funds into an account."""
        self.account.deposit_funds(1000.0)
        self.assertEqual(self.account.balance, 1000.0)
        self.assertEqual(self.account.initial_deposit, 1000.0)
        
        # Test multiple deposits
        self.account.deposit_funds(500.0)
        self.assertEqual(self.account.balance, 1500.0)
        self.assertEqual(self.account.initial_deposit, 1500.0)
        
        # Check transactions
        self.assertEqual(len(self.account.transactions), 2)
        self.assertEqual(self.account.transactions[0]['type'], 'deposit')
        self.assertEqual(self.account.transactions[0]['amount'], 1000.0)
        self.assertEqual(self.account.transactions[1]['type'], 'deposit')
        self.assertEqual(self.account.transactions[1]['amount'], 500.0)

    def test_withdraw_funds_success(self):
        """Test successful withdrawal of funds."""
        self.account.deposit_funds(1000.0)
        result = self.account.withdraw_funds(500.0)
        
        self.assertTrue(result)
        self.assertEqual(self.account.balance, 500.0)
        
        # Check transaction was recorded
        self.assertEqual(len(self.account.transactions), 2)
        self.assertEqual(self.account.transactions[1]['type'], 'withdrawal')
        self.assertEqual(self.account.transactions[1]['amount'], 500.0)

    def test_withdraw_funds_insufficient_balance(self):
        """Test withdrawal attempt with insufficient balance."""
        self.account.deposit_funds(100.0)
        result = self.account.withdraw_funds(200.0)
        
        self.assertFalse(result)
        self.assertEqual(self.account.balance, 100.0)
        
        # Check no transaction was recorded for the failed withdrawal
        self.assertEqual(len(self.account.transactions), 1)

    def test_buy_shares_success(self):
        """Test successful purchase of shares."""
        self.account.deposit_funds(10000.0)
        
        with patch('accounts.get_share_price', return_value=150.0):
            result = self.account.buy_shares('AAPL', 10)
            
            self.assertTrue(result)
            self.assertEqual(self.account.balance, 8500.0)  # 10000 - (150 * 10)
            self.assertEqual(self.account.holdings['AAPL'], 10)
            
            # Check transaction was recorded
            self.assertEqual(len(self.account.transactions), 2)
            self.assertEqual(self.account.transactions[1]['type'], 'buy')
            self.assertEqual(self.account.transactions[1]['symbol'], 'AAPL')
            self.assertEqual(self.account.transactions[1]['quantity'], 10)
            self.assertEqual(self.account.transactions[1]['price_per_share'], 150.0)

    def test_buy_shares_insufficient_funds(self):
        """Test purchase attempt with insufficient funds."""
        self.account.deposit_funds(100.0)
        
        with patch('accounts.get_share_price', return_value=150.0):
            result = self.account.buy_shares('AAPL', 10)
            
            self.assertFalse(result)
            self.assertEqual(self.account.balance, 100.0)
            self.assertEqual(self.account.holdings.get('AAPL', 0), 0)
            
            # Check no transaction was recorded
            self.assertEqual(len(self.account.transactions), 1)

    def test_buy_additional_shares(self):
        """Test buying additional shares of already owned stock."""
        self.account.deposit_funds(10000.0)
        
        with patch('accounts.get_share_price', return_value=150.0):
            self.account.buy_shares('AAPL', 10)
            result = self.account.buy_shares('AAPL', 5)
            
            self.assertTrue(result)
            self.assertEqual(self.account.balance, 7750.0)  # 10000 - (150 * 10) - (150 * 5)
            self.assertEqual(self.account.holdings['AAPL'], 15)

    def test_sell_shares_success(self):
        """Test successful sale of shares."""
        self.account.deposit_funds(10000.0)
        
        # First buy some shares
        with patch('accounts.get_share_price', return_value=150.0):
            self.account.buy_shares('AAPL', 10)
        
        # Then sell some shares
        with patch('accounts.get_share_price', return_value=200.0):
            result = self.account.sell_shares('AAPL', 5)
            
            self.assertTrue(result)
            self.assertEqual(self.account.balance, 9500.0)  # 8500 + (200 * 5)
            self.assertEqual(self.account.holdings['AAPL'], 5)
            
            # Check transaction was recorded
            self.assertEqual(len(self.account.transactions), 3)
            self.assertEqual(self.account.transactions[2]['type'], 'sell')
            self.assertEqual(self.account.transactions[2]['symbol'], 'AAPL')
            self.assertEqual(self.account.transactions[2]['quantity'], 5)
            self.assertEqual(self.account.transactions[2]['price_per_share'], 200.0)

    def test_sell_shares_insufficient_holdings(self):
        """Test selling more shares than owned."""
        self.account.deposit_funds(10000.0)
        
        with patch('accounts.get_share_price', return_value=150.0):
            self.account.buy_shares('AAPL', 5)
            
        with patch('accounts.get_share_price', return_value=200.0):
            result = self.account.sell_shares('AAPL', 10)
            
            self.assertFalse(result)
            self.assertEqual(self.account.balance, 9250.0)  # 10000 - (150 * 5)
            self.assertEqual(self.account.holdings['AAPL'], 5)
            
            # Check no sell transaction was recorded
            self.assertEqual(len(self.account.transactions), 2)

    def test_sell_nonexistent_shares(self):
        """Test selling shares that are not owned."""
        result = self.account.sell_shares('TSLA', 5)
        
        self.assertFalse(result)
        self.assertEqual(self.account.balance, 0.0)
        
        # Check no transaction was recorded
        self.assertEqual(len(self.account.transactions), 0)

    def test_sell_all_shares(self):
        """Test selling all shares of a particular stock."""
        self.account.deposit_funds(10000.0)
        
        with patch('accounts.get_share_price', return_value=150.0):
            self.account.buy_shares('AAPL', 10)
        
        with patch('accounts.get_share_price', return_value=200.0):
            result = self.account.sell_shares('AAPL', 10)
            
            self.assertTrue(result)
            self.assertEqual(self.account.balance, 10500.0)  # 8500 + (200 * 10)
            self.assertNotIn('AAPL', self.account.holdings)  # Symbol should be removed

    def test_get_portfolio_value_empty(self):
        """Test calculating portfolio value with no holdings."""
        value = self.account.get_portfolio_value()
        self.assertEqual(value, 0.0)

    def test_get_portfolio_value_with_holdings(self):
        """Test calculating portfolio value with holdings."""
        self.account.deposit_funds(10000.0)
        
        # Mock holdings and share prices
        self.account.holdings = {'AAPL': 10, 'TSLA': 5}
        self.account.balance = 5000.0
        
        mock_get_price = MagicMock(side_effect=lambda symbol: 150.0 if symbol == 'AAPL' else 700.0)
        
        value = self.account.get_portfolio_value(mock_get_price)
        expected = 5000.0 + (10 * 150.0) + (5 * 700.0)
        self.assertEqual(value, expected)

    def test_get_profit_or_loss_no_change(self):
        """Test profit/loss calculation with no change in value."""
        self.account.deposit_funds(1000.0)
        profit = self.account.get_profit_or_loss()
        self.assertEqual(profit, 0.0)

    def test_get_profit_or_loss_profit(self):
        """Test profit calculation after price increase."""
        self.account.deposit_funds(1000.0)
        
        # Buy shares
        with patch('accounts.get_share_price', return_value=100.0):
            self.account.buy_shares('TSLA', 5)  # 500 spent
        
        # Share price increases
        mock_get_price = MagicMock(return_value=150.0)
        
        # Calculate profit
        profit = self.account.get_profit_or_loss(mock_get_price)
        expected = (self.account.balance + (5 * 150.0)) - 1000.0
        self.assertEqual(profit, expected)
        self.assertGreater(profit, 0)

    def test_get_profit_or_loss_loss(self):
        """Test loss calculation after price decrease."""
        self.account.deposit_funds(1000.0)
        
        # Buy shares
        with patch('accounts.get_share_price', return_value=100.0):
            self.account.buy_shares('TSLA', 5)  # 500 spent
        
        # Share price decreases
        mock_get_price = MagicMock(return_value=50.0)
        
        # Calculate loss
        loss = self.account.get_profit_or_loss(mock_get_price)
        expected = (self.account.balance + (5 * 50.0)) - 1000.0
        self.assertEqual(loss, expected)
        self.assertLess(loss, 0)

    def test_get_holdings_report(self):
        """Test getting a report of current holdings."""
        # Set up some holdings
        self.account.holdings = {'AAPL': 10, 'TSLA': 5}
        
        report = self.account.get_holdings_report()
        self.assertEqual(report, {'AAPL': 10, 'TSLA': 5})

    def test_get_transaction_history(self):
        """Test getting transaction history."""
        # Set up some transactions
        self.account.deposit_funds(1000.0)
        with patch('accounts.get_share_price', return_value=150.0):
            self.account.buy_shares('AAPL', 5)
        
        history = self.account.get_transaction_history()
        self.assertEqual(len(history), 2)
        self.assertEqual(history[0]['type'], 'deposit')
        self.assertEqual(history[1]['type'], 'buy')

class TestGetSharePrice(unittest.TestCase):
    """Test the get_share_price function."""
    
    def test_known_symbols(self):
        """Test price retrieval for known symbols."""
        self.assertEqual(get_share_price('AAPL'), 150.0)
        self.assertEqual(get_share_price('TSLA'), 700.0)
        self.assertEqual(get_share_price('GOOGL'), 2800.0)
    
    def test_unknown_symbol(self):
        """Test price retrieval for unknown symbol."""
        self.assertEqual(get_share_price('UNKNOWN'), 0.0)

if __name__ == '__main__':
    unittest.main()