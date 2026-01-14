from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Bookings(Base):
    __tablename__ = 'bookings'
    booking_id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    trip_id = Column(Integer, primary_key=False )
    booking_date = Column(Date, primary_key=False, autoincrement=True )
    number_of_people = Column(Integer, primary_key=False )
    total_amount = Column(String, primary_key=False, autoincrement=True )
    status = Column(String, primary_key=False, autoincrement=True )


class Users(Base):
    __tablename__ = 'users'
    user_id = Column(Integer, primary_key=True, autoincrement=True )
    name = Column(String, primary_key=False, autoincrement=True )
    email = Column(String, primary_key=False, autoincrement=True )
    password = Column(String, primary_key=False, autoincrement=True )
    phone = Column(String, primary_key=False, autoincrement=True )
    age = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False, autoincrement=True )


class Trips(Base):
    __tablename__ = 'trips'
    trip_id = Column(Integer, primary_key=True, autoincrement=True )
    destination_id = Column(Integer, primary_key=False )
    start_date = Column(Date, primary_key=False, autoincrement=True )
    end_date = Column(Date, primary_key=False, autoincrement=True )
    total_days = Column(Integer, primary_key=False )


class Destinations(Base):
    __tablename__ = 'destinations'
    destination_id = Column(Integer, primary_key=True, autoincrement=True )
    destination_name = Column(String, primary_key=False, autoincrement=True )
    country = Column(String, primary_key=False, autoincrement=True )
    description = Column(Text, primary_key=False, autoincrement=True )
    price = Column(String, primary_key=False, autoincrement=True )
    available = Column(Integer, primary_key=False )


class Payments(Base):
    __tablename__ = 'payments'
    payment_id = Column(Integer, primary_key=True, autoincrement=True )
    booking_id = Column(Integer, primary_key=False )
    payment_method = Column(String, primary_key=False, autoincrement=True )
    payment_date = Column(DateTime, primary_key=False, autoincrement=True )
    amount = Column(String, primary_key=False, autoincrement=True )
    payment_status = Column(String, primary_key=False, autoincrement=True )


class Reviews(Base):
    __tablename__ = 'reviews'
    review_id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    destination_id = Column(Integer, primary_key=False )
    rating = Column(Integer, primary_key=False )
    comment = Column(Text, primary_key=False, autoincrement=True )
    review_date = Column(Date, primary_key=False, autoincrement=True )


