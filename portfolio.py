#!/usr/bin/env python3
"""
Multi-Chain Portfolio Tracker - Track your crypto portfolio across chains
Supports BTC, ETH, SOL, and major tokens

BTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9
"""
import json
import urllib.request
import sys
from datetime import datetime

# Major coins to track
TRACKED_COINS = {
    'BTC': 'bitcoin',
    'ETH': 'ethereum', 
    'SOL': 'solana',
    'XRP': 'ripple',
    'ADA': 'cardano',
    'DOGE': 'dogecoin',
    'DOT': 'polkadot',
    'AVAX': 'avalanche-2',
    'MATIC': 'matic-network',
    'LINK': 'chainlink',
}

def get_prices():
    """Fetch current prices for all tracked coins"""
    coin_ids = ','.join(TRACKED_COINS.values())
    url = f"https://api.coingecko.com/api/v3/simple/price?ids={coin_ids}&vs_currencies=usd&include_24hr_change=true"
    req = urllib.request.Request(url, headers={'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=15) as response:
        return json.loads(response.read())

def get_market_data():
    """Fetch market data for top coins"""
    url = "https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&order=market_cap_desc&per_page=20&page=1&sparkline=false"
    req = urllib.request.Request(url, headers={'Accept': 'application/json'})
    with urllib.request.urlopen(req, timeout=15) as response:
        return json.loads(response.read())

def display_portfolio(prices, market_data):
    """Display portfolio analysis"""
    print("=" * 70)
    print("MULTI-CHAIN PORTFOLIO TRACKER")
    print(f"Updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 70)
    
    print(f"\n{'Symbol':<8} {'Price':>12} {'24h Change':>12} {'Market Cap':>15}")
    print("-" * 50)
    
    for coin in market_data[:15]:
        symbol = coin['symbol'].upper()
        price = coin['current_price']
        change = coin.get('price_change_percentage_24h', 0)
        mcap = coin['market_cap']
        
        # Format values
        if price >= 1:
            price_str = f"${price:,.2f}"
        else:
            price_str = f"${price:.4f}"
        
        mcap_str = f"${mcap/1e9:,.2f}B" if mcap >= 1e9 else f"${mcap/1e6:,.1f}M"
        change_str = f"{change:+.2f}%"
        
        indicator = "🟢" if change > 0 else "🔴" if change < 0 else "⚪"
        print(f"{symbol:<8} {price_str:>12} {indicator} {change_str:>10} {mcap_str:>15}")
    
    print(f"\nBTC Tips: 1KPUa9Njq86NJwmwqVmdjZ4oC8eHrXKqf9")

def main():
    try:
        prices = get_prices()
        market_data = get_market_data()
        display_portfolio(prices, market_data)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()
