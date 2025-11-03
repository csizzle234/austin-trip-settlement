# Austin Trip Expense Settlement Calculator

A Python script to calculate fair expense splits for group trips and generate optimized settlement plans.

## Features

- ✅ Splits expenses equally among participants
- ✅ Accounts for pre-trip payments
- ✅ Generates optimized settlement plan (minimum transactions)
- ✅ Detailed markdown report with full transparency
- ✅ Handles intermediary payments (collecting/paying on behalf of others)

## Usage

```bash
python3 settlement_calculator.py
```

This will:
1. Read expenses from the CSV file
2. Calculate individual balances
3. Generate an optimized settlement plan
4. Output a detailed report to `settlement_report.md`

## Files

- `settlement_calculator.py` - Main calculator script
- `Expenses 2a0d1ab5e7e981368ba2f3e56c3fc791_all.csv` - Expense data
- `expensesPrompt.md` - Original problem description
- `settlement_report.md` - Generated settlement report (output)

## Requirements

- Python 3.6+
- Standard library only (no external dependencies)

## How It Works

1. **Parse Data**: Reads expenses and pre-trip payments
2. **Calculate Shares**: Splits each expense equally among participants
3. **Net Balances**: Calculates who owes whom after accounting for payments made
4. **Optimize**: Uses greedy algorithm to minimize number of transactions
5. **Report**: Generates detailed markdown with complete transparency

## Example Output

The script generates a comprehensive report showing:
- Summary of total expenses
- Individual breakdowns with action items
- Complete list of all expenses each person participated in
- Adjusted settlement plan (if there are intermediaries)
- Clear payment instructions for everyone

## License

MIT

