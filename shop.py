# Shopping Cart System using Tuples

# Initialize shopping cart with some products
cart = ("Laptop", "Mouse", "Keyboard", "Mouse", "Monitor", "Headphones")

# Function to display all products in cart
def display_all_products():
    print("\n" + "=" * 60)
    print("                 SHOPPING CART")
    print("=" * 60)
    
    if not cart:
        print("🛒 Your cart is empty!")
        return
    
    print(f"Total Items: {len(cart)}")
    print("-" * 60)
    
    for i, product in enumerate(cart, 1):
        print(f"{i:>2}. {product}")
    
    print("-" * 60)
    print(f"Cart Contents: {cart}")
    print("=" * 60)

# Function to add a new product
def add_product():
    global cart
    
    print("\n" + "=" * 50)
    print("           ADD PRODUCT TO CART")
    print("=" * 50)
    
    # Display current cart
    print("Current Cart:", cart)
    
    product = input("Enter product name to add: ").strip().title()
    
    if not product:
        print("❌ Error: Product name cannot be empty!")
        return
    
    print("\n🔄 CONVERSION PROCESS:")
    print(f"Original tuple: {cart}")
    
    # Convert tuple to list
    cart_list = list(cart)
    print(f"Converted to list: {cart_list}")
    
    # Add new product to list
    cart_list.append(product)
    print(f"After adding '{product}': {cart_list}")
    
    # Convert back to tuple
    cart = tuple(cart_list)
    print(f"Converted back to tuple: {cart}")
    
    print(f"\n✓ Product '{product}' added successfully!")
    print(f"Cart now contains {len(cart)} items")

# Function to remove a product
def remove_product():
    global cart
    
    if not cart:
        print("❌ Your cart is empty! Nothing to remove.")
        return
    
    print("\n" + "=" * 50)
    print("           REMOVE PRODUCT FROM CART")
    print("=" * 50)
    
    # Display current cart
    display_all_products()
    
    product = input("Enter product name to remove: ").strip().title()
    
    if not product:
        print("❌ Error: Product name cannot be empty!")
        return
    
    if product not in cart:
        print(f"❌ Product '{product}' not found in cart!")
        return
    
    print("\n🔄 CONVERSION PROCESS:")
    print(f"Original tuple: {cart}")
    
    # Convert tuple to list
    cart_list = list(cart)
    print(f"Converted to list: {cart_list}")
    
    # Remove product from list
    if product in cart_list:
        cart_list.remove(product)
        print(f"After removing '{product}': {cart_list}")
    else:
        print(f"❌ Product '{product}' not found in list!")
        return
    
    # Convert back to tuple
    cart = tuple(cart_list)
    print(f"Converted back to tuple: {cart}")
    
    print(f"\n✓ Product '{product}' removed successfully!")
    print(f"Cart now contains {len(cart)} items")

# Function to count product occurrences
def count_product():
    if not cart:
        print("❌ Your cart is empty!")
        return
    
    print("\n" + "=" * 50)
    print("           COUNT PRODUCT OCCURRENCES")
    print("=" * 50)
    
    product = input("Enter product name to count: ").strip().title()
    
    if not product:
        print("❌ Error: Product name cannot be empty!")
        return
    
    count = cart.count(product)
    
    print(f"\n📊 COUNT RESULTS:")
    print("-" * 30)
    print(f"Product: '{product}'")
    print(f"Occurrences: {count}")
    
    if count > 0:
        print(f"Percentage: {(count/len(cart))*100:.1f}% of cart")
        
        # Show positions
        positions = []
        for i, item in enumerate(cart, 1):
            if item == product:
                positions.append(i)
        print(f"Positions: {positions}")
    else:
        print(f"'{product}' is not in the cart")
    
    print("-" * 30)

# Function to display first three items using slicing
def display_first_three():
    print("\n" + "=" * 50)
    print("           FIRST THREE ITEMS")
    print("=" * 50)
    
    if not cart:
        print("❌ Your cart is empty!")
        return
    
    if len(cart) < 3:
        print("⚠ Cart has less than 3 items. Showing all items:")
        first_three = cart[:3]
    else:
        first_three = cart[:3]
        print(f"Showing first 3 items out of {len(cart)} total items:")
    
    print("-" * 30)
    for i, product in enumerate(first_three, 1):
        print(f"{i}. {product}")
    print("-" * 30)
    
    print(f"Tuple slice: cart[:3] = {first_three}")

# Function to demonstrate tuple slicing operations
def demonstrate_slicing():
    if not cart:
        print("❌ Your cart is empty!")
        return
    
    print("\n" + "=" * 60)
    print("           TUPLE SLICING OPERATIONS")
    print("=" * 60)
    
    print("Original Cart:", cart)
    print(f"Length: {len(cart)} items")
    print("\n" + "-" * 50)
    
    # Various slicing operations
    print("1. BASIC SLICING:")
    print(f"   cart[:3]     → First 3 items: {cart[:3]}")
    print(f"   cart[-3:]    → Last 3 items: {cart[-3:]}")
    print(f"   cart[1:4]    → Items 2-4: {cart[1:4]}")
    print(f"   cart[::2]    → Every 2nd item: {cart[::2]}")
    
    print("\n2. ADVANCED SLICING:")
    print(f"   cart[2:]     → From 3rd to end: {cart[2:]}")
    print(f"   cart[:-2]    → All except last 2: {cart[:-2]}")
    print(f"   cart[::-1]   → Reversed: {cart[::-1]}")
    
    print("\n3. STEP SLICING:")
    print(f"   cart[::1]    → All items (step 1): {cart[::1]}")
    print(f"   cart[::2]    → Every 2nd item: {cart[::2]}")
    print(f"   cart[1::2]   → Every 2nd item starting from 2nd: {cart[1::2]}")
    
    print("\n4. NEGATIVE INDEX SLICING:")
    print(f"   cart[-1]     → Last item: {cart[-1]}")
    print(f"   cart[-2:]    → Last 2 items: {cart[-2:]}")
    print(f"   cart[-4:-1]  → 4th, 3rd, 2nd from end: {cart[-4:-1]}")
    
    print("-" * 50)

# Function to demonstrate tuple methods and operations
def demonstrate_tuple_methods():
    print("\n" + "=" * 60)
    print("           TUPLE METHODS & OPERATIONS")
    print("=" * 60)
    
    if not cart:
        print("Cart is empty. Add some products first.")
        return
    
    print("Current Cart:", cart)
    print(f"Length: {len(cart)}")
    print("\n" + "-" * 50)
    
    print("1. TUPLE METHODS:")
    print(f"   cart.count('Mouse')  → {cart.count('Mouse')}")
    print(f"   cart.index('Keyboard') → Position: {cart.index('Keyboard') + 1}")
    
    print("\n2. TUPLE OPERATIONS:")
    # Concatenation
    new_items = ("Tablet", "Speaker")
    combined = cart + new_items
    print(f"   cart + ('Tablet', 'Speaker') → {combined}")
    
    # Repetition
    repeated = cart[:2] * 2
    print(f"   cart[:2] * 2 → {repeated}")
    
    # Membership testing
    print(f"   'Laptop' in cart → {'Laptop' in cart}")
    print(f"   'Camera' in cart → {'Camera' in cart}")
    
    print("\n3. TUPLE FUNCTIONS:")
    print(f"   len(cart)    → {len(cart)}")
    print(f"   max(cart)    → {max(cart)}")  # Alphabetical max
    print(f"   min(cart)    → {min(cart)}")  # Alphabetical min
    print(f"   sorted(cart) → {tuple(sorted(cart))}")
    
    print("-" * 50)

# Function to search products
def search_products():
    if not cart:
        print("❌ Your cart is empty!")
        return
    
    print("\n" + "=" * 50)
    print("           SEARCH PRODUCTS")
    print("=" * 50)
    
    search_term = input("Enter product name to search: ").strip().title()
    
    if not search_term:
        print("❌ Error: Search term cannot be empty!")
        return
    
    found_positions = []
    for i, product in enumerate(cart, 1):
        if search_term.lower() in product.lower():
            found_positions.append((i, product))
    
    if found_positions:
        print(f"\n🔍 Found {len(found_positions)} occurrence(s) of '{search_term}':")
        print("-" * 40)
        for pos, product in found_positions:
            print(f"Position {pos}: {product}")
        print("-" * 40)
    else:
        print(f"\n❌ No products found containing '{search_term}'")

# Function to clear entire cart
def clear_cart():
    global cart
    if not cart:
        print("❌ Your cart is already empty!")
        return
    
    print("\n" + "=" * 50)
    print("           CLEAR CART")
    print("=" * 50)
    
    display_all_products()
    
    confirmation = input("\n⚠ Are you sure you want to clear the entire cart? (y/n): ").lower()
    if confirmation == 'y':
        cart = ()  # Empty tuple
        print("✓ Cart cleared successfully!")
        print("New cart: ()")
    else:
        print("Operation cancelled.")

# Function to show cart statistics
def show_cart_statistics():
    if not cart:
        print("❌ Your cart is empty!")
        return
    
    print("\n" + "=" * 50)
    print("           CART STATISTICS")
    print("=" * 50)
    
    print(f"Total Items: {len(cart)}")
    print(f"Unique Products: {len(set(cart))}")
    print(f"Duplicate Items: {len(cart) - len(set(cart))}")
    
    print("\n📊 PRODUCT DISTRIBUTION:")
    print("-" * 30)
    for product in set(cart):
        count = cart.count(product)
        percentage = (count / len(cart)) * 100
        print(f"{product:<15}: {count:>2} ({percentage:5.1f}%)")
    
    print("-" * 30)

# Main menu program
def main():
    global cart
    
    print("=" * 70)
    print("           SHOPPING CART SYSTEM")
    print("                 (Using Tuples)")
    print("=" * 70)
    print("Welcome to the Tuple-based Shopping Cart!")
    print("Initial cart contains:", cart)
    
    while True:
        print("\n" + "=" * 60)
        print("                 MAIN MENU")
        print("=" * 60)
        print("1. View All Products")
        print("2. Add Product (Tuple → List → Tuple)")
        print("3. Remove Product (Tuple → List → Tuple)")
        print("4. Count Product Occurrences")
        print("5. Display First Three Items (Slicing)")
        print("6. Search Products")
        print("7. Demonstrate Tuple Slicing")
        print("8. Demonstrate Tuple Methods")
        print("9. Show Cart Statistics")
        print("10. Clear Entire Cart")
        print("11. Exit")
        print("=" * 60)
        
        try:
            choice = input("Enter your choice (1-11): ").strip()
            
            if choice == '1':
                display_all_products()
            elif choice == '2':
                add_product()
            elif choice == '3':
                remove_product()
            elif choice == '4':
                count_product()
            elif choice == '5':
                display_first_three()
            elif choice == '6':
                search_products()
            elif choice == '7':
                demonstrate_slicing()
            elif choice == '8':
                demonstrate_tuple_methods()
            elif choice == '9':
                show_cart_statistics()
            elif choice == '10':
                clear_cart()
            elif choice == '11':
                print("\n" + "=" * 50)
                print("    Thank you for using Shopping Cart System!")
                print(f"    Final cart: {cart}")
                print(f"    Total items: {len(cart)}")
                print("=" * 50)
                break
            else:
                print("❌ Invalid choice! Please enter a number between 1-11.")
                
        except ValueError:
            print("❌ Error: Please enter a valid number!")
        except KeyboardInterrupt:
            print("\n\n⚠ Program interrupted by user. Exiting...")
            break
        except Exception as e:
            print(f"❌ An unexpected error occurred: {e}")

# Run the program
if __name__ == "__main__":
    main()