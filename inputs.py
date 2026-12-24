"""
EXAMPLE REGIONAL BANK (hypothetical)
- U.S. regional bank, about $20 billion in total assets (FDIC's $10B-$50B band)
- Revenue: about $1 billion a year [ANALYST ESTIMATE: check against Step 3c]
- Critical systems: core banking, online and mobile banking, payments
- Regulated by federal banking agencies; must notify customers of data breaches

SCENARIO
A ransomware group gets in, steals data, and encrypts key systems,
disrupting customer-facing services until systems are restored.

HOW TO READ THIS FILE
Each range is (low, most_likely, high). Dollars are USD.
Every number gets a source comment, or "analyst estimate" plus a reason.
"""

# 1. Attack frequency: successful attacks per year against a bank like this
FREQUENCY = (0.0012, 0.005, 0.012)            # [FILL from Step 3b: FDIC counts + Project 1 leak-site data]

# 2. Response and recovery cost per attack: forensics, lawyers, rebuilding systems, overtime
RESPONSE_COST = (0.0, 0.0, 0.0)        # [FILL from Step 3c]

# 3. Downtime: days customer services are disrupted
DOWNTIME_DAYS = (0.0, 0.0, 0.0)        # [FILL from Step 3c]

# 4. Lost revenue per day of downtime = (annual revenue / 365) x share of revenue lost
REVENUE_PER_YEAR = 0.0                 # a single number, not a range  [FILL from Step 3c]
REVENUE_LOST_SHARE = (0.0, 0.0, 0.0)   # share of daily revenue lost while down  [FILL from Step 3c]

# 5. Ransom: chance the bank pays, and the amount if it does
P_PAY = (0.0, 0.0, 0.0)                # as a fraction, e.g. 0.23 = 23%  [FILL from Step 3c]
RANSOM = (0.0, 0.0, 0.0)               # [FILL from Step 3c]

# 6. Secondary losses: chance they happen, and their cost if they do
#    (customer notification, lawsuits, regulator fines)
P_SECONDARY = (0.0, 0.0, 0.0)          # as a fraction  [FILL from Step 3c]
SECONDARY_COST = (0.0, 0.0, 0.0)       # [FILL from Step 3c]