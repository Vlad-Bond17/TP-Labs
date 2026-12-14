import unittest
from unittest.mock import Mock
from cs2_account import CS2Account
 
class TestCS2Account(unittest.TestCase):
 
    def setUp(self):
        self.logger= Mock()
        self.account= CS2Account("CaptainJack", 100.0, self.logger)
 
    def test_create_account(self):
        self.assertEqual(self.account.nickname, "CaptainJack")
        self.assertEqual(self.account.getBalance(), 100.0)
 
    def test_create_account_with_default_balance(self):
        account = CS2Account("NewPlayer")
        self.assertEqual(account.getBalance(), 0.0)
 
    def test_create_account_with_negative_balance(self):
        with self.assertRaises(ValueError):
            CS2Account("Cheater", -100.0)
 
    def test_deposit(self):
        self.account.deposit(50.0)
        self.assertEqual(self.account.getBalance(), 150.0)
 
    def test_deposit_invalid_amount(self):
        for amount in [0, -10]:
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                     self.account.deposit(amount)
        self.assertEqual(self.account.getBalance(), 100.0)
 
    def test_withdraw(self):
        self.account.withdraw(40.0)
        self.assertEqual(self.account.getBalance(), 60.0)
 
    def test_withdraw_more_than_balance(self):
        with self.assertRaisesRegex(ValueError, "Insufficient funds"):
            self.account.withdraw(150.0)
        self.assertEqual(self.account.getBalance(), 100.0)
 
    def test_withdraw_invalid_amount(self):
        for amount in [0, -10]:
            with self.subTest(amount=amount):
                with self.assertRaises(ValueError):
                    self.account.withdraw(amount)
        self.assertEqual(self.account.getBalance(), 100.0)
 
    def test_balance_after_operations(self):
        self.account.deposit(50.0)
        self.account.withdraw(30.0)
        self.assertEqual(self.account.getBalance(), 120.0)
 
    def test_logger_is_called(self):
        self.account.deposit(50.0)
        self.account.withdraw(20.0)
 
        self.assertEqual(self.logger.log.call_count, 2)
        self.logger.log.assert_any_call("Пополнение кошелька: 50.0")
        self.logger.log.assert_any_call("Покупка предмета: 20.0")
 
if __name__ == "__main__":
    unittest.main()

