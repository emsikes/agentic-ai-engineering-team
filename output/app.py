import gradio as gr
from accounts import Account, get_share_price

# Initialize a default account
default_account = Account("default_user")

def create_account(user_id):
    global default_account
    default_account = Account(user_id)
    return f"Account created for {user_id}"

def deposit(amount):
    if amount <= 0:
        return "Amount must be positive"
    default_account.deposit_funds(float(amount))
    return f"Deposited ${amount}. New balance: ${default_account.balance:.2f}"

def withdraw(amount):
    amount = float(amount)
    if amount <= 0:
        return "Amount must be positive"
    if default_account.withdraw_funds(amount):
        return f"Withdrew ${amount}. New balance: ${default_account.balance:.2f}"
    else:
        return f"Insufficient funds. Current balance: ${default_account.balance:.2f}"

def buy_shares(symbol, quantity):
    try:
        quantity = int(quantity)
        if quantity <= 0:
            return "Quantity must be positive"
        
        if default_account.buy_shares(symbol, quantity):
            return f"Bought {quantity} shares of {symbol} at ${get_share_price(symbol):.2f} per share. New balance: ${default_account.balance:.2f}"
        else:
            return f"Insufficient funds to buy {quantity} shares of {symbol}. Current balance: ${default_account.balance:.2f}"
    except ValueError:
        return "Quantity must be a number"

def sell_shares(symbol, quantity):
    try:
        quantity = int(quantity)
        if quantity <= 0:
            return "Quantity must be positive"
        
        if default_account.sell_shares(symbol, quantity):
            return f"Sold {quantity} shares of {symbol} at ${get_share_price(symbol):.2f} per share. New balance: ${default_account.balance:.2f}"
        else:
            holdings = default_account.get_holdings_report()
            current = holdings.get(symbol, 0)
            return f"Cannot sell {quantity} shares of {symbol}. You currently own {current} shares."
    except ValueError:
        return "Quantity must be a number"

def get_portfolio_value():
    value = default_account.get_portfolio_value()
    return f"Total portfolio value: ${value:.2f}"

def get_profit_loss():
    profit_loss = default_account.get_profit_or_loss()
    if profit_loss >= 0:
        return f"Profit: ${profit_loss:.2f}"
    else:
        return f"Loss: ${abs(profit_loss):.2f}"

def get_holdings():
    holdings = default_account.get_holdings_report()
    if not holdings:
        return "No holdings"
    
    result = "Current Holdings:\n"
    for symbol, quantity in holdings.items():
        price = get_share_price(symbol)
        value = price * quantity
        result += f"{symbol}: {quantity} shares at ${price:.2f} each, total value: ${value:.2f}\n"
    return result

def get_transactions():
    transactions = default_account.get_transaction_history()
    if not transactions:
        return "No transactions"
    
    result = "Transaction History:\n"
    for i, txn in enumerate(transactions, 1):
        if txn['type'] == 'deposit':
            result += f"{i}. Deposit: ${txn['amount']:.2f}\n"
        elif txn['type'] == 'withdrawal':
            result += f"{i}. Withdrawal: ${txn['amount']:.2f}\n"
        elif txn['type'] == 'buy':
            result += f"{i}. Buy: {txn['quantity']} shares of {txn['symbol']} at ${txn['price_per_share']:.2f}\n"
        elif txn['type'] == 'sell':
            result += f"{i}. Sell: {txn['quantity']} shares of {txn['symbol']} at ${txn['price_per_share']:.2f}\n"
    return result

def get_share_price_info(symbol):
    price = get_share_price(symbol)
    if price == 0:
        return f"No price information available for {symbol}"
    return f"Current price of {symbol}: ${price:.2f}"

# Create Gradio Interface
with gr.Blocks(title="Trading Platform Demo") as demo:
    gr.Markdown("# Simple Trading Platform")
    
    with gr.Tab("Account Management"):
        with gr.Group():
            gr.Markdown("### Create Account")
            user_id_input = gr.Textbox(label="User ID")
            create_btn = gr.Button("Create Account")
            create_output = gr.Textbox(label="Result")
            create_btn.click(create_account, inputs=user_id_input, outputs=create_output)
        
        with gr.Group():
            gr.Markdown("### Deposit Funds")
            deposit_input = gr.Number(label="Amount")
            deposit_btn = gr.Button("Deposit")
            deposit_output = gr.Textbox(label="Result")
            deposit_btn.click(deposit, inputs=deposit_input, outputs=deposit_output)
        
        with gr.Group():
            gr.Markdown("### Withdraw Funds")
            withdraw_input = gr.Number(label="Amount")
            withdraw_btn = gr.Button("Withdraw")
            withdraw_output = gr.Textbox(label="Result")
            withdraw_btn.click(withdraw, inputs=withdraw_input, outputs=withdraw_output)
    
    with gr.Tab("Trading"):
        with gr.Group():
            gr.Markdown("### Check Share Price")
            price_symbol_input = gr.Textbox(label="Symbol", placeholder="AAPL, TSLA, GOOGL")
            price_check_btn = gr.Button("Check Price")
            price_output = gr.Textbox(label="Price Info")
            price_check_btn.click(get_share_price_info, inputs=price_symbol_input, outputs=price_output)
        
        with gr.Group():
            gr.Markdown("### Buy Shares")
            buy_symbol_input = gr.Textbox(label="Symbol", placeholder="AAPL, TSLA, GOOGL")
            buy_quantity_input = gr.Number(label="Quantity", precision=0)
            buy_btn = gr.Button("Buy Shares")
            buy_output = gr.Textbox(label="Result")
            buy_btn.click(buy_shares, inputs=[buy_symbol_input, buy_quantity_input], outputs=buy_output)
        
        with gr.Group():
            gr.Markdown("### Sell Shares")
            sell_symbol_input = gr.Textbox(label="Symbol", placeholder="AAPL, TSLA, GOOGL")
            sell_quantity_input = gr.Number(label="Quantity", precision=0)
            sell_btn = gr.Button("Sell Shares")
            sell_output = gr.Textbox(label="Result")
            sell_btn.click(sell_shares, inputs=[sell_symbol_input, sell_quantity_input], outputs=sell_output)
    
    with gr.Tab("Portfolio"):
        with gr.Group():
            gr.Markdown("### Portfolio Overview")
            portfolio_btn = gr.Button("Get Portfolio Value")
            portfolio_output = gr.Textbox(label="Portfolio Value")
            portfolio_btn.click(get_portfolio_value, inputs=None, outputs=portfolio_output)
            
            profit_btn = gr.Button("Get Profit/Loss")
            profit_output = gr.Textbox(label="Profit/Loss")
            profit_btn.click(get_profit_loss, inputs=None, outputs=profit_output)
            
            holdings_btn = gr.Button("Get Holdings")
            holdings_output = gr.Textbox(label="Holdings", lines=10)
            holdings_btn.click(get_holdings, inputs=None, outputs=holdings_output)
            
            transactions_btn = gr.Button("Get Transaction History")
            transactions_output = gr.Textbox(label="Transactions", lines=15)
            transactions_btn.click(get_transactions, inputs=None, outputs=transactions_output)

# Launch the demo
if __name__ == "__main__":
    demo.launch()