# Author: Sam Baird
# GitHub username: OSU-S13BAIRD
# Date: 10/21/2025
# Description: Unit tests for the MenuItem and LemonadeStand classes.

import unittest
from LemonadeStand import MenuItem, LemonadeStand, DuplicateMenuItemError, MissingMenuItemError


class TestMenuItem(unittest.TestCase):
    """Test cases for the MenuItem class."""
    
    def test_menu_item_initialization(self):
        """Test that MenuItem initializes correctly with given values."""
        item = MenuItem('lemonade', 0.5, 1.5)
        self.assertEqual(item.get_name(), 'lemonade')
        self.assertEqual(item.get_wholesale_cost(), 0.5)
        self.assertEqual(item.get_selling_price(), 1.5)
    
    def test_menu_item_get_methods(self):
        """Test that all get methods return correct values."""
        item = MenuItem('cookie', 0.25, 1.00)
        self.assertEqual(item.get_name(), 'cookie')
        self.assertAlmostEqual(item.get_wholesale_cost(), 0.25)
        self.assertAlmostEqual(item.get_selling_price(), 1.00)


class TestLemonadeStand(unittest.TestCase):
    """Test cases for the LemonadeStand class."""
    
    def setUp(self):
        """Set up test fixtures before each test method."""
        self.stand = LemonadeStand('Test Stand')
        self.item1 = MenuItem('lemonade', 0.5, 1.5)
        self.item2 = MenuItem('cookie', 0.3, 1.0)
    
    def test_stand_initialization(self):
        """Test that LemonadeStand initializes with correct name and empty collections."""
        self.assertEqual(self.stand.get_name(), 'Test Stand')
    
    def test_add_menu_item(self):
        """Test adding menu items to the stand."""
        self.stand.add_menu_item(self.item1)
        self.assertEqual(self.stand.number_of_item_sold('lemonade'), 0)
    
    def test_duplicate_menu_item_error(self):
        """Test that adding duplicate menu item raises DuplicateMenuItemError."""
        self.stand.add_menu_item(self.item1)
        duplicate_item = MenuItem('lemonade', 0.6, 1.8)
        with self.assertRaises(DuplicateMenuItemError):
            self.stand.add_menu_item(duplicate_item)
    
    def test_enter_sales(self):
        """Test entering sales for menu items."""
        self.stand.add_menu_item(self.item1)
        self.stand.enter_sales('lemonade', 10)
        self.assertEqual(self.stand.number_of_item_sold('lemonade'), 10)
        self.stand.enter_sales('lemonade', 5)
        self.assertEqual(self.stand.number_of_item_sold('lemonade'), 15)
    
    def test_enter_sales_missing_item(self):
        """Test that entering sales for non-existent item raises MissingMenuItemError."""
        with self.assertRaises(MissingMenuItemError):
            self.stand.enter_sales('nonexistent', 5)
    
    def test_number_of_item_sold(self):
        """Test retrieving the number of items sold."""
        self.stand.add_menu_item(self.item1)
        self.stand.add_menu_item(self.item2)
        self.stand.enter_sales('lemonade', 20)
        self.stand.enter_sales('cookie', 15)
        self.assertEqual(self.stand.number_of_item_sold('lemonade'), 20)
        self.assertEqual(self.stand.number_of_item_sold('cookie'), 15)
    
    def test_number_of_item_sold_missing_item(self):
        """Test that getting sales for non-existent item raises MissingMenuItemError."""
        with self.assertRaises(MissingMenuItemError):
            self.stand.number_of_item_sold('nonexistent')
    
    def test_profit_margin_for_item(self):
        """Test calculating profit margin for a menu item."""
        self.stand.add_menu_item(self.item1)
        profit_margin = self.stand.profit_margin_for_item('lemonade')
        self.assertAlmostEqual(profit_margin, 1.0)
    
    def test_profit_margin_missing_item(self):
        """Test that calculating profit for non-existent item raises MissingMenuItemError."""
        with self.assertRaises(MissingMenuItemError):
            self.stand.profit_margin_for_item('nonexistent')
    
    def test_total_profit_for_stand(self):
        """Test calculating total profit for the stand."""
        self.stand.add_menu_item(self.item1)
        self.stand.add_menu_item(self.item2)
        self.stand.enter_sales('lemonade', 10)  # 10 * (1.5 - 0.5) = 10.0
        self.stand.enter_sales('cookie', 5)      # 5 * (1.0 - 0.3) = 3.5
        total_profit = self.stand.total_profit_for_stand()
        self.assertAlmostEqual(total_profit, 13.5)
    
    def test_total_profit_no_sales(self):
        """Test that total profit is zero when no sales have been made."""
        self.stand.add_menu_item(self.item1)
        self.stand.add_menu_item(self.item2)
        self.assertAlmostEqual(self.stand.total_profit_for_stand(), 0.0)
    
    def test_multiple_sales_entries(self):
        """Test that multiple sales entries accumulate correctly."""
        self.stand.add_menu_item(self.item1)
        self.stand.enter_sales('lemonade', 5)
        self.stand.enter_sales('lemonade', 10)
        self.stand.enter_sales('lemonade', 3)
        self.assertEqual(self.stand.number_of_item_sold('lemonade'), 18)
        expected_profit = 18 * (1.5 - 0.5)
        self.assertAlmostEqual(self.stand.total_profit_for_stand(), expected_profit)


if __name__ == '__main__':
    unittest.main()
