I need a Python or JavaScript script to calculate final settlement amounts for a group trip expense tracker.

**The Problem:**

I have expenses from an Austin trip that need to be settled. Some people paid for group expenses during the trip, and some people made pre-trip payments to me (Chirag) based on an earlier calculation. Now I need to figure out the final settlement - who owes who and how much.

**The Rules:**

- Each expense should be split equally among everyone listed in "Who we splitting w"
- Account for who actually paid each expense
- Account for pre-trip payments already made to Chirag
- Generate an optimized settlement plan with minimum number of transactions

**Special Notes:**

- The weed expense ($59) has a note that it should ideally only be split between smokers, and Kushal (who paid) is okay with just splitting it with Chirag
- Kush and Ishita did NOT participate in the boat, but Evan and Kara DID (boat only)

**Data:**

Expenses CSV:

```
Item,Amount,Notes,Who paid,Who we splitting w
AplPay PETALIA LLC Lakeway TX XXXX4009,$43.31,night 1 austin drinks,Kushal,"Anjan, Ari, Austin, Chirag, Ishita, Janani, Kush, Kushal, Maya, Prathyush, Ravina, Rohan, Sepehr, Tia"
AplPay COTA CATERINGDEL VALLE TX XXXX4009,$38.97,night 1 austin drinks,Kushal,"Anjan, Ari, Austin, Chirag, Ishita, Janani, Kush, Kushal, Maya, Prathyush, Ravina, Rohan, Sepehr, Tia"
Pizza sat,$123.60,,Chirag,"Anjan, Ari, Austin, Chirag, Janani, Kushal, Maya, Prathyush, Ravina, Rohan, Tia"
F1 bus,$550.00,,Chirag,"Anjan, Austin, Chirag, Kushal, Maya, Prathyush, Ravina, Sepehr"
Housing Sat,"$1,982.67",,Chirag,"Anjan, Ari, Austin, Chirag, Janani, Kushal, Maya, Prathyush, Ravina, Rohan, Sepehr, Tia"
Chicken tenders @ race,$113.67,,Sepehr,"Austin, Chirag, Prathyush, Ravina, Sepehr"
Housing Fri,"$1,982.67",,Chirag,"Anjan, Ari, Austin, Chirag, Ishita, Janani, Kush, Kushal, Maya, Prathyush, Ravina, Rohan, Sepehr, Tia"
Groceries,$755.38,,Chirag,"Anjan, Ari, Austin, Chirag, Janani, Kushal, Maya, Prathyush, Ravina, Rohan, Sepehr, Tia"
Avis Car rental,$370.00,,Kushal,"Chirag, Kushal, Sepehr"
Lucky,$90.00,Cold brew coffee for espresso martinis,Kushal,"Anjan, Austin, Chirag, Kushal, Maya, Prathyush, Ravina, Sepehr"
Tacos after race,$118.37,,Sepehr,"Anjan, Austin, Chirag, Kushal, Maya, Prathyush, Ravina, Sepehr"
Exxon,$30.20,Gas filled in Austin,Kushal,"Chirag, Kushal, Sepehr"
AplPay THE GLASSMITHAUSTIN TX XXXX4009,$59.00,Weed - should be ideally shared by smokers only; I am also okay with it only being paid by me since I did not explicityl ask group,Kushal,Chirag
AplPay COTA CATERINGDEL VALLE TX XXXX4009,$160.80,night 1 austin drinks,Kushal,"Anjan, Ari, Austin, Chirag, Ishita, Janani, Kush, Kushal, Maya, Prathyush, Ravina, Rohan, Sepehr, Tia"
F1 drinks,$314.15,,Chirag,"Anjan, Austin, Chirag, Kushal, Maya, Prathyush, Ravina, Sepehr"
Boat,$960.00,,Chirag,"Ahmad, Anjan, Ari, Austin, Chirag, Evan, Janani, Kara, Kushal, Maya, Prathyush, Ravina, Rohan, Sepehr, Shazia, Tia"
Housing Sun,"$1,982.67",,Chirag,"Anjan, Austin, Chirag, Kushal, Maya, Prathyush, Ravina, Sepehr"
Lucky,$40.00,Espresso Martinis Alc,Kushal,"Anjan, Austin, Chirag, Kushal, Maya, Prathyush, Ravina, Sepehr"
F1 tickets,"$2,265.00",,Kushal,"Anjan, Austin, Chirag, Kushal, Maya, Prathyush, Ravina, Sepehr"
anjan/maya tacos,$40.00,,Sepehr,Chirag
Left House LLC,$90.00,"Breakfast last day in Lake travis - Pratyush, Kushal, Chirag, Ravina, Austin, Sepehr",Kushal,"Austin, Chirag, Kushal, Prathyush, Ravina, Sepehr"
```

Pre-trip Payments CSV:

```
Who paid,Amount,Who received
Sepehr,$942.95,Chirag
Ravina,$942.95,Chirag
Austin,$942.95,Chirag
Prathyush,$942.95,Chirag
Anjan,$942.95,Chirag
Ishita,$283.24,Chirag
Ari,$170.90,Chirag
Maya,$942.95,Chirag
Evan,$60.00,Chirag
Kush,$283.24,Chirag
Kara,$60.00,Chirag
```

**What I Need:**

1. Calculate each person's share of expenses (split equally among participants)
2. Calculate what each person paid
3. Calculate net balance accounting for pre-trip payments
4. Generate an optimized settlement plan (minimum transactions)
5. Show detailed breakdown for each person

Please create a script that reads these CSVs and outputs the final settlement with full transparency on the calculations.

---

This gives Cursor the exact same raw data and context you gave me, without any of my calculation logic. Good luck - let me know what it comes up with!

Here's the prompt in markdown format:

```markdown
# Group Trip Expense Settlement Calculator

I need a Python or JavaScript script to calculate final settlement amounts for a group trip expense tracker.

## The Problem

I have expenses from an Austin trip that need to be settled. Some people paid for group expenses during the trip, and some people made pre-trip payments to me (Chirag) based on an earlier calculation. Now I need to figure out the final settlement - who owes who and how much.

## The Rules

- Each expense should be split equally among everyone listed in "Who we splitting w"
- Account for who actually paid each expense
- Account for pre-trip payments already made to Chirag
- Generate an optimized settlement plan with minimum number of transactions

## Special Notes

- The weed expense ($59) has a note that it should ideally only be split between smokers, and Kushal (who paid) is okay with just splitting it with Chirag
- Kush and Ishita did NOT participate in the boat, but Evan and Kara DID (boat only)

## Data

### Expenses CSV

```

Item,Amount,Notes,Who paid,Who we splitting w

AplPay PETALIA LLC Lakeway TX XXXX4009,$43.31,night 1 austin drinks,Kushal,"Anjan, Ari, Austin, Chirag, Ishita, Janani, Kush, Kushal, Maya, Prathyush, Ravina, Rohan, Sepehr, Tia"

AplPay COTA CATERINGDEL VALLE TX XXXX4009,$38.97,night 1 austin drinks,Kushal,"Anjan, Ari, Austin, Chirag, Ishita, Janani, Kush, Kushal, Maya, Prathyush, Ravina, Rohan, Sepehr, Tia"

Pizza sat,$123.60,,Chirag,"Anjan, Ari, Austin, Chirag, Janani, Kushal, Maya, Prathyush, Ravina, Rohan, Tia"

F1 bus,$550.00,,Chirag,"Anjan, Austin, Chirag, Kushal, Maya, Prathyush, Ravina, Sepehr"

Housing Sat,"$1,982.67",,Chirag,"Anjan, Ari, Austin, Chirag, Janani, Kushal, Maya, Prathyush, Ravina, Rohan, Sepehr, Tia"

Chicken tenders @ race,$113.67,,Sepehr,"Austin, Chirag, Prathyush, Ravina, Sepehr"

Housing Fri,"$1,982.67",,Chirag,"Anjan, Ari, Austin, Chirag, Ishita, Janani, Kush, Kushal, Maya, Prathyush, Ravina, Rohan, Sepehr, Tia"

Groceries,$755.38,,Chirag,"Anjan, Ari, Austin, Chirag, Janani, Kushal, Maya, Prathyush, Ravina, Rohan, Sepehr, Tia"

Avis Car rental,$370.00,,Kushal,"Chirag, Kushal, Sepehr"

Lucky,$90.00,Cold brew coffee for espresso martinis,Kushal,"Anjan, Austin, Chirag, Kushal, Maya, Prathyush, Ravina, Sepehr"

Tacos after race,$118.37,,Sepehr,"Anjan, Austin, Chirag, Kushal, Maya, Prathyush, Ravina, Sepehr"

Exxon,$30.20,Gas filled in Austin,Kushal,"Chirag, Kushal, Sepehr"

AplPay THE GLASSMITHAUSTIN TX XXXX4009,$59.00,Weed - should be ideally shared by smokers only; I am also okay with it only being paid by me since I did not explicityl ask group,Kushal,Chirag

AplPay COTA CATERINGDEL VALLE TX XXXX4009,$160.80,night 1 austin drinks,Kushal,"Anjan, Ari, Austin, Chirag, Ishita, Janani, Kush, Kushal, Maya, Prathyush, Ravina, Rohan, Sepehr, Tia"

F1 drinks,$314.15,,Chirag,"Anjan, Austin, Chirag, Kushal, Maya, Prathyush, Ravina, Sepehr"

Boat,$960.00,,Chirag,"Ahmad, Anjan, Ari, Austin, Chirag, Evan, Janani, Kara, Kushal, Maya, Prathyush, Ravina, Rohan, Sepehr, Shazia, Tia"

Housing Sun,"$1,982.67",,Chirag,"Anjan, Austin, Chirag, Kushal, Maya, Prathyush, Ravina, Sepehr"

Lucky,$40.00,Espresso Martinis Alc,Kushal,"Anjan, Austin, Chirag, Kushal, Maya, Prathyush, Ravina, Sepehr"

F1 tickets,"$2,265.00",,Kushal,"Anjan, Austin, Chirag, Kushal, Maya, Prathyush, Ravina, Sepehr"

anjan/maya tacos,$40.00,,Sepehr,Chirag

Left House LLC,$90.00,"Breakfast last day in Lake travis - Pratyush, Kushal, Chirag, Ravina, Austin, Sepehr",Kushal,"Austin, Chirag, Kushal, Prathyush, Ravina, Sepehr"

```

### Pre-trip Payments CSV

```

Who paid,Amount,Who received

Sepehr,$942.95,Chirag

Ravina,$942.95,Chirag

Austin,$942.95,Chirag

Prathyush,$942.95,Chirag

Anjan,$942.95,Chirag

Ishita,$283.24,Chirag

Ari,$170.90,Chirag

Maya,$942.95,Chirag

Evan,$60.00,Chirag

Kush,$283.24,Chirag

Kara,$60.00,Chirag