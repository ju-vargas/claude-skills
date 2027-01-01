import pytest

from wallet import InsufficientFunds, Wallet


def test_deposit_increases_balance():
    wallet = Wallet(1000)
    wallet.deposit(500)
    assert wallet.balance_cents == 1500


@pytest.mark.parametrize(
    ("amount", "remaining"),
    [
        pytest.param(400, 600, id="part of the balance"),
        pytest.param(1000, 0, id="whole balance"),
    ],
)
def test_withdraw_decreases_balance(amount, remaining):
    wallet = Wallet(1000)
    wallet.withdraw(amount)
    assert wallet.balance_cents == remaining


def test_rejected_withdrawal_keeps_balance():
    wallet = Wallet(1000)
    with pytest.raises(InsufficientFunds):
        wallet.withdraw(1001)
        assert wallet.balance_cents == 1000
