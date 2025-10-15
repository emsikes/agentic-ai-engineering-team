from typing import List, Dict

class Account:
    def __init__(self, user_id: str) -> None:
        """
        Initializes an account for a given user identified by user_id.
        
        :param user_id: Unique identifier for the user.
        """
        self.user_id = user_id
        self.balance = 0.0
        self.initial_deposit = 0.0
        self.holdings: Dict[str, int] = {}  # dict to track stocks owned
        self.transactions: List[Dict] = []  # list to track transaction history

    def deposit_funds(self, amount: float) -> None:
        """
        Deposit funds into the user's account.
        
        :param amount: The amount to deposit.
        """
        self.balance += amount
        self.initial_deposit += amount
        self.transactions.append({'type': 'deposit', 'amount': amount})
    
    def withdraw_funds(self, amount: float) -> bool:
        """
        Withdraw funds from the user's account if funds are sufficient.
        
        :param amount: The amount to withdraw.
        :return: A boolean indicating success or failure of withdrawal.
        """
        if amount <= self.balance:
            self.balance -= amount
            self.transactions.append({'type': 'withdrawal', 'amount': amount})
            return True
        else:
            return False

    def buy_shares(self, symbol: str, quantity: int) -> bool:
        """
        Record a purchase of shares, assuming sufficient funds.
        
        :param symbol: The stock symbol.
        :param quantity: The number of shares to buy.
        :return: A boolean indicating success or failure of the purchase.
        """
        price_per_share = get_share_price(symbol)
        total_cost = price_per_share * quantity
        
        if total_cost <= self.balance:
            self.balance -= total_cost
            self.holdings[symbol] = self.holdings.get(symbol, 0) + quantity
            self.transactions.append({
                'type': 'buy', 
                'symbol': symbol, 
                'quantity': quantity, 
                'price_per_share': price_per_share
            })
            return True
        else:
            return False

    def sell_shares(self, symbol: str, quantity: int) -> bool:
        """
        Record the sale of shares, assuming sufficient shares are owned.
        
        :param symbol: The stock symbol.
        :param quantity: The number of shares to sell.
        :return: A boolean indicating success or failure of the sale.
        """
        if symbol in self.holdings and self.holdings[symbol] >= quantity:
            price_per_share = get_share_price(symbol)
            self.holdings[symbol] -= quantity
            
            # Remove the symbol from holdings if quantity is zero
            if self.holdings[symbol] == 0:
                del self.holdings[symbol]
                
            total_revenue = price_per_share * quantity
            self.balance += total_revenue
            self.transactions.append({
                'type': 'sell', 
                'symbol': symbol, 
                'quantity': quantity, 
                'price_per_share': price_per_share
            })
            return True
        else:
            return False

    def get_portfolio_value(self, get_share_price_func=None) -> float:
        """
        Calculate the total value of the user's portfolio.
        
        :param get_share_price_func: Function to get the current price of a share.
        :return: Total portfolio value.
        """
        if get_share_price_func is None:
            get_share_price_func = get_share_price
            
        total_value = self.balance
        for symbol, quantity in self.holdings.items():
            total_value += get_share_price_func(symbol) * quantity
        return total_value

    def get_profit_or_loss(self, get_share_price_func=None) -> float:
        """
        Calculate the profit or loss from the initial deposit.
        
        :param get_share_price_func: Function to get the current price of a share.
        :return: Profit (positive) or loss (negative) amount.
        """
        current_value = self.get_portfolio_value(get_share_price_func)
        return current_value - self.initial_deposit

    def get_holdings_report(self) -> Dict[str, int]:
        """
        Report the current holdings of the user.
        
        :return: A dictionary representing the user's current stock holdings.
        """
        return self.holdings

    def get_transaction_history(self) -> List[Dict]:
        """
        List all transactions made by the user over time.
        
        :return: A list of all transactions.
        """
        return self.transactions

def get_share_price(symbol: str) -> float:
    """
    Returns fixed prices for specific stock symbols.
    
    :param symbol: The stock symbol for which the price is requested.
    :return: The price of the given stock symbol.
    """
    prices = {
        "AAPL": 150.0,
        "TSLA": 700.0,
        "GOOGL": 2800.0
    }
    return prices.get(symbol, 0.0)