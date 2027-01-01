# Wallet

- Deposits and withdrawals use whole cents. The API only accepts amounts greater than zero and checks this before calling the wallet.
- A withdrawal greater than the balance is rejected.
- A rejected withdrawal leaves the balance unchanged.
