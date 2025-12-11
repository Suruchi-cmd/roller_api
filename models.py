"""
Data models for Roller API responses
"""

from dataclasses import dataclass
from typing import Optional, List
from datetime import datetime


@dataclass
class BookingItem:
    """Booking item data model"""
    booking_reference: str
    booking_customer_id: str
    booking_date: str
    booking_status: str
    booking_location: str
    product_id: str
    quantity: int
    group_size: int
    created_date: str
    booking_created_date: str
    booking_modified_date: str
    booking_created_by_staff_id: str
    discount_amount: float
    booking_discount_ids: List[str]
    session_start: Optional[str] = None
    session_end: Optional[str] = None
    booking_notes: Optional[str] = ""
    meta: Optional[List[dict]] = None
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create BookingItem from API response"""
        return cls(
            booking_reference=data.get('bookingReference'),
            booking_customer_id=data.get('bookingCustomerId'),
            booking_date=data.get('bookingDate'),
            booking_status=data.get('bookingStatus'),
            booking_location=data.get('bookingLocation'),
            product_id=data.get('productId'),
            session_start=data.get('sessionStart'),
            session_end=data.get('sessionEnd'),
            booking_notes=data.get('bookingNotes', ''),
            quantity=data.get('quantity'),
            group_size=data.get('groupSize'),
            created_date=data.get('createdDate'),
            booking_created_date=data.get('bookingCreatedDate'),
            booking_modified_date=data.get('bookingModifiedDate'),
            booking_created_by_staff_id=data.get('bookingCreatedByStaffId'),
            discount_amount=data.get('discountAmount', 0),
            booking_discount_ids=data.get('bookingDiscountIds', []),
            meta=data.get('meta')
        )


@dataclass
class Product:
    """Product data model"""
    product_id: str
    name: str
    product_type: str
    product_status: str
    parent_product_id: Optional[str] = None
    product_sub_type: Optional[str] = None
    cost: Optional[float] = None
    reporting_category_name: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create Product from API response"""
        return cls(
            product_id=data.get('productId'),
            parent_product_id=data.get('parentProductId'),
            name=data.get('name'),
            product_type=data.get('productType'),
            product_sub_type=data.get('productSubType'),
            cost=data.get('cost'),
            reporting_category_name=data.get('reportingCategoryName'),
            product_status=data.get('productStatus')
        )


@dataclass
class Customer:
    """Customer data model"""
    customer_id: str
    first_name: str
    last_name: str
    email: str
    accept_marketing: bool
    created_date: str
    modified_date: str
    contact_number: Optional[str] = None
    postcode: Optional[str] = None
    country: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create Customer from API response"""
        return cls(
            customer_id=data.get('customerId'),
            first_name=data.get('firstName'),
            last_name=data.get('lastName'),
            email=data.get('email'),
            contact_number=data.get('contactNumber'),
            postcode=data.get('postcode'),
            country=data.get('country'),
            accept_marketing=data.get('acceptMarketing', False),
            created_date=data.get('createdDate'),
            modified_date=data.get('modifiedDate')
        )


@dataclass
class Payment:
    """Payment data model"""
    booking_payment_id: str
    booking_reference: str
    receipt_number: str
    staff_id: str
    total: float
    tip: float
    transaction_fee_amount: float
    created_date: str
    device_id: str
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create Payment from API response"""
        return cls(
            booking_payment_id=data.get('bookingPaymentId'),
            booking_reference=data.get('bookingReference'),
            receipt_number=data.get('receiptNumber'),
            staff_id=data.get('staffId'),
            total=data.get('total'),
            tip=data.get('tip'),
            transaction_fee_amount=data.get('transactionFeeAmount'),
            created_date=data.get('createdDate'),
            device_id=data.get('deviceId')
        )


@dataclass
class Staff:
    """Staff member data model"""
    staff_id: str
    email: str
    first_name: str
    last_name: str
    role: str
    created_date: str
    contact_number: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create Staff from API response"""
        return cls(
            staff_id=data.get('staffId'),
            email=data.get('email'),
            first_name=data.get('firstName'),
            last_name=data.get('lastName'),
            contact_number=data.get('contactNumber'),
            role=data.get('role'),
            created_date=data.get('createdDate')
        )


@dataclass
class Ticket:
    """Ticket data model"""
    ticket_id: str
    product_id: str
    created_date: str
    booking_date: str
    expiry_date: str
    product_type: str
    name: Optional[str] = ""
    custom_ticket_id: Optional[str] = None
    product_sub_type: Optional[str] = None
    discount_ids: Optional[List[str]] = None
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create Ticket from API response"""
        return cls(
            ticket_id=data.get('ticketId'),
            custom_ticket_id=data.get('customTicketId'),
            name=data.get('name', ''),
            product_id=data.get('productId'),
            created_date=data.get('createdDate'),
            booking_date=data.get('bookingDate'),
            expiry_date=data.get('expiryDate'),
            product_type=data.get('productType'),
            product_sub_type=data.get('productSubType'),
            discount_ids=data.get('discountIds')
        )


@dataclass
class GiftCard:
    """Gift card data model"""
    gift_card_id: str
    booking_reference: str
    ticket_id: str
    gift_card_number: str
    balance: float
    initial_value: float
    created_date: str
    modified_date: str
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create GiftCard from API response"""
        return cls(
            gift_card_id=data.get('giftCardId'),
            booking_reference=data.get('bookingReference'),
            ticket_id=data.get('ticketId'),
            gift_card_number=data.get('giftCardNumber'),
            balance=data.get('balance'),
            initial_value=data.get('initialValue'),
            created_date=data.get('createdDate'),
            modified_date=data.get('modifiedDate')
        )


@dataclass
class Waiver:
    """Waiver template data model"""
    waiver_id: str
    name: str
    terms: str
    validity_in_days: int
    minor_age_limits_in_years: int
    created_date: str
    requires_signature: bool
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create Waiver from API response"""
        return cls(
            waiver_id=data.get('waiverId'),
            name=data.get('name'),
            terms=data.get('terms'),
            validity_in_days=data.get('validityInDays'),
            minor_age_limits_in_years=data.get('minorAgeLimitsInYears'),
            created_date=data.get('createdDate'),
            requires_signature=data.get('requiresSignature')
        )


@dataclass
class SignedWaiver:
    """Signed waiver data model"""
    signed_waiver_id: str
    waiver_id: str
    first_name: str
    last_name: str
    customer_id: str
    is_for_minor: bool
    expiry_date: str
    modified_date: str
    is_valid: bool
    created_date: str
    parent_signed_waiver_id: Optional[str] = None
    date_of_birth: Optional[str] = None
    email: Optional[str] = None
    contact_number: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create SignedWaiver from API response"""
        return cls(
            signed_waiver_id=data.get('signedWaiverId'),
            parent_signed_waiver_id=data.get('parentSignedWaiverId'),
            waiver_id=data.get('waiverId'),
            first_name=data.get('firstName'),
            last_name=data.get('lastName'),
            customer_id=data.get('customerId'),
            date_of_birth=data.get('dateOfBirth'),
            email=data.get('email'),
            contact_number=data.get('contactNumber'),
            is_for_minor=data.get('isForMinor'),
            expiry_date=data.get('expiryDate'),
            modified_date=data.get('modifiedDate'),
            is_valid=data.get('isValid'),
            created_date=data.get('createdDate')
        )


@dataclass
class Discount:
    """Discount data model"""
    discount_id: str
    name: str
    code_generation_mode: str
    percent_off: float
    product_ids: List[str]
    is_single_use_code: bool
    codes: List[str]
    usage_limits: Optional[dict] = None
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create Discount from API response"""
        return cls(
            discount_id=data.get('discountId'),
            name=data.get('name'),
            code_generation_mode=data.get('codeGenerationMode'),
            percent_off=data.get('percentOff'),
            product_ids=data.get('productIds', []),
            is_single_use_code=data.get('isSingleUseCode'),
            usage_limits=data.get('usageLimits'),
            start_date=data.get('startDate'),
            end_date=data.get('endDate'),
            codes=data.get('codes', [])
        )


@dataclass
class Location:
    """Location data model"""
    location_id: str
    parent_location_id: str
    name: str
    allow_multiple_bookings: bool
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create Location from API response"""
        return cls(
            location_id=data.get('locationId'),
            parent_location_id=data.get('parentLocationId'),
            name=data.get('name'),
            allow_multiple_bookings=data.get('allowMultipleBookings')
        )


@dataclass
class Device:
    """Device data model"""
    device_id: int
    device_name: str
    device_type: int
    device_status: str
    created_date: str
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create Device from API response"""
        return cls(
            device_id=data.get('deviceId'),
            device_name=data.get('deviceName'),
            device_type=data.get('deviceType'),
            device_status=data.get('deviceStatus'),
            created_date=data.get('createdDate')
        )


@dataclass
class Attendance:
    """Attendance data model"""
    receipt_number: str
    booking_reference: str
    check_in_date_time: str
    product_id: str
    parent_product_id: str
    product_name: str
    booking_item_part_id: str
    employee_id: str
    booking_customer_id: Optional[str] = None
    location_ids: Optional[List[str]] = None
    session_start: Optional[str] = None
    session_end: Optional[str] = None
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create Attendance from API response"""
        return cls(
            receipt_number=data.get('receiptNumber'),
            booking_reference=data.get('bookingReference'),
            check_in_date_time=data.get('checkInDateTime'),
            product_id=data.get('productId'),
            parent_product_id=data.get('parentProductId'),
            product_name=data.get('productName'),
            booking_item_part_id=data.get('bookingItemPartId'),
            session_start=data.get('sessionStart'),
            session_end=data.get('sessionEnd'),
            booking_customer_id=data.get('bookingCustomerId'),
            location_ids=data.get('locationIds', []),
            employee_id=data.get('employeeId')
        )


@dataclass
class Revenue:
    """Revenue data model"""
    booking_payment_id: str
    booking_reference: str
    receipt_number: str
    product_id: str
    product_type: str
    ticket_id: str
    transaction_date: str
    ticket_unit_cost: float
    ticket_transaction_value: float
    discount: float
    discount_code: str
    transaction_fee_amount: float
    tax_payable: float
    tax_on_funds_received: float
    tax_percent: float
    funds_received: float
    accounts_receivable: float
    recognised_discount: float
    fee_revenue: float
    event_type: str
    event_date: str
    customer_id: str
    net_revenue: float
    transaction_location: str
    payment_type: str
    deferred_revenue: float
    deferred_revenue_other: float
    deferred_revenue_gift_cards: float
    booking_location: str
    voucher_funds_received: float
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create Revenue from API response"""
        return cls(
            booking_payment_id=data.get('bookingPaymentId'),
            booking_reference=data.get('bookingReference'),
            receipt_number=data.get('receiptNumber'),
            product_id=data.get('productId'),
            product_type=data.get('productType'),
            ticket_id=data.get('ticketId'),
            transaction_date=data.get('transactionDate'),
            ticket_unit_cost=data.get('ticketUnitCost'),
            ticket_transaction_value=data.get('ticketTransactionValue'),
            discount=data.get('discount'),
            discount_code=data.get('discountCode'),
            transaction_fee_amount=data.get('transactionFeeAmount'),
            tax_payable=data.get('taxPayable'),
            tax_on_funds_received=data.get('taxOnFundsReceived'),
            tax_percent=data.get('taxPercent'),
            funds_received=data.get('fundsReceived'),
            accounts_receivable=data.get('accountsReceivable'),
            recognised_discount=data.get('recognisedDiscount'),
            fee_revenue=data.get('feeRevenue'),
            event_type=data.get('eventType'),
            event_date=data.get('eventDate'),
            customer_id=data.get('customerId'),
            net_revenue=data.get('netRevenue'),
            transaction_location=data.get('transactionLocation'),
            payment_type=data.get('paymentType'),
            deferred_revenue=data.get('deferredRevenue'),
            deferred_revenue_other=data.get('deferredRevenueOther'),
            deferred_revenue_gift_cards=data.get('deferredRevenueGiftCards'),
            booking_location=data.get('bookingLocation'),
            voucher_funds_received=data.get('voucherFundsReceived')
        )
