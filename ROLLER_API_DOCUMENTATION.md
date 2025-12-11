# Roller Data API - Complete Python Implementation Guide

## Table of Contents
1. [Authentication](#authentication)
2. [Available Endpoints](#available-endpoints)
3. [Python Implementation](#python-implementation)
4. [Data Models](#data-models)
5. [Usage Examples](#usage-examples)

---

## Authentication

### Get Access Token
**Endpoint:** `POST /token`

**Request Body:**
```json
{
  "client_id": "{{Client_ID}}",
  "client_secret": "{{Client_Secret}}"
}
```

**Response:**
```json
{
  "access_token": "your_token_here",
  "expires_in": 3600
}
```

---

## Available Endpoints

### 1. Bookings
- **GET** `/data/bookingitems`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
  - `startDate` (string): Start date (YYYY-MM-DD)
  - `endDate` (string): End date (YYYY-MM-DD)
- **Returns:** Booking items based on booking modified date

### 2. GXS Surveys
- **GET** `/reporting/gxs`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
  - `startDate` (string): Start date
  - `endDate` (string): End date
- **Returns:** Survey data

### 3. Tickets
- **GET** `/data/tickets`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
  - `startDate` (string): Start date
  - `endDate` (string): End date
- **Returns:** Ticket information

### 4. Payments
- **GET** `/data/bookingpayments`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
  - `startDate` (string): Start date
  - `endDate` (string): End date
- **Returns:** Booking payment details

### 5. Gift Cards
- **GET** `/data/giftcards`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
  - `startDate` (string): Start date
  - `endDate` (string): End date
- **Returns:** Gift card information

### 6. Products
- **GET** `/data/products`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
- **Returns:** Product catalog

### 7. Modifiers
- **GET** `/data/products`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
- **Returns:** Product modifiers

### 8. Staff
- **GET** `/data/staffs`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
- **Returns:** Staff member information

### 9. Reporting Categories
- **GET** `/data/reportingcategories`
- **Returns:** Revenue reporting categories

### 10. Waiver Information
- **GET** `/data/waivers`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
- **Returns:** Waiver templates

### 11. Discounts
- **GET** `/data/discounts`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 10000)
  - `pageNumber` (int): Page number
- **Returns:** Discount information

### 12. Locations
- **GET** `/data/locations`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
- **Returns:** Venue location information

### 13. POS Till Reconciliations
- **GET** `/data/tillreconciliations`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
  - `endDate` (string): End date
- **Returns:** Till reconciliation data

### 14. Devices
- **GET** `/data/devices`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
- **Returns:** Device information

### 15. Customers
- **GET** `/data/customers`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
  - `startDate` (string): Start date
  - `endDate` (string): End date
- **Returns:** Customer information

### 16. Attendance
- **GET** `/data/attendances`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
  - `startDate` (string): Start date
  - `endDate` (string): End date
- **Returns:** Attendance records

### 17. Membership Redemptions
- **GET** `/data/membershipredemptions`
- **Query Parameters:**
  - `date` (string): Date (YYYY-MM-DD)
  - `bookingReference` (string, optional): Specific booking reference
- **Returns:** Membership redemption records

### 18. Membership Statuses
- **GET** `/data/membershipstatuses`
- **Query Parameters:**
  - `date` (string): Date (YYYY-MM-DD)
  - `bookingReference` (string, optional): Specific booking reference
- **Returns:** Membership status changes

### 19. Membership Credits
- **GET** `/data/membershipcredits`
- **Query Parameters:**
  - `date` (string): Date (YYYY-MM-DD)
  - `bookingReference` (string, optional): Specific booking reference
- **Returns:** Membership credit transactions

### 20. Signed Waivers
- **GET** `/data/signedwaivers`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
  - `startDate` (string): Start date
  - `endDate` (string): End date
- **Returns:** Signed waiver records

### 21. Booking Signed Waivers
- **GET** `/data/bookingsignedwaivers`
- **Query Parameters:**
  - `pageSize` (int): Number of items per page (max 500)
  - `pageNumber` (int): Page number
  - `startDate` (string): Start date
  - `endDate` (string): End date
- **Returns:** Booking-specific signed waivers

### 22. Revenues
- **GET** `/data/revenues`
- **Query Parameters:**
  - `pageNumber` (int): Page number
  - `startDate` (string): Start date
  - `endDate` (string): End date
  - `bookingReferences` (string, optional): Comma-separated booking references
- **Returns:** Revenue transaction details

### 23. Revenues New (Alternative Endpoint)
- **GET** `/reporting/revenue-entries`
- **Query Parameters:**
  - `pageNumber` (int): Page number
  - `startDate` (string): Start date
  - `endDate` (string): End date
  - `bookingReferences` (string, optional): Comma-separated booking references
- **Returns:** Revenue entries

---

## Python Implementation

See `roller_client.py` for the main API client implementation.

---

## Data Models

### Common Response Structure
```python
{
    "currentPage": 1,
    "totalPages": 1,
    "totalItems": 10,
    "itemsPerPage": 500,
    "items": [...]
}
```

### Booking Item
```python
{
    "bookingReference": "46001042",
    "bookingCustomerId": "22278688",
    "bookingDate": "2021-09-22",
    "bookingStatus": "Paid",
    "bookingLocation": "Doorlist",
    "productId": "525572",
    "sessionStart": "17:00",
    "sessionEnd": "18:00",
    "bookingNotes": "",
    "quantity": 1,
    "groupSize": 1,
    "createdDate": "2021-09-22T06:37:56Z",
    "bookingCreatedDate": "2021-09-22T06:37:56Z",
    "bookingModifiedDate": "2021-09-22T06:37:57Z",
    "bookingCreatedByStaffId": "1",
    "discountAmount": 0,
    "bookingDiscountIds": []
}
```

### Product
```python
{
    "productId": "525572",
    "parentProductId": "525571",
    "name": "Adult",
    "productType": "Pass",
    "productSubType": "Session",
    "cost": 25,
    "productStatus": "Published"
}
```

### Customer
```python
{
    "customerId": "22278688",
    "firstName": "James",
    "lastName": "Bond",
    "email": "james.bond@noemail.com",
    "contactNumber": "586948669",
    "postcode": "90210",
    "country": "USA",
    "acceptMarketing": false,
    "createdDate": "2020-01-03T03:38:22Z",
    "modifiedDate": "2021-09-22T06:49:18Z"
}
```

### Payment
```python
{
    "bookingPaymentId": "46397152",
    "bookingReference": "46001042",
    "receiptNumber": "46001042",
    "staffId": "1",
    "total": 20,
    "tip": 0,
    "transactionFeeAmount": 0,
    "createdDate": "2021-09-22T06:37:56Z",
    "deviceId": "10001"
}
```

---

## Usage Examples

### Example 1: Get All Bookings for a Date Range
```python
from roller_client import RollerAPIClient

client = RollerAPIClient()

# Get bookings for September 22-23, 2021
bookings = client.get_bookings(
    start_date="2021-09-22",
    end_date="2021-09-23",
    page_size=500,
    page_number=1
)

print(f"Total bookings: {bookings['totalItems']}")
for booking in bookings['items']:
    print(f"Booking {booking['bookingReference']}: {booking['productId']}")
```

### Example 2: Get All Products
```python
products = client.get_products(page_size=500, page_number=1)

for product in products['items']:
    print(f"{product['name']} - ${product.get('cost', 0)}")
```

### Example 3: Get Customer Information
```python
customers = client.get_customers(
    start_date="2021-09-22",
    end_date="2021-09-23"
)

for customer in customers['items']:
    print(f"{customer['firstName']} {customer['lastName']} - {customer['email']}")
```

### Example 4: Get Revenue Data
```python
revenues = client.get_revenues(
    start_date="2021-09-22",
    end_date="2021-09-23",
    page_number=1
)

total_revenue = sum(item['netRevenue'] for item in revenues['items'])
print(f"Total Net Revenue: ${total_revenue}")
```

### Example 5: Pagination Example
```python
def get_all_products(client):
    """Get all products using pagination"""
    all_products = []
    page_number = 1
    
    while True:
        response = client.get_products(page_size=500, page_number=page_number)
        all_products.extend(response['items'])
        
        if page_number >= response['totalPages']:
            break
            
        page_number += 1
    
    return all_products

# Usage
all_products = get_all_products(client)
print(f"Total products retrieved: {len(all_products)}")
```

---

## Notes

- **Base URL:** `https://api.roller.app`
- **Authentication:** Bearer token (obtained from `/token` endpoint)
- **Rate Limiting:** Not specified in documentation
- **Date Format:** ISO 8601 (YYYY-MM-DD or YYYY-MM-DDTHH:MM:SSZ)
- **Pagination:** Maximum page size is typically 500 items (10,000 for discounts)
- **Token Expiry:** Tokens expire after a certain period - implement token refresh logic

---

## Error Handling

Common HTTP status codes:
- **200 OK:** Successful request
- **400 Bad Request:** Invalid parameters
- **401 Unauthorized:** Invalid or expired token
- **404 Not Found:** Endpoint not found
- **500 Internal Server Error:** Server error

Always implement proper error handling in your application.
