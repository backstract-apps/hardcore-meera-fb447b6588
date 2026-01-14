from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Bookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    trip_id: Optional[Union[int, float]]=None
    booking_date: Optional[datetime.date]=None
    number_of_people: Optional[Union[int, float]]=None
    total_amount: Optional[Any]=None
    status: Optional[str]=None


class ReadBookings(BaseModel):
    user_id: Optional[Union[int, float]]=None
    trip_id: Optional[Union[int, float]]=None
    booking_date: Optional[datetime.date]=None
    number_of_people: Optional[Union[int, float]]=None
    total_amount: Optional[Any]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    phone: Optional[str]=None
    age: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    phone: Optional[str]=None
    age: Optional[Union[int, float]]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Trips(BaseModel):
    destination_id: Optional[Union[int, float]]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    total_days: Optional[Union[int, float]]=None


class ReadTrips(BaseModel):
    destination_id: Optional[Union[int, float]]=None
    start_date: Optional[datetime.date]=None
    end_date: Optional[datetime.date]=None
    total_days: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Destinations(BaseModel):
    destination_name: Optional[str]=None
    country: Optional[str]=None
    description: Optional[str]=None
    price: Optional[Any]=None
    available: Optional[Any]=None


class ReadDestinations(BaseModel):
    destination_name: Optional[str]=None
    country: Optional[str]=None
    description: Optional[str]=None
    price: Optional[Any]=None
    available: Optional[Any]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    booking_id: Optional[Union[int, float]]=None
    payment_method: Optional[str]=None
    payment_date: Optional[Any]=None
    amount: Optional[Any]=None
    payment_status: Optional[str]=None


class ReadPayments(BaseModel):
    booking_id: Optional[Union[int, float]]=None
    payment_method: Optional[str]=None
    payment_date: Optional[Any]=None
    amount: Optional[Any]=None
    payment_status: Optional[str]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    user_id: Optional[Union[int, float]]=None
    destination_id: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    comment: Optional[str]=None
    review_date: Optional[datetime.date]=None


class ReadReviews(BaseModel):
    user_id: Optional[Union[int, float]]=None
    destination_id: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    comment: Optional[str]=None
    review_date: Optional[datetime.date]=None
    class Config:
        from_attributes = True




class PutUsersUserId(BaseModel):
    user_id: Any = Field(...)
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    phone: Optional[str]=None
    age: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    name: Optional[str]=None
    email: Optional[str]=None
    password: Optional[str]=None
    phone: Optional[str]=None
    age: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookings(BaseModel):
    user_id: Optional[Any]=None
    trip_id: Optional[Any]=None
    booking_date: Optional[Any]=None
    number_of_people: Optional[Any]=None
    total_amount: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutDestinationsDestinationId(BaseModel):
    destination_id: Any = Field(...)
    destination_name: Optional[str]=None
    country: Optional[str]=None
    description: Optional[str]=None
    price: Optional[str]=None
    available: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookingsBookingId(BaseModel):
    booking_id: Any = Field(...)
    user_id: Optional[Any]=None
    trip_id: Optional[Any]=None
    booking_date: Optional[Any]=None
    number_of_people: Optional[Any]=None
    total_amount: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostTrips(BaseModel):
    destination_id: Optional[Any]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    total_days: Optional[Any]=None

    class Config:
        from_attributes = True



class PutTripsTripId(BaseModel):
    trip_id: Any = Field(...)
    destination_id: Optional[Any]=None
    start_date: Optional[Any]=None
    end_date: Optional[Any]=None
    total_days: Optional[Any]=None

    class Config:
        from_attributes = True



class PostDestinations(BaseModel):
    destination_name: Optional[str]=None
    country: Optional[str]=None
    description: Optional[str]=None
    price: Optional[str]=None
    available: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetBookingsBookingIdQueryParams(BaseModel):
    """Query parameter validation for get_bookings_booking_id"""
    booking_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetDestinationsDestinationIdQueryParams(BaseModel):
    """Query parameter validation for get_destinations_destination_id"""
    destination_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetTripsTripIdQueryParams(BaseModel):
    """Query parameter validation for get_trips_trip_id"""
    trip_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteBookingsBookingIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookings_booking_id"""
    booking_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteTripsTripIdQueryParams(BaseModel):
    """Query parameter validation for delete_trips_trip_id"""
    trip_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetUsersUserIdQueryParams(BaseModel):
    """Query parameter validation for get_users_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteDestinationsDestinationIdQueryParams(BaseModel):
    """Query parameter validation for delete_destinations_destination_id"""
    destination_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True
