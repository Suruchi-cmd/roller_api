"""
Roller Data API Client
Complete Python implementation for Roller Data API
"""

import os
import requests
from dotenv import load_dotenv
from typing import Optional, Dict, List, Any
from datetime import datetime, timedelta

# Load environment variables
load_dotenv()


class RollerAPIClient:
    """
    Main client for interacting with Roller Data API
    """
    
    def __init__(self, client_id: str = None, client_secret: str = None, base_url: str = None):
        """
        Initialize the Roller API client
        
        Args:
            client_id: OAuth client ID (or set ROLLER_CLIENT_ID env var)
            client_secret: OAuth client secret (or set ROLLER_CLIENT_SECRET env var)
            base_url: API base URL (default: https://api.roller.app)
        """
        self.client_id = client_id or os.getenv('ROLLER_CLIENT_ID')
        self.client_secret = client_secret or os.getenv('ROLLER_CLIENT_SECRET')
        self.base_url = base_url or os.getenv('ROLLER_API_URL', 'https://api.roller.app')
        self.access_token = None
        self.token_expires_at = None
        
        if not self.client_id or not self.client_secret:
            raise ValueError("client_id and client_secret are required")
    
    def _get_headers(self) -> Dict[str, str]:
        """Get headers for API requests"""
        if not self.access_token or self._token_expired():
            self._refresh_token()
        
        return {
            'Authorization': f'Bearer {self.access_token}',
            'Content-Type': 'application/json'
        }
    
    def _token_expired(self) -> bool:
        """Check if access token has expired"""
        if not self.token_expires_at:
            return True
        return datetime.now() >= self.token_expires_at
    
    def _refresh_token(self) -> None:
        """Get a new access token"""
        url = f"{self.base_url}/token"
        payload = {
            "client_id": self.client_id,
            "client_secret": self.client_secret
        }
        
        try:
            response = requests.post(url, json=payload)
            response.raise_for_status()
            data = response.json()
            
            self.access_token = data.get('access_token')
            expires_in = data.get('expires_in', 3600)
            self.token_expires_at = datetime.now() + timedelta(seconds=expires_in)
            
        except requests.exceptions.RequestException as e:
            raise Exception(f"Failed to get access token: {e}")
    
    def _make_request(self, method: str, endpoint: str, params: Dict = None, data: Dict = None) -> Any:
        """
        Make API request
        
        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint path
            params: Query parameters
            data: Request body data
            
        Returns:
            Response JSON data
        """
        url = f"{self.base_url}/{endpoint}"
        headers = self._get_headers()
        
        try:
            response = requests.request(
                method=method,
                url=url,
                headers=headers,
                params=params,
                json=data
            )
            response.raise_for_status()
            return response.json()
            
        except requests.exceptions.RequestException as e:
            print(f"API Error: {e}")
            if hasattr(e.response, 'text'):
                print(f"Response: {e.response.text}")
            raise
    
    # ==================== BOOKINGS ====================
    
    def get_bookings(self, start_date: str, end_date: str, 
                     page_size: int = 500, page_number: int = 1) -> Dict:
        """
        Get booking items
        
        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            page_size: Number of items per page (max 500)
            page_number: Page number
            
        Returns:
            Dictionary containing booking items
        """
        params = {
            'pageSize': page_size,
            'pageNumber': page_number,
            'startDate': start_date,
            'endDate': end_date
        }
        return self._make_request('GET', 'data/bookingitems', params=params)

    def get_booking_by_id(self, booking_id: str) -> Dict:
        """
        Get detailed booking information by booking ID

        Args:
            booking_id: Can be either:
                       - uniqueId (UUID format): "3c3aa180-bf44-4f0c-92a2-0cd120596014"
                       - bookingReference (ROLLER Booking ID): "12345678"

        Returns:
            Dictionary containing detailed booking information including:
            - bookingReference: ROLLER Booking ID
            - externalId: External Booking ID (if posted via API)
            - uniqueId: Unique Booking ID
            - createdDate: DateTime the booking was made
            - source: Application that created the booking (VenueManager, POS, Online, etc.)
            - status: Current payment status (Draft, Paid, Cancelled, etc.)
            - name: Title of the booking
            - customerId: ID of the booking owner
            - companyId: ID of the company who made the booking
            - comments: Additional information about the booking
            - total: Total cost of the booking
            - remainder: Amount owing on the booking
            - fees: Amount of booking fees applied
            - discount: Discount amount applied
            - items: Array of booking items with details:
                - bookingItemId: Unique ID of item within booking
                - productId: ID of the product
                - quantity: Quantity of the booking item
                - bookingDate: Date the item is valid for
                - bookingEndDate: Date the item is valid until
                - sessionStartTime: Session start time (24hr format)
                - sessionEndTime: Session end time (24hr format)
                - tickets: Array of booking tickets
                - cost: Unit cost for each quantity
                - discount: Discount against this item
                - modifiers: Array of modifiers
            - deviceId: POS device ID used for sale (if applicable)
            - posNotes: Notes saved from POS

        Example:
            client = RollerAPIClient()

            # Using bookingReference (ROLLER Booking ID)
            booking = client.get_booking_by_id("12345678")

            # Or using uniqueId (UUID)
            booking = client.get_booking_by_id("3c3aa180-bf44-4f0c-92a2-0cd120596014")

            print(f"Booking Reference: {booking['bookingReference']}")
            print(f"Status: {booking['status']}")
            print(f"Total: ${booking['total']}")
        """
        return self._make_request('GET', f'bookings/{booking_id}')

    # ==================== GXS SURVEYS ====================
    
    def get_gxs_surveys(self, start_date: str, end_date: str,
                        page_size: int = 500, page_number: int = 1) -> Dict:
        """Get GXS survey data"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number,
            'startDate': start_date,
            'endDate': end_date
        }
        return self._make_request('GET', 'reporting/gxs', params=params)
    
    # ==================== TICKETS ====================
    
    def get_tickets(self, start_date: str, end_date: str,
                    page_size: int = 500, page_number: int = 1) -> Dict:
        """Get ticket information"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number,
            'startDate': start_date,
            'endDate': end_date
        }
        return self._make_request('GET', 'data/tickets', params=params)
    
    # ==================== PAYMENTS ====================
    
    def get_payments(self, start_date: str, end_date: str,
                     page_size: int = 500, page_number: int = 1) -> Dict:
        """Get booking payment details"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number,
            'startDate': start_date,
            'endDate': end_date
        }
        return self._make_request('GET', 'data/bookingpayments', params=params)
    
    # ==================== GIFT CARDS ====================
    
    def get_gift_cards(self, start_date: str, end_date: str,
                       page_size: int = 500, page_number: int = 1) -> Dict:
        """Get gift card information"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number,
            'startDate': start_date,
            'endDate': end_date
        }
        return self._make_request('GET', 'data/giftcards', params=params)
    
    # ==================== PRODUCTS ====================
    
    def get_products(self, page_size: int = 500, page_number: int = 1) -> Dict:
        """Get product catalog"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number
        }
        return self._make_request('GET', 'data/products', params=params)
    
    # ==================== STAFF ====================
    
    def get_staff(self, page_size: int = 500, page_number: int = 1) -> Dict:
        """Get staff member information"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number
        }
        return self._make_request('GET', 'data/staffs', params=params)
    
    # ==================== REPORTING CATEGORIES ====================
    
    def get_reporting_categories(self) -> List[Dict]:
        """Get revenue reporting categories"""
        return self._make_request('GET', 'data/reportingcategories')
    
    # ==================== WAIVERS ====================
    
    def get_waivers(self, page_size: int = 500, page_number: int = 1) -> Dict:
        """Get waiver templates"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number
        }
        return self._make_request('GET', 'data/waivers', params=params)
    
    # ==================== DISCOUNTS ====================
    
    def get_discounts(self, page_size: int = 10000, page_number: int = 1) -> Dict:
        """Get discount information"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number
        }
        return self._make_request('GET', 'data/discounts', params=params)
    
    # ==================== LOCATIONS ====================
    
    def get_locations(self, page_size: int = 500, page_number: int = 1) -> Dict:
        """Get venue location information"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number
        }
        return self._make_request('GET', 'data/locations', params=params)
    
    # ==================== TILL RECONCILIATIONS ====================
    
    def get_till_reconciliations(self, end_date: str,
                                  page_size: int = 500, page_number: int = 1) -> Dict:
        """Get POS till reconciliation data"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number,
            'endDate': end_date
        }
        return self._make_request('GET', 'data/tillreconciliations', params=params)
    
    # ==================== DEVICES ====================
    
    def get_devices(self, page_size: int = 500, page_number: int = 1) -> Dict:
        """Get device information"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number
        }
        return self._make_request('GET', 'data/devices', params=params)
    
    # ==================== CUSTOMERS ====================
    
    def get_customers(self, start_date: str, end_date: str,
                      page_size: int = 500, page_number: int = 1) -> Dict:
        """Get customer information"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number,
            'startDate': start_date,
            'endDate': end_date
        }
        return self._make_request('GET', 'data/customers', params=params)

    def get_customer_by_id(self, customer_id: int) -> Dict:
        """
        Get detailed customer information by customer ID

        Args:
            customer_id: Unique ID of the customer record
                        Example: 27718291

        Returns:
            Dictionary containing detailed customer information including:
            - customerId: Unique ID of the customer record
            - firstName: First name of the customer
            - lastName: Last name of the customer
            - email: Email address of the customer
            - phone: Phone number of the customer
            - dateOfBirth: Date of Birth (YYYY-MM-DD format)
            - gender: Gender of the customer (Male, Female, Other, PreferNotToSay)
            - acceptMarketing: True if customer accepted marketing content
            - address: Object containing address details:
                - street: Street number and name
                - suburb: Suburb name
                - state: State / province
                - postcode: Post code / ZIP code
                - city: City name
                - country: Country name
            - flags: Array of customer flags:
                - type: Type of flag (e.g., "VIP")
                - comment: Extra information about the flag
                - expiryDate: Date the flag expires (YYYY-MM-DD)

        Example:
            client = RollerAPIClient()
            customer = client.get_customer_by_id(27718291)
            print(f"Name: {customer['firstName']} {customer['lastName']}")
            print(f"Email: {customer['email']}")
            print(f"Marketing: {customer['acceptMarketing']}")
            if customer.get('address'):
                print(f"City: {customer['address']['city']}")
            if customer.get('flags'):
                for flag in customer['flags']:
                    print(f"Flag: {flag['type']} - {flag['comment']}")
        """
        return self._make_request('GET', f'customers/{customer_id}')

    # ==================== ATTENDANCE ====================
    
    def get_attendance(self, start_date: str, end_date: str,
                       page_size: int = 500, page_number: int = 1) -> Dict:
        """Get attendance records"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number,
            'startDate': start_date,
            'endDate': end_date
        }
        return self._make_request('GET', 'data/attendances', params=params)
    
    # ==================== MEMBERSHIP REDEMPTIONS ====================
    
    def get_membership_redemptions(self, date: str, 
                                    booking_reference: str = None) -> List[Dict]:
        """Get membership redemption records"""
        params = {'date': date}
        if booking_reference:
            params['bookingReference'] = booking_reference
        return self._make_request('GET', 'data/membershipredemptions', params=params)
    
    # ==================== MEMBERSHIP STATUSES ====================
    
    def get_membership_statuses(self, date: str,
                                 booking_reference: str = None) -> List[Dict]:
        """Get membership status changes"""
        params = {'date': date}
        if booking_reference:
            params['bookingReference'] = booking_reference
        return self._make_request('GET', 'data/membershipstatuses', params=params)
    
    # ==================== MEMBERSHIP CREDITS ====================
    
    def get_membership_credits(self, date: str,
                                booking_reference: str = None) -> List[Dict]:
        """Get membership credit transactions"""
        params = {'date': date}
        if booking_reference:
            params['bookingReference'] = booking_reference
        return self._make_request('GET', 'data/membershipcredits', params=params)
    
    # ==================== SIGNED WAIVERS ====================
    
    def get_signed_waivers(self, start_date: str, end_date: str,
                           page_size: int = 500, page_number: int = 1) -> Dict:
        """Get signed waiver records"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number,
            'startDate': start_date,
            'endDate': end_date
        }
        return self._make_request('GET', 'data/signedwaivers', params=params)
    
    # ==================== BOOKING SIGNED WAIVERS ====================
    
    def get_booking_signed_waivers(self, start_date: str, end_date: str,
                                    page_size: int = 500, page_number: int = 1) -> Dict:
        """Get booking-specific signed waivers"""
        params = {
            'pageSize': page_size,
            'pageNumber': page_number,
            'startDate': start_date,
            'endDate': end_date
        }
        return self._make_request('GET', 'data/bookingsignedwaivers', params=params)
    
    # ==================== REVENUES ====================
    
    def get_revenues(self, start_date: str, end_date: str,
                     page_number: int = 1, booking_references: str = None) -> Dict:
        """
        Get revenue transaction details
        
        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            page_number: Page number
            booking_references: Optional comma-separated booking references
        """
        params = {
            'pageNumber': page_number,
            'startDate': start_date,
            'endDate': end_date
        }
        if booking_references:
            params['bookingReferences'] = booking_references
        return self._make_request('GET', 'data/revenues', params=params)
    
    def get_revenue_entries(self, start_date: str, end_date: str,
                            page_number: int = 1, booking_references: str = None) -> Dict:
        """
        Get revenue entries (alternative endpoint)
        
        Args:
            start_date: Start date (YYYY-MM-DD)
            end_date: End date (YYYY-MM-DD)
            page_number: Page number
            booking_references: Optional comma-separated booking references
        """
        params = {
            'pageNumber': page_number,
            'startDate': start_date,
            'endDate': end_date
        }
        if booking_references:
            params['bookingReferences'] = booking_references
        return self._make_request('GET', 'reporting/revenue-entries', params=params)
    
    # ==================== HELPER METHODS ====================
    
    def get_all_pages(self, method_name: str, **kwargs) -> List[Dict]:
        """
        Helper method to get all pages of data
        
        Args:
            method_name: Name of the method to call (e.g., 'get_products')
            **kwargs: Arguments to pass to the method
            
        Returns:
            List of all items from all pages
        """
        all_items = []
        page_number = 1
        
        method = getattr(self, method_name)
        
        while True:
            kwargs['page_number'] = page_number
            response = method(**kwargs)
            
            # Handle both dict and list responses
            if isinstance(response, dict):
                items = response.get('items', [])
                all_items.extend(items)
                
                if page_number >= response.get('totalPages', 1):
                    break
            else:
                # For endpoints that return lists directly
                all_items.extend(response)
                break
            
            page_number += 1
        
        return all_items
