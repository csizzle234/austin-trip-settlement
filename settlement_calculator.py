#!/usr/bin/env python3
"""
Expense Settlement Calculator for Group Trips
Calculates fair splits and generates optimized settlement plan
"""

import csv
from decimal import Decimal, ROUND_HALF_UP
from collections import defaultdict
from typing import Dict, List, Tuple


def parse_amount(amount_str: str) -> Decimal:
    """Parse amount string, removing $ and commas"""
    cleaned = amount_str.strip().replace('$', '').replace(',', '')
    return Decimal(cleaned)


def parse_participants(participants_str: str) -> List[str]:
    """Parse comma-separated list of participants, stripping spaces"""
    return [name.strip() for name in participants_str.split(',')]


def load_expenses(filename: str) -> List[Dict]:
    """Load expenses from CSV file"""
    expenses = []
    with open(filename, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            expenses.append({
                'item': row['Item'],
                'amount': parse_amount(row['Amount']),
                'notes': row['Notes'],
                'who_paid': row['Who paid'].strip(),
                'participants': parse_participants(row['Who we splitting w'])
            })
    return expenses


def load_pre_trip_payments() -> Dict[str, Decimal]:
    """Load pre-trip payments data"""
    # Data from the markdown file
    payments = {
        'Sepehr': Decimal('942.95'),
        'Ravina': Decimal('942.95'),
        'Austin': Decimal('942.95'),
        'Prathyush': Decimal('942.95'),
        'Anjan': Decimal('942.95'),
        'Ishita': Decimal('283.24'),
        'Ari': Decimal('170.90'),
        'Maya': Decimal('942.95'),
        'Evan': Decimal('60.00'),
        'Kush': Decimal('283.24'),
        'Kara': Decimal('60.00')
    }
    return payments


def calculate_balances(expenses: List[Dict], pre_trip_payments: Dict[str, Decimal]) -> Tuple[Dict, Dict, Dict]:
    """
    Calculate what each person owes and paid
    Returns: (amount_owed, amount_paid, expense_details)
    """
    amount_owed = defaultdict(Decimal)
    amount_paid = defaultdict(Decimal)
    expense_details = defaultdict(list)
    
    for expense in expenses:
        item = expense['item']
        amount = expense['amount']
        who_paid = expense['who_paid']
        participants = expense['participants']
        
        # Calculate per-person share
        num_participants = len(participants)
        per_person_share = (amount / num_participants).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
        
        # Track who paid
        amount_paid[who_paid] += amount
        
        # Track what each participant owes
        for participant in participants:
            amount_owed[participant] += per_person_share
            expense_details[participant].append({
                'item': item,
                'share': per_person_share,
                'total': amount,
                'participants': num_participants
            })
    
    return dict(amount_owed), dict(amount_paid), dict(expense_details)


def calculate_net_balances(amount_owed: Dict, amount_paid: Dict, pre_trip_payments: Dict) -> Dict[str, Decimal]:
    """
    Calculate net balance for each person
    Positive = should receive money, Negative = owes money
    """
    all_people = set(amount_owed.keys()) | set(amount_paid.keys()) | set(pre_trip_payments.keys())
    net_balances = {}
    
    # Calculate total pre-trip payments (all went to Chirag)
    total_pre_payments = sum(pre_trip_payments.values())
    
    for person in all_people:
        paid = amount_paid.get(person, Decimal('0'))
        owed = amount_owed.get(person, Decimal('0'))
        pre_payment_made = pre_trip_payments.get(person, Decimal('0'))
        
        # For everyone: net = (paid during trip) + (pre-trip payment made) - (their share)
        net_balances[person] = paid + pre_payment_made - owed
    
    # For Chirag: subtract the pre-trip payments he RECEIVED
    # (he already has this money, so it reduces what he's owed)
    if 'Chirag' in net_balances:
        net_balances['Chirag'] -= total_pre_payments
    
    return net_balances


def optimize_settlement(net_balances: Dict[str, Decimal]) -> List[Tuple[str, str, Decimal]]:
    """
    Generate optimized settlement plan using greedy algorithm
    Returns list of (from_person, to_person, amount) tuples
    """
    # Separate creditors (positive balance) and debtors (negative balance)
    creditors = [(person, balance) for person, balance in net_balances.items() if balance > Decimal('0.01')]
    debtors = [(person, -balance) for person, balance in net_balances.items() if balance < Decimal('-0.01')]
    
    # Sort by amount (largest first)
    creditors.sort(key=lambda x: x[1], reverse=True)
    debtors.sort(key=lambda x: x[1], reverse=True)
    
    settlements = []
    i, j = 0, 0
    
    while i < len(creditors) and j < len(debtors):
        creditor, credit_amount = creditors[i]
        debtor, debt_amount = debtors[j]
        
        # Settle the minimum of what's owed and what's due
        settlement_amount = min(credit_amount, debt_amount)
        settlements.append((debtor, creditor, settlement_amount.quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)))
        
        # Update balances
        creditors[i] = (creditor, credit_amount - settlement_amount)
        debtors[j] = (debtor, debt_amount - settlement_amount)
        
        # Move to next creditor/debtor if balance is settled
        if creditors[i][1] < Decimal('0.01'):
            i += 1
        if debtors[j][1] < Decimal('0.01'):
            j += 1
    
    return settlements


def generate_markdown_report(expenses: List[Dict], 
                            amount_owed: Dict, 
                            amount_paid: Dict, 
                            pre_trip_payments: Dict,
                            net_balances: Dict,
                            settlements: List[Tuple],
                            expense_details: Dict,
                            filename: str):
    """Generate detailed markdown report"""
    
    # Create a lookup for who owes whom in the settlement
    settlement_by_payer = {}
    for debtor, creditor, amount in settlements:
        if debtor not in settlement_by_payer:
            settlement_by_payer[debtor] = []
        settlement_by_payer[debtor].append((creditor, amount))
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("# Austin Trip Expense Settlement Report\n\n")
        
        # Summary Statistics
        f.write("## Summary\n\n")
        total_expenses = sum(e['amount'] for e in expenses)
        total_pre_payments = sum(pre_trip_payments.values())
        f.write(f"**Total Expenses:** ${total_expenses:,.2f}\n\n")
        f.write(f"**Total Pre-trip Payments:** ${total_pre_payments:,.2f}\n\n")
        f.write(f"**Number of Expenses:** {len(expenses)}\n\n")
        f.write(f"**Number of Participants:** {len(set(amount_owed.keys()))}\n\n")
        
        # Special note about Chirag collecting for Kushal and Sepehr
        f.write("## ⚠️ Important Note\n\n")
        f.write("**Chirag is collecting payments on behalf of Kushal and paying on behalf of Sepehr.**\n\n")
        
        kushal_receives = net_balances.get('Kushal', Decimal('0'))
        sepehr_owes = abs(net_balances.get('Sepehr', Decimal('0')))
        
        f.write(f"- **Kushal should receive:** ${kushal_receives:,.2f} → Payments should be sent to **Chirag**\n")
        f.write(f"- **Sepehr owes:** ${sepehr_owes:,.2f} → **Chirag will cover this**\n\n")
        
        # Calculate adjusted Chirag balance
        chirag_base = net_balances.get('Chirag', Decimal('0'))
        chirag_adjusted = chirag_base + kushal_receives - sepehr_owes
        
        f.write(f"### Chirag's Adjusted Balance:\n\n")
        f.write(f"- Chirag's own balance: ${chirag_base:,.2f}\n")
        f.write(f"- Plus collecting for Kushal: +${kushal_receives:,.2f}\n")
        f.write(f"- Minus paying for Sepehr: -${sepehr_owes:,.2f}\n")
        f.write(f"- **Total Chirag should receive: ${chirag_adjusted:,.2f}**\n\n")
        
        # Individual Breakdowns
        f.write("## Individual Breakdowns\n\n")
        all_people = sorted(set(amount_owed.keys()) | set(amount_paid.keys()) | set(pre_trip_payments.keys()))
        
        for person in all_people:
            f.write(f"### {person}\n\n")
            
            owed = amount_owed.get(person, Decimal('0'))
            paid = amount_paid.get(person, Decimal('0'))
            pre_payment = pre_trip_payments.get(person, Decimal('0'))
            net = net_balances.get(person, Decimal('0'))
            
            # Show settlement action first if they owe money
            if person == 'Sepehr' and person in settlement_by_payer:
                # Special case: Sepehr's debt is being covered by Chirag
                f.write(f"#### 💰 Settlement Note:\n\n")
                f.write(f"**Chirag is paying your ${abs(net):,.2f} on your behalf.** You'll settle up with Chirag directly.\n\n")
            elif person in settlement_by_payer:
                f.write(f"#### 💰 Action Required:\n\n")
                for creditor, amount in settlement_by_payer[person]:
                    # Update payments to Kushal to go to Chirag instead
                    if creditor == 'Kushal':
                        f.write(f"- **Pay Chirag (for Kushal): ${amount:,.2f}**\n")
                    else:
                        f.write(f"- **Pay {creditor}: ${amount:,.2f}**\n")
                f.write("\n")
            elif net > 0:
                if person == 'Kushal':
                    f.write(f"#### 💰 You Should Receive: ${net:,.2f}\n\n")
                    f.write(f"**Note:** Chirag is collecting on your behalf. You'll receive ${net:,.2f} from Chirag.\n\n")
                else:
                    f.write(f"#### 💰 You Should Receive: ${net:,.2f}\n\n")
            elif net == 0:
                f.write(f"#### ✅ All Settled! No payment needed.\n\n")
            
            f.write(f"#### Breakdown:\n\n")
            f.write(f"- **Total Share of Expenses:** ${owed:,.2f}\n")
            f.write(f"- **Total Paid During Trip:** ${paid:,.2f}\n")
            f.write(f"- **Pre-trip Payment to Chirag:** ${pre_payment:,.2f}\n")
            f.write(f"- **Net Balance:** ${net:,.2f}")
            if net > 0:
                f.write(" *(should receive)*\n")
            elif net < 0:
                f.write(" *(owes)*\n")
            else:
                f.write(" *(settled)*\n")
            
            # Show expense details if person participated
            if person in expense_details:
                f.write(f"\n**Expenses participated in ({len(expense_details[person])}):**\n\n")
                for detail in expense_details[person]:
                    f.write(f"- {detail['item']}: ${detail['share']:.2f} (${detail['total']:.2f} ÷ {detail['participants']} people)\n")
            
            f.write("\n")
        
        # Detailed Expense List
        f.write("## Detailed Expense List\n\n")
        f.write("| Item | Amount | Paid By | Split Among | Per Person |\n")
        f.write("|------|--------|---------|-------------|------------|\n")
        
        for expense in expenses:
            per_person = (expense['amount'] / len(expense['participants'])).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)
            participants_str = f"{len(expense['participants'])} people"
            f.write(f"| {expense['item']} | ${expense['amount']:,.2f} | {expense['who_paid']} | {participants_str} | ${per_person:.2f} |\n")
        
        f.write(f"\n**Total:** ${total_expenses:,.2f}\n\n")
        
        # Pre-trip Payments
        f.write("## Pre-trip Payments to Chirag\n\n")
        f.write("| Person | Amount |\n")
        f.write("|--------|--------|\n")
        for person in sorted(pre_trip_payments.keys()):
            f.write(f"| {person} | ${pre_trip_payments[person]:,.2f} |\n")
        f.write(f"\n**Total:** ${total_pre_payments:,.2f}\n\n")
        
        # Net Balances
        f.write("## Net Balances After All Transactions\n\n")
        f.write("| Person | Net Balance | Status |\n")
        f.write("|--------|-------------|--------|\n")
        
        # Sort by balance (creditors first, then debtors)
        sorted_balances = sorted(net_balances.items(), key=lambda x: x[1], reverse=True)
        for person, balance in sorted_balances:
            status = "Should receive" if balance > 0 else "Owes" if balance < 0 else "Settled"
            f.write(f"| {person} | ${balance:,.2f} | {status} |\n")
        
        f.write("\n")
        
        # Final Settlement Plan
        f.write("## 🎯 Final Settlement Plan\n\n")
        f.write("### Original Optimized Transactions\n\n")
        
        if not settlements:
            f.write("**All accounts are settled!** ✅\n\n")
        else:
            f.write(f"**{len(settlements)} transactions needed:**\n\n")
            for i, (debtor, creditor, amount) in enumerate(settlements, 1):
                f.write(f"{i}. **{debtor}** pays **{creditor}**: **${amount:,.2f}**\n")
        
        # Adjusted Settlement Plan
        f.write("\n### 🔄 Adjusted Settlement Plan\n\n")
        f.write("**(Since Chirag is collecting for Kushal and paying for Sepehr)**\n\n")
        
        # Calculate adjusted settlements
        adjusted_settlements = []
        for debtor, creditor, amount in settlements:
            if creditor == 'Kushal':
                # Payments to Kushal go to Chirag instead
                adjusted_settlements.append((debtor, 'Chirag (for Kushal)', amount))
            elif debtor == 'Sepehr':
                # Sepehr's payments are covered by Chirag
                adjusted_settlements.append(('Chirag (for Sepehr)', creditor, amount))
            else:
                adjusted_settlements.append((debtor, creditor, amount))
        
        f.write(f"**{len(adjusted_settlements)} transactions needed:**\n\n")
        for i, (debtor, creditor, amount) in enumerate(adjusted_settlements, 1):
            f.write(f"{i}. **{debtor}** pays **{creditor}**: **${amount:,.2f}**\n")
        
        # Summary for Chirag
        kushal_total = sum(amount for _, creditor, amount in settlements if creditor == 'Kushal')
        sepehr_total = sum(amount for debtor, _, amount in settlements if debtor == 'Sepehr')
        chirag_direct = sum(amount for _, creditor, amount in settlements if creditor == 'Chirag')
        
        f.write(f"\n### 📊 Summary for Chirag:\n\n")
        f.write(f"- Direct payments to Chirag: **${chirag_direct:,.2f}**\n")
        f.write(f"- Collect on behalf of Kushal: **${kushal_total:,.2f}**\n")
        f.write(f"- Pay on behalf of Sepehr: **-${sepehr_total:,.2f}**\n")
        f.write(f"- **Net amount Chirag receives: ${chirag_direct + kushal_total - sepehr_total:,.2f}**\n")
        
        f.write("\n---\n\n")
        f.write("*Report generated by settlement_calculator.py*\n")


def main():
    """Main execution function"""
    print("🧮 Austin Trip Expense Settlement Calculator")
    print("=" * 50)
    
    # Load data
    print("\n📂 Loading data...")
    expenses = load_expenses('Expenses 2a0d1ab5e7e981368ba2f3e56c3fc791_all.csv')
    pre_trip_payments = load_pre_trip_payments()
    print(f"   ✓ Loaded {len(expenses)} expenses")
    print(f"   ✓ Loaded {len(pre_trip_payments)} pre-trip payments")
    
    # Calculate balances
    print("\n💰 Calculating balances...")
    amount_owed, amount_paid, expense_details = calculate_balances(expenses, pre_trip_payments)
    net_balances = calculate_net_balances(amount_owed, amount_paid, pre_trip_payments)
    print(f"   ✓ Calculated balances for {len(net_balances)} people")
    
    # Generate settlement plan
    print("\n🎯 Generating optimized settlement plan...")
    settlements = optimize_settlement(net_balances)
    print(f"   ✓ Created settlement plan with {len(settlements)} transactions")
    
    # Generate report
    print("\n📝 Generating markdown report...")
    generate_markdown_report(
        expenses, 
        amount_owed, 
        amount_paid, 
        pre_trip_payments,
        net_balances,
        settlements,
        expense_details,
        'settlement_report.md'
    )
    print("   ✓ Report saved to settlement_report.md")
    
    # Display final settlement plan
    print("\n" + "=" * 50)
    print("🎯 FINAL SETTLEMENT PLAN")
    print("=" * 50)
    
    if not settlements:
        print("\n✅ All accounts are settled!")
    else:
        print(f"\n{len(settlements)} transactions needed:\n")
        for i, (debtor, creditor, amount) in enumerate(settlements, 1):
            print(f"{i}. {debtor} pays {creditor}: ${amount:,.2f}")
    
    print("\n" + "=" * 50)
    print("✅ Complete! Check settlement_report.md for detailed breakdown.")
    print("=" * 50)


if __name__ == "__main__":
    main()

