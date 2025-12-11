"""
Get membership redemptions with timezone conversion and related booking/customer details
"""

import argparse
from roller_client import RollerAPIClient
from datetime import datetime, timedelta
import pytz


def convert_utc_to_est(utc_datetime_str):
    """
    Convert UTC datetime string to EST/EDT

    Args:
        utc_datetime_str: UTC datetime in ISO format (e.g., "2025-12-10T14:30:00Z")

    Returns:
        datetime object in EST/EDT timezone
    """
    # Parse the UTC datetime
    if utc_datetime_str.endswith('Z'):
        utc_datetime_str = utc_datetime_str.replace('Z', '+00:00')

    utc_dt = datetime.fromisoformat(utc_datetime_str)

    # Define timezones
    utc_tz = pytz.UTC
    est_tz = pytz.timezone('America/New_York')

    # If datetime is naive (no timezone), assume UTC
    if utc_dt.tzinfo is None:
        utc_dt = utc_tz.localize(utc_dt)

    # Convert to EST/EDT
    est_dt = utc_dt.astimezone(est_tz)

    return est_dt


def get_booking_details(client, booking_reference):
    """
    Get booking details for a specific booking reference

    Args:
        client: RollerAPIClient instance
        booking_reference: Booking reference string (ROLLER Booking ID)

    Returns:
        dict: Full booking details or None if not found
    """
    try:
        # Directly fetch booking by bookingReference
        booking = client.get_booking_by_id(booking_reference)
        return booking
    except Exception as e:
        print(f"  ⚠️ Error fetching booking {booking_reference}: {e}")
        return None


def get_customer_details(client, customer_id):
    """
    Get customer details for a specific customer ID

    Args:
        client: RollerAPIClient instance
        customer_id: Customer ID

    Returns:
        dict: Customer details or None if not found
    """
    try:
        # Directly fetch customer by ID
        customer = client.get_customer_by_id(customer_id)
        return customer
    except Exception as e:
        print(f"  ⚠️ Error fetching customer {customer_id}: {e}")
        return None


def get_redemptions_with_details(date=None):
    """
    Get membership redemptions with timezone conversion and related details

    Args:
        date: Date in YYYY-MM-DD format (default: today)
    """
    client = RollerAPIClient()

    # Use provided date or default to today
    target_date = date or datetime.now().strftime('%Y-%m-%d')

    print("=" * 80)
    print(f"MEMBERSHIP REDEMPTIONS FOR {target_date}")
    print("=" * 80)

    # Get membership redemptions
    print(f"\nFetching redemptions...")
    redemptions = client.get_membership_redemptions(date=target_date)

    print(f"✓ Found {len(redemptions)} redemption(s)\n")

    if not redemptions:
        print("No redemptions found for this date.")
        return

    # Process each redemption
    for i, redemption in enumerate(redemptions, 1):
        print("-" * 80)
        print(f"REDEMPTION #{i}")
        print("-" * 80)

        # Basic redemption info
        ticket_id = redemption.get('ticketId', 'N/A')
        booking_reference = redemption.get('bookingReference', 'N/A')
        credits_redeemed = redemption.get('creditsRedeemed', 0)
        product_name = redemption.get('productName', 'N/A')

        print(f"Ticket ID: {ticket_id}")
        print(f"Booking Reference: {booking_reference}")
        print(f"Credits Redeemed: {credits_redeemed}")
        print(f"Product: {product_name}")

        # Convert redemption datetime from UTC to EST
        redemption_datetime_utc = redemption.get('redemptionDate')
        if redemption_datetime_utc:
            try:
                est_dt = convert_utc_to_est(redemption_datetime_utc)
                # Extract and display redemption date
                # redemption_date = est_dt.strftime('%Y-%m-%d')
                print(f"\nRedemption Date: {est_dt}")
                print(f"Redemption Time (UTC): {redemption_datetime_utc}")
                print(f"Redemption Time (EST): {est_dt.strftime('%Y-%m-%d %I:%M:%S %p %Z')}")
            except Exception as e:
                print(f"\n⚠️ Error converting datetime: {e}")
                print(f"Redemption Time (UTC): {redemption_datetime_utc}")

        # Get booking details using booking reference
        if booking_reference and booking_reference != 'N/A':
            print(f"\n--- Booking Details (Reference: {booking_reference}) ---")
            booking = get_booking_details(client, booking_reference)

            if booking:
                print(f"✓ Booking Found")
                print(f"  Unique ID: {booking.get('uniqueId', 'N/A')}")
                print(f"  Booking Name: {booking.get('name', 'N/A')}")
                print(f"  Customer ID: {booking.get('customerId', 'N/A')}")
                print(f"  Status: {booking.get('status', 'N/A')}")
                print(f"  Source: {booking.get('source', 'N/A')}")
                print(f"  Created: {booking.get('createdDate', 'N/A')}")

                print(f"\n  Financial Details:")
                print(f"    Total: ${booking.get('total', 0)}")
                print(f"    Remainder: ${booking.get('remainder', 0)}")
                print(f"    Discount: ${booking.get('discount', 0)}")
                print(f"    Fees: ${booking.get('fees', 0)}")

                if booking.get('comments'):
                    print(f"\n  Comments: {booking['comments']}")

                # Show booking items if available
                items = booking.get('items', [])
                if items:
                    print(f"\n  Booking Items ({len(items)}):")
                    for idx, item in enumerate(items, 1):
                        print(f"    Item {idx}:")
                        print(f"      Product ID: {item.get('productId', 'N/A')}")
                        print(f"      Quantity: {item.get('quantity', 'N/A')}")
                        print(f"      Cost: ${item.get('cost', 0)}")
                        if item.get('bookingDate'):
                            print(f"      Date: {item.get('bookingDate')}")
                        if item.get('sessionStartTime') and item.get('sessionEndTime'):
                            print(f"      Session: {item.get('sessionStartTime')} - {item.get('sessionEndTime')}")

                # Get customer details if customer ID is available
                customer_id = booking.get('customerId')
                if customer_id:
                    print(f"\n--- Customer Details (ID: {customer_id}) ---")
                    customer = get_customer_details(client, customer_id)

                    if customer:
                        print(f"✓ Customer Found")
                        print(f"  Name: {customer.get('firstName', '')} {customer.get('lastName', '')}")
                        print(f"  Email: {customer.get('email', 'N/A')}")
                        print(f"  Phone: {customer.get('phone', 'N/A')}")

                        # Show additional customer details
                        if customer.get('dateOfBirth'):
                            print(f"  Date of Birth: {customer['dateOfBirth']}")
                        if customer.get('gender'):
                            print(f"  Gender: {customer['gender']}")

                        print(f"  Marketing Opt-in: {'Yes' if customer.get('acceptMarketing') else 'No'}")

                        # Show address if available
                        address = customer.get('address')
                        if address and any(address.values()):
                            print(f"\n  Address:")
                            if address.get('street'):
                                print(f"    {address['street']}")
                            city_line = []
                            if address.get('city'):
                                city_line.append(address['city'])
                            if address.get('state'):
                                city_line.append(address['state'])
                            if address.get('postcode'):
                                city_line.append(address['postcode'])
                            if city_line:
                                print(f"    {', '.join(city_line)}")
                            if address.get('country'):
                                print(f"    {address['country']}")

                        # Show customer flags if available
                        flags = customer.get('flags', [])
                        if flags:
                            print(f"\n  Customer Flags:")
                            for flag in flags:
                                flag_type = flag.get('type', 'Unknown')
                                comment = flag.get('comment', '')
                                expiry = flag.get('expiryDate', '')
                                flag_info = f"    • {flag_type}"
                                if comment:
                                    flag_info += f": {comment}"
                                if expiry:
                                    flag_info += f" (expires: {expiry})"
                                print(flag_info)
                    else:
                        print(f"  ✗ Customer not found")
            else:
                print(f"  ✗ Booking not found")

        print()  # Empty line between redemptions

    print("=" * 80)
    print(f"SUMMARY: Processed {len(redemptions)} redemption(s)")
    print("=" * 80)


if __name__ == "__main__":
    """
    Run redemptions script with optional date parameter

    Usage:
        python get_redemptions.py                    # Use today's date
        python get_redemptions.py --date 2025-12-05  # Use specific date
        python get_redemptions.py -d 2025-12-05      # Short form

    Requirements:
        pip install pytz  # For timezone conversion
    """

    # Parse command-line arguments
    parser = argparse.ArgumentParser(
        description='Get membership redemptions with timezone conversion and booking/customer details',
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument(
        '-d', '--date',
        type=str,
        default=None,
        help='Date for redemptions in YYYY-MM-DD format (default: today)'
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
        get_redemptions_with_details(date=args.date)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nMake sure you have:")
        print("1. Created .env file with valid credentials")
        print("2. Installed requirements: pip install -r requirements.txt pytz")
        print("3. Have network connectivity to Roller API")
