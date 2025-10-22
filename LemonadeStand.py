# Author: Sam Baird
# GitHub username: OSU-S13BAIRD
# Date: 10/21/2025
# Description: Contains MenuItem and LemonadeStand classes for managing 
#              a lemonade stand's menu and sales.


class DuplicateMenuItemError(Exception):
    """Exception raised when attempting to add a menu item that already exists."""
    pass


class MissingMenuItemError(Exception):
    """Exception raised when attempting to access a menu item that doesn't exist."""
    pass


class MenuItem:
    """Represents a menu item with name, wholesale cost, and selling price."""
    
    def __init__(self, name, wholesale_cost, selling_price):
        """
        Initialize a MenuItem.
        
        Args:
            name: String name of the item
            wholesale_cost: Float cost the stand pays for the item
            selling_price: Float price the stand sells the item for
        """
        self.__name = name
        self.__wholesale_cost = wholesale_cost
        self.__selling_price = selling_price
    
    def get_name(self):
        """Return the item's name."""
        return self.__name
    
    def get_wholesale_cost(self):
        """Return the item's wholesale cost."""
        return self.__wholesale_cost
    
    def get_selling_price(self):
        """Return the item's selling price."""
        return self.__selling_price


class LemonadeStand:
    """Represents a lemonade stand with menu items and sales tracking."""
    
    def __init__(self, name):
        """
        Initialize a LemonadeStand.
        
        Args:
            name: String name of the lemonade stand
        """
        self.__name = name
        self.__menu = {}
        self.__sales_record = {}
    
    def get_name(self):
        """Return the stand's name."""
        return self.__name
    
    def add_menu_item(self, menu_item):
        """
        Add a MenuItem to the menu.
        
        Args:
            menu_item: MenuItem object to add
            
        Raises:
            DuplicateMenuItemError: If an item with the same name already exists
        """
        item_name = menu_item.get_name()
        
        if item_name in self.__menu:
            raise DuplicateMenuItemError(f"Menu item '{item_name}' already exists.")
        
        self.__menu[item_name] = menu_item
        self.__sales_record[item_name] = 0
    
    def enter_sales(self, item_name, quantity):
        """
        Record sales for a menu item.
        
        Args:
            item_name: String name of the menu item
            quantity: Integer number of items sold
            
        Raises:
            MissingMenuItemError: If the item is not in the menu
        """
        if item_name not in self.__menu:
            raise MissingMenuItemError(f"Menu item '{item_name}' not found.")
        
        self.__sales_record[item_name] += quantity
    
    def number_of_item_sold(self, item_name):
        """
        Get the total number of an item sold.
        
        Args:
            item_name: String name of the menu item
            
        Returns:
            Integer total number sold
            
        Raises:
            MissingMenuItemError: If the item is not in the menu
        """
        if item_name not in self.__menu:
            raise MissingMenuItemError(f"Menu item '{item_name}' not found.")
        
        return self.__sales_record[item_name]
    
    def profit_margin_for_item(self, item_name):
        """
        Calculate the profit margin for a menu item.
        
        Args:
            item_name: String name of the menu item
            
        Returns:
            Float profit margin (selling price - wholesale cost)
            
        Raises:
            MissingMenuItemError: If the item is not in the menu
        """
        if item_name not in self.__menu:
            raise MissingMenuItemError(f"Menu item '{item_name}' not found.")
        
        menu_item = self.__menu[item_name]
        return menu_item.get_selling_price() - menu_item.get_wholesale_cost()
    
    def total_profit_for_stand(self):
        """
        Calculate the total profit for all items sold.
        
        Returns:
            Float total profit
        """
        total_profit = 0.0
        
        for item_name in self.__menu:
            quantity_sold = self.number_of_item_sold(item_name)
            profit_margin = self.profit_margin_for_item(item_name)
            total_profit += quantity_sold * profit_margin
        
        return total_profit


def main():
    """Main function demonstrating the LemonadeStand functionality."""
    # Create a LemonadeStand object
    stand = LemonadeStand('Lemons R Us')
    
    # Create MenuItem objects and add them to the stand
    item_1 = MenuItem('lemonade', 0.5, 1.5)
    stand.add_menu_item(item_1)
    
    item_2 = MenuItem('egg tart', 0.8, 1.7)
    stand.add_menu_item(item_2)
    
    item_3 = MenuItem('lokum', 0.2, 0.8)
    stand.add_menu_item(item_3)
    
    # Enter some sales
    stand.enter_sales('lemonade', 18)
    stand.enter_sales('egg tart', 11)
    stand.enter_sales('lokum', 9)
    
    # Try to enter sales for an item that isn't in the menu
    try:
        stand.enter_sales('cookie', 5)
    except MissingMenuItemError as e:
        print(f"Error: {e}")
        print("Please add the item to the menu before entering sales.")
    
    # Display results
    num_lemonades_sold = stand.number_of_item_sold('lemonade')
    print(f"Number of lemonades sold: {num_lemonades_sold}")
    print(f"Total profit: ${stand.total_profit_for_stand():.2f}")


if __name__ == '__main__':
    main()
