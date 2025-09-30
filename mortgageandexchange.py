# FINE3300 - Fall 2025 - Assignment 1
# Student: Delnaz Mohajer
# File: assignment1.py
# ----------------------------------------------------------
# Part 1: Mortgage Payment Calculator
# Part 2: Currency Exchange (CAD <-> USD)
# ----------------------------------------------------------

import math
import csv

# -------------------------------
# Part 1: Mortgage Payments Class
# -------------------------------

class MortgagePayment:
    def __init__(self, rate_percent, amortization_years):
        """
        Initialize with quoted annual interest rate (percent) 
        and amortization period (years).
        """
        self.rate_percent = rate_percent
        self.amortization_years = amortization_years

        # Convert quoted rate (semi-annual compounding) to effective monthly rate
        semi_annual_rate = (rate_percent / 100) / 2
        effective_annual = (1 + semi_annual_rate) ** 2 - 1
        self.monthly_rate = (1 + effective_annual) ** (1/12) - 1

    def pva_factor(self, r, n):
        """ Present Value of Annuity factor """
        return (1 - (1 + r) ** -n) / r

    def payments(self, principal):
        """
        Returns tuple:
        (monthly, semi-monthly, bi-weekly, weekly, rapid bi-weekly, rapid weekly)
        """
        years = self.amortization_years

        # Monthly
        n_months = years * 12
        pmt_monthly = principal / self.pva_factor(self.monthly_rate, n_months)

        # Semi-monthly (24/year)
        n_semi = years * 24
        semi_rate = (1 + self.monthly_rate) ** (1/2) - 1
        pmt_semi = principal / self.pva_factor(semi_rate, n_semi)

        # Bi-weekly (26/year)
        n_bi = years * 26
        bi_rate = (1 + self.monthly_rate) ** (12/26) - 1
        pmt_bi = principal / self.pva_factor(bi_rate, n_bi)

        # Weekly (52/year)
        n_week = years * 52
        week_rate = (1 + self.monthly_rate) ** (12/52) - 1
        pmt_week = principal / self.pva_factor(week_rate, n_week)

        # Rapid bi-weekly = half of monthly
        rapid_bi = pmt_monthly / 2

        # Rapid weekly = quarter of monthly
        rapid_week = pmt_monthly / 4

        return (pmt_monthly, pmt_semi, pmt_bi, pmt_week, rapid_bi, rapid_week)

# -------------------------------
# Part 2: Exchange Rates Class
# -------------------------------

class ExchangeRates:
    def __init__(self, filename):
        """
        Initialize with Bank of Canada exchange rate CSV file
        """
        self.df = pd.read_csv(filename)
        self._get_latest_rates()

    def _get_latest_rates(self):
        """Get the most recent USD/CAD rate from last row"""
        last_row = self.df.iloc[-1]
        usd_cad_rate = float(last_row['USD/CAD'])
        self.usd_to_cad = usd_cad_rate
        self.cad_to_usd = 1 / usd_cad_rate

    def convert(self, amount, from_currency, to_currency):
        """
        Convert between CAD and USD
        """
        from_currency = from_currency.upper()
        to_currency = to_currency.upper()

        if from_currency == "USD" and to_currency == "CAD":
            return amount * self.usd_to_cad
        elif from_currency == "CAD" and to_currency == "USD":
            return amount * self.cad_to_usd
        else:
            raise ValueError("Conversion not supported. Use CAD or USD.")

# -------------------------------
# Main Program
# -------------------------------

def main():
    print("----- Mortgage Payment Calculator -----")
    principal = float(input("Enter mortgage principal amount: "))
    rate = float(input("Enter quoted interest rate (percent): "))
    years = int(input("Enter amortization period (years): "))

    mortgage = MortgagePayment(rate, years)
    monthly, semi, bi, week, rapid_bi, rapid_week = mortgage.payments(principal)

    print(f"\nMonthly Payment: ${monthly:.2f}")
    print(f"Semi-monthly Payment: ${semi:.2f}")
    print(f"Bi-weekly Payment: ${bi:.2f}")
    print(f"Weekly Payment: ${week:.2f}")
    print(f"Rapid Bi-weekly Payment: ${rapid_bi:.2f}")
    print(f"Rapid Weekly Payment: ${rapid_week:.2f}")

    print("\n----- Currency Conversion -----")
    filename = input("Enter the CSV filename for exchange rates: ")
    exch = ExchangeRates(filename)

    amount = float(input("Enter amount to convert: "))
    from_curr = input("Enter from currency (CAD/USD): ")
    to_curr = input("Enter to currency (CAD/USD): ")

    converted = exch.convert(amount, from_curr, to_curr)
    print(f"{amount:.2f} {from_curr.upper()} = {converted:.2f} {to_curr.upper()}")

if __name__ == "__main__":
    main()
