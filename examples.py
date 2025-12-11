"""
Example usage of Roller API Client
"""

import argparse
from roller_client import RollerAPIClient
from models import (
    BookingItem, Product, Customer, Payment,
    Staff, Ticket, Revenue, Attendance
)
from datetime import datetime, timedelta


def example_1_get_recent_bookings(date=None):
    """Example 1: Get bookings for a specified date range"""
    print("\n=== Example 1: Get Recent Bookings ===")

    client = RollerAPIClient()

    # Use provided date or default to today as end_date
    end_date = date or datetime.now().strftime('%Y-%m-%d')
    # start_date is 1 day before end_date
    end_date_obj = datetime.strptime(end_date, '%Y-%m-%d')
    start_date = (end_date_obj - timedelta(days=1)).strftime('%Y-%m-%d')

    print(f"Date Range: {start_date} to {end_date}")

    # Get bookings
    bookings_response = client.get_bookings(
        start_date=start_date,
        end_date=end_date,
        page_size=50,
        page_number=1
    )
    
    print(f"Total bookings found: {bookings_response['totalItems']}")
    print(f"Page {bookings_response['currentPage']} of {bookings_response['totalPages']}")
    
    # Convert to model objects
    bookings = [BookingItem.from_dict(item) for item in bookings_response['items']]
    
    for booking in bookings[:5]:  # Show first 5
        print(f"\nBooking Reference: {booking.booking_reference}")
        print(f"  Customer ID: {booking.booking_customer_id}")
        print(f"  Product ID: {booking.product_id}")
        print(f"  Status: {booking.booking_status}")
        print(f"  Quantity: {booking.quantity}")


def example_2_get_all_products():
    """Example 2: Get all products with pagination"""
    print("\n=== Example 2: Get All Products ===")
    
    client = RollerAPIClient()
    
    # Get all products using helper method
    all_products = client.get_all_pages('get_products')
    
    print(f"Total products retrieved: {len(all_products)}")
    
    # Convert to model objects
    products = [Product.from_dict(item) for item in all_products]
    
    # Group by product type
    by_type = {}
    for product in products:
        if product.product_type not in by_type:
            by_type[product.product_type] = []
        by_type[product.product_type].append(product)
    
    print("\nProducts by type:")
    for product_type, items in by_type.items():
        print(f"  {product_type}: {len(items)} products")
    
    # Show some products with prices
    print("\nSample products with prices:")
    for product in products[:10]:
        if product.cost:
            print(f"  {product.name}: ${product.cost}")


def example_3_get_customer_info(date=None):
    """Example 3: Get customer information"""
    print("\n=== Example 3: Get Customer Information ===")

    client = RollerAPIClient()

    # Use provided date or default to today as end_date
    end_date = date or datetime.now().strftime('%Y-%m-%d')
    # start_date is 1 day before end_date
    end_date_obj = datetime.strptime(end_date, '%Y-%m-%d')
    start_date = (end_date_obj - timedelta(days=1)).strftime('%Y-%m-%d')

    print(f"Date Range: {start_date} to {end_date}")

    customers_response = client.get_customers(
        start_date=start_date,
        end_date=end_date
    )
    
    print(f"Customers found: {customers_response['totalItems']}")
    
    # Convert to model objects
    customers = [Customer.from_dict(item) for item in customers_response['items']]
    
    for customer in customers[:5]:
        print(f"\n{customer.first_name} {customer.last_name}")
        print(f"  Email: {customer.email}")
        print(f"  Marketing: {'Yes' if customer.accept_marketing else 'No'}")
        print(f"  Country: {customer.country}")


def example_4_revenue_analysis(date=None):
    """Example 4: Analyze revenue data"""
    print("\n=== Example 4: Revenue Analysis ===")

    client = RollerAPIClient()

    # Use provided date or default to today as end_date
    end_date = date or datetime.now().strftime('%Y-%m-%d')
    # start_date is 1 day before end_date
    end_date_obj = datetime.strptime(end_date, '%Y-%m-%d')
    start_date = (end_date_obj - timedelta(days=1)).strftime('%Y-%m-%d')

    print(f"Date Range: {start_date} to {end_date}")

    revenues_response = client.get_revenues(
        start_date=start_date,
        end_date=end_date,
        page_number=1
    )
    
    print(f"Revenue records found: {len(revenues_response['items'])}")
    
    # Convert to model objects
    revenues = [Revenue.from_dict(item) for item in revenues_response['items']]
    
    # Calculate totals
    total_net_revenue = sum(r.net_revenue for r in revenues)
    total_funds_received = sum(r.funds_received for r in revenues)
    total_deferred = sum(r.deferred_revenue for r in revenues)
    
    print(f"\nRevenue Summary:")
    print(f"  Net Revenue: ${total_net_revenue:,.2f}")
    print(f"  Funds Received: ${total_funds_received:,.2f}")
    print(f"  Deferred Revenue: ${total_deferred:,.2f}")
    
    # Group by payment type
    by_payment_type = {}
    for revenue in revenues:
        if revenue.payment_type not in by_payment_type:
            by_payment_type[revenue.payment_type] = 0
        by_payment_type[revenue.payment_type] += revenue.funds_received
    
    print("\nRevenue by Payment Type:")
    for payment_type, amount in by_payment_type.items():
        print(f"  {payment_type}: ${amount:,.2f}")


def example_5_staff_and_devices():
    """Example 5: Get staff and device information"""
    print("\n=== Example 5: Staff and Devices ===")
    
    client = RollerAPIClient()
    
    # Get staff
    staff_response = client.get_staff()
    print(f"Total staff members: {staff_response['totalItems']}")
    
    staff_members = [Staff.from_dict(item) for item in staff_response['items']]
    
    print("\nStaff by role:")
    by_role = {}
    for staff in staff_members:
        if staff.role not in by_role:
            by_role[staff.role] = []
        by_role[staff.role].append(staff)
    
    for role, members in by_role.items():
        print(f"  {role}: {len(members)} members")
    
    # Get devices
    devices_response = client.get_devices()
    print(f"\nTotal devices: {devices_response['totalItems']}")
    
    print("\nActive devices:")
    for device in devices_response['items'][:10]:
        if device['deviceStatus'] == 'Active':
            print(f"  {device['deviceName']} (ID: {device['deviceId']})")


def example_6_attendance_tracking(date=None):
    """Example 6: Track attendance"""
    print("\n=== Example 6: Attendance Tracking ===")

    client = RollerAPIClient()

    # Use provided date or default to today as end_date
    end_date = date or datetime.now().strftime('%Y-%m-%d')
    # start_date is 1 day before end_date
    end_date_obj = datetime.strptime(end_date, '%Y-%m-%d')
    start_date = (end_date_obj - timedelta(days=1)).strftime('%Y-%m-%d')

    print(f"Date Range: {start_date} to {end_date}")

    attendance_response = client.get_attendance(
        start_date=start_date,
        end_date=end_date
    )
    
    print(f"Total check-ins: {attendance_response['totalItems']}")
    
    # Convert to model objects
    attendances = [Attendance.from_dict(item) for item in attendance_response['items']]
    
    # Group by product
    by_product = {}
    for attendance in attendances:
        if attendance.product_name not in by_product:
            by_product[attendance.product_name] = 0
        by_product[attendance.product_name] += 1
    
    print("\nCheck-ins by product:")
    for product, count in sorted(by_product.items(), key=lambda x: x[1], reverse=True):
        print(f"  {product}: {count} check-ins")


def example_6b_recent_attendances(date=None):
    """Example 6b: Get attendances from the last 30 minutes"""
    print("\n=== Example 6b: Recent Attendances (Last 30 Minutes) ===")

    client = RollerAPIClient()

    # Use provided date or default to today as end_date
    end_date = date or datetime.now().strftime('%Y-%m-%d')
    # start_date is 1 day before end_date
    end_date_obj = datetime.strptime(end_date, '%Y-%m-%d')
    start_date = (end_date_obj - timedelta(days=1)).strftime('%Y-%m-%d')

    print(f"Date Range: {start_date} to {end_date}")

    attendance_response = client.get_attendance(
        start_date=start_date,
        end_date=end_date
    )

    # Get current time and 30 minutes ago
    now = datetime.now()
    thirty_min_ago = now - timedelta(minutes=30)

    print(f"Current time: {now.strftime('%H:%M:%S')}")
    print(f"Looking for check-ins since: {thirty_min_ago.strftime('%H:%M:%S')}")

    # Filter attendances from last 30 minutes
    recent_attendances = []
    for item in attendance_response['items']:
        checkin_str = item.get('checkInDateTime')
        if checkin_str:
            # Parse ISO format timestamp (handles both Z and +00:00 formats)
            checkin_time = datetime.fromisoformat(checkin_str.replace('Z', '+00:00'))
            # Convert to local time for comparison (remove timezone info)
            checkin_time = checkin_time.replace(tzinfo=None)

            if checkin_time >= thirty_min_ago:
                recent_attendances.append({
                    'time': checkin_time,
                    'product': item.get('productName'),
                    'receipt': item.get('receiptNumber'),
                    'booking_ref': item.get('bookingReference')
                })

    # Sort by time (most recent first)
    recent_attendances.sort(key=lambda x: x['time'], reverse=True)

    print(f"\nFound {len(recent_attendances)} check-ins in the last 30 minutes:")

    if recent_attendances:
        for att in recent_attendances:
            time_str = att['time'].strftime('%H:%M:%S')
            mins_ago = int((now - att['time']).total_seconds() / 60)
            print(f"\n  [{time_str}] ({mins_ago} min ago)")
            print(f"    Product: {att['product']}")
            print(f"    Receipt: {att['receipt']}")
            print(f"    Booking: {att['booking_ref']}")
    else:
        print("  No check-ins found in the last 30 minutes")


def example_7_gift_cards_and_discounts(date=None):
    """Example 7: Get gift cards and discounts"""
    print("\n=== Example 7: Gift Cards and Discounts ===")

    client = RollerAPIClient()

    # Use provided date or default to today as end_date
    end_date = date or datetime.now().strftime('%Y-%m-%d')
    # start_date is 1 day before end_date
    end_date_obj = datetime.strptime(end_date, '%Y-%m-%d')
    start_date = (end_date_obj - timedelta(days=1)).strftime('%Y-%m-%d')

    print(f"Date Range: {start_date} to {end_date}")

    gift_cards_response = client.get_gift_cards(
        start_date=start_date,
        end_date=end_date
    )
    
    print(f"Gift cards: {gift_cards_response['totalItems']}")
    
    if gift_cards_response['items']:
        total_balance = sum(item['balance'] for item in gift_cards_response['items'])
        total_initial = sum(item['initialValue'] for item in gift_cards_response['items'])
        print(f"  Total balance: ${total_balance:,.2f}")
        print(f"  Total initial value: ${total_initial:,.2f}")
        print(f"  Total redeemed: ${total_initial - total_balance:,.2f}")
    
    # Get discounts
    discounts_response = client.get_discounts()
    print(f"\nTotal discounts: {discounts_response['totalItems']}")
    
    print("\nActive discounts:")
    for discount in discounts_response['items'][:5]:
        print(f"  {discount['name']}: {discount['percentOff']}% off")
        if discount['codes']:
            print(f"    Codes: {', '.join(discount['codes'][:3])}")


def example_8_membership_data(date=None):
    """Example 8: Get membership information"""
    print("\n=== Example 8: Membership Data ===")

    client = RollerAPIClient()

    # Use provided date or default to today
    target_date = date or datetime.now().strftime('%Y-%m-%d')
    print(f"Date: {target_date}")

    # Get membership redemptions
    redemptions = client.get_membership_redemptions(date=target_date)
    print(f"Membership redemptions: {len(redemptions)}")

    # Get membership statuses
    statuses = client.get_membership_statuses(date=target_date)
    print(f"Membership status changes: {len(statuses)}")

    if statuses:
        print("\nStatus changes:")
        for status in statuses[:5]:
            print(f"  Ticket {status['ticketId']}: {status['previousStatus']} → {status['newStatus']}")

    # Get membership credits
    credits = client.get_membership_credits(date=target_date)
    print(f"\nMembership credit transactions: {len(credits)}")


def example_8b_membership_types_and_members(date=None):
    """Example 8b: Get membership types and active members"""
    print("\n=== Example 8b: Membership Types & Active Members ===")

    client = RollerAPIClient()

    # Use provided date or default to today as end_date
    end_date = date or datetime.now().strftime('%Y-%m-%d')
    # start_date is 1 day before end_date
    end_date_obj = datetime.strptime(end_date, '%Y-%m-%d')
    start_date = (end_date_obj - timedelta(days=1)).strftime('%Y-%m-%d')

    print(f"Date Range: {start_date} to {end_date}")

    # 1. Get all membership types (from products)
    print("\n--- MEMBERSHIP TYPES ---")
    all_products = client.get_all_pages('get_products')

    membership_types = [
        p for p in all_products
        if p.get('productType', '').lower() == 'membership'
    ]

    print(f"Total membership types available: {len(membership_types)}")

    if membership_types:
        print("\nMembership plans:")
        for membership in membership_types[:10]:  # Show first 10
            print(f"\n  {membership.get('name', 'Unnamed')}")
            print(f"    ID: {membership.get('productId')}")
            print(f"    Cost: ${membership.get('cost', 0)}")
            print(f"    Sub-type: {membership.get('productSubType', 'N/A')}")
            print(f"    Status: {membership.get('productStatus', 'N/A')}")

    # 2. Get active members (from tickets)
    print("\n\n--- ACTIVE MEMBERS (Tickets for Date Range) ---")
    tickets_response = client.get_tickets(
        start_date=start_date,
        end_date=end_date
    )

    # Filter for membership tickets
    membership_tickets = [
        t for t in tickets_response.get('items', [])
        if t.get('productType', '').lower() == 'membership'
    ]

    print(f"Total membership tickets today: {len(membership_tickets)}")

    if membership_tickets:
        # Group by product
        by_membership_type = {}
        for ticket in membership_tickets:
            product_id = ticket.get('productId', 'Unknown')
            if product_id not in by_membership_type:
                by_membership_type[product_id] = []
            by_membership_type[product_id].append(ticket)

        print("\nMembers by membership type:")
        for product_id, tickets in by_membership_type.items():
            # Find the product name
            product_name = next(
                (p['name'] for p in membership_types if p.get('productId') == product_id),
                f"Product {product_id}"
            )
            print(f"  {product_name}: {len(tickets)} members")

        # Show some active members
        print("\nSample active members:")
        for ticket in membership_tickets[:5]:
            print(f"\n  Member: {ticket.get('name', 'N/A')}")
            print(f"    Ticket ID: {ticket.get('ticketId')}")
            print(f"    Expiry: {ticket.get('expiryDate', 'N/A')}")
            print(f"    Created: {ticket.get('createdDate', 'N/A')}")

    # 3. Get membership activity for selected date
    print("\n\n--- MEMBERSHIP ACTIVITY ---")

    # Redemptions
    redemptions = client.get_membership_redemptions(date=end_date)
    print(f"Redemptions: {len(redemptions)}")

    if redemptions:
        # Calculate total credits used
        total_credits = sum(r.get('creditsRedeemed', 0) for r in redemptions)
        print(f"Total credits redeemed: {total_credits}")

        print("\nRecent redemptions:")
        for redemption in redemptions[:10]:
            print(f"  Ticket {redemption.get('ticketId')}: {redemption}")

    # Status changes
    statuses = client.get_membership_statuses(date=end_date)
    print(f"\nStatus changes: {len(statuses)}")

    if statuses:
        status_summary = {}
        for status in statuses:
            new_status = status.get('newStatus', 'Unknown')
            status_summary[new_status] = status_summary.get(new_status, 0) + 1

        print("Status change summary:")
        for status, count in status_summary.items():
            print(f"  → {status}: {count}")

    # Credits
    credits = client.get_membership_credits(date=end_date)
    print(f"\nCredit transactions: {len(credits)}")

    if credits:
        total_added = sum(c.get('creditsAdded', 0) for c in credits if c.get('creditsAdded', 0) > 0)
        total_removed = sum(abs(c.get('creditsAdded', 0)) for c in credits if c.get('creditsAdded', 0) < 0)
        print(f"  Credits added: {total_added}")
        print(f"  Credits removed: {total_removed}")
        print(f"  Net change: {total_added - total_removed}")


def example_9_locations_and_categories():
    """Example 9: Get locations and reporting categories"""
    print("\n=== Example 9: Locations and Reporting Categories ===")
    
    client = RollerAPIClient()
    
    # Get locations
    locations_response = client.get_locations()
    print(f"Total locations: {locations_response['totalItems']}")
    
    print("\nLocations:")
    for location in locations_response['items']:
        print(f"  {location['name']} (ID: {location['locationId']})")
        print(f"    Multiple bookings: {'Yes' if location['allowMultipleBookings'] else 'No'}")
    
    # Get reporting categories
    categories = client.get_reporting_categories()
    print(f"\nReporting categories: {len(categories)}")
    
    def print_categories(cats, indent=0):
        for cat in cats:
            print(f"{'  ' * indent}{cat['name']}")
            if cat.get('categories'):
                print_categories(cat['categories'], indent + 1)
    
    print("\nCategory tree:")
    print_categories(categories)


def example_10_comprehensive_daily_report(date=None):
    """Example 10: Generate comprehensive report for date range"""
    print("\n=== Example 10: Comprehensive Report ===")

    client = RollerAPIClient()

    # Use provided date or default to today as end_date
    end_date = date or datetime.now().strftime('%Y-%m-%d')
    # start_date is 1 day before end_date
    end_date_obj = datetime.strptime(end_date, '%Y-%m-%d')
    start_date = (end_date_obj - timedelta(days=1)).strftime('%Y-%m-%d')

    print(f"Generating report for: {start_date} to {end_date}")
    print("=" * 50)

    # Bookings
    bookings = client.get_bookings(start_date=start_date, end_date=end_date)
    print(f"\n📅 Bookings: {bookings['totalItems']}")

    # Customers
    customers = client.get_customers(start_date=start_date, end_date=end_date)
    print(f"👥 New/Updated Customers: {customers['totalItems']}")

    # Attendance
    attendance = client.get_attendance(start_date=start_date, end_date=end_date)
    print(f"✓ Check-ins: {attendance['totalItems']}")

    # Payments
    payments = client.get_payments(start_date=start_date, end_date=end_date)
    total_payments = sum(item['total'] for item in payments['items'])
    print(f"💰 Payments: {payments['totalItems']} (${total_payments:,.2f})")

    # Revenues
    revenues = client.get_revenues(start_date=start_date, end_date=end_date)
    total_revenue = sum(item['netRevenue'] for item in revenues['items'])
    print(f"💵 Net Revenue: ${total_revenue:,.2f}")

    # Tickets
    tickets = client.get_tickets(start_date=start_date, end_date=end_date)
    print(f"🎫 Tickets Issued: {tickets['totalItems']}")

    print("\n" + "=" * 50)
    print("Report generation complete!")


if __name__ == "__main__":
    """
    Run all examples with optional command-line arguments

    Usage:
        python examples.py                    # Use today's date
        python examples.py --date 2025-12-05  # Use specific date
        python examples.py -d 2025-12-05      # Short form

    Note: Make sure you have:
    1. Created .env file with your credentials
    2. Installed requirements: pip install -r requirements.txt
    """

    # Parse command-line arguments
    parser = argparse.ArgumentParser(
        description='Run Roller API examples with optional date parameter',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        '-d', '--date',
        type=str,
        default=None,
        help='Date for examples in YYYY-MM-DD format (default: today)'
    )

    args = parser.parse_args()

    # Validate date format if provided
    if args.date:
        try:
            datetime.strptime(args.date, '%Y-%m-%d')
        except ValueError:
            print("❌ Error: Invalid date format. Please use YYYY-MM-DD")
            exit(1)

    try:
        print("\n" + "=" * 60)
        print("ROLLER API CLIENT - USAGE EXAMPLES")
        if args.date:
            print(f"Running examples for date: {args.date}")
        else:
            print(f"Running examples for date: {datetime.now().strftime('%Y-%m-%d')} (today)")
        print("=" * 60)

        # Run examples one by one with date parameter
        example_1_get_recent_bookings(date=args.date)
        example_2_get_all_products()
        example_3_get_customer_info(date=args.date)
        example_4_revenue_analysis(date=args.date)
        example_5_staff_and_devices()
        example_6_attendance_tracking(date=args.date)
        example_6b_recent_attendances(date=args.date)
        example_7_gift_cards_and_discounts(date=args.date)
        example_8_membership_data(date=args.date)
        example_8b_membership_types_and_members(date=args.date)
        example_9_locations_and_categories()
        example_10_comprehensive_daily_report(date=args.date)

        print("\n" + "=" * 60)
        print("All examples completed successfully!")
        print("=" * 60 + "\n")

    except Exception as e:
        print(f"\n❌ Error running examples: {e}")
        print("\nMake sure you have:")
        print("1. Created .env file with valid credentials")
        print("2. Installed requirements: pip install -r requirements.txt")
        print("3. Have network connectivity to Roller API")
        print("4. Date format is YYYY-MM-DD")
