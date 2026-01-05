from decimal import Decimal
from .db import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import Integer, String, Enum, Date, ForeignKey, DateTime, Text, Numeric
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import date, datetime

class RoleChoices(str, PyEnum):
    client = 'client'
    owner = 'owner'

class TypeRoomChoices(str, PyEnum):
    люкс = 'люкс'
    полулюкс = 'полулюкс'
    эконом = 'эконом'
    семейный = 'семейный'
    одноместный = 'одноместный'

class StatusChoices(str, PyEnum):
    свободен = 'свободен'
    забронирован = 'забронирован'
    занят = 'занят'


class Country(Base):
    __tablename__ = 'country'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_name: Mapped[str] = mapped_column(String(30), unique=True)
    country_image: Mapped[str] = mapped_column(String)
    country_user: Mapped[List['UserProfile']] = relationship(back_populates='user_country',
                                                            cascade='all, delete-orphan')
    country_city: Mapped[List['City']] = relationship(back_populates='city_country',
                                                      cascade='all, delete-orphan')
    country_hotel: Mapped[List['Hotel']] = relationship(back_populates='hotel_country',
                                                      cascade='all, delete-orphan')

class UserProfile(Base):
    __tablename__ = 'user'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(100))
    last_name: Mapped[str] = mapped_column(String(150))
    username: Mapped[str] = mapped_column(String(150), unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    password: Mapped[str] = mapped_column(String)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    role: Mapped[RoleChoices] = mapped_column(Enum(RoleChoices), default=RoleChoices.client)
    created_date: Mapped[date] = mapped_column(Date, default=date.today)
    user_image: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    country_id: Mapped[Optional[int]] = mapped_column(ForeignKey('country.id'), nullable=True)
    user_country: Mapped[Country] = relationship(Country, back_populates='country_user')
    user_booking: Mapped[List['Booking']] = relationship(back_populates='booking_user',
                                                            cascade='all, delete-orphan')
    user_review: Mapped[List['Review']] = relationship(back_populates='review_user',
                                                            cascade='all, delete-orphan')
    user_token: Mapped[List['RefreshToken']] = relationship(back_populates='token_user',
                                                            cascade='all, delete-orphan')

class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('user.id'))
    token_user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_token')
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)



class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_name: Mapped[str] = mapped_column(String(40), unique=True)
    city_image: Mapped[str] = mapped_column(String)
    hotel_city: Mapped[List['Hotel']] = relationship(back_populates='city_hotel',
                                                      cascade='all, delete-orphan')
    country_id: Mapped[Optional[int]] = mapped_column(ForeignKey('country.id'), nullable=True)
    city_country: Mapped[Country] = relationship(Country, back_populates='country_city')


class Service(Base):
    __tablename__ = 'service'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    service_name: Mapped[str] = mapped_column(String(50))
    service_image: Mapped[str] = mapped_column(String)
    service_hotel: Mapped[List['Hotel']] = relationship(back_populates='hotel_service',
                                                      cascade='all, delete-orphan')

class Hotel(Base):
    __tablename__ = 'hotel'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_name: Mapped[str] = mapped_column(String(64))
    hotel_stars: Mapped[int] = mapped_column(Integer)
    street: Mapped[str] = mapped_column(String(100))
    postal_index: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    description: Mapped[str] = mapped_column(Text)
    city_id: Mapped[Optional[int]] = mapped_column(ForeignKey('city.id'))
    city_hotel: Mapped[City] = relationship(City, back_populates='hotel_city')
    country_id: Mapped[Optional[int]] = mapped_column(ForeignKey('country.id'))
    hotel_country: Mapped[Country] = relationship(Country, back_populates='country_hotel')
    service_id: Mapped[Optional[int]] = mapped_column(ForeignKey('service.id'))
    hotel_service: Mapped[Service] = relationship(Service, back_populates='service_hotel')
    images_hotel: Mapped[List['HotelImage']] = relationship(back_populates='image_hotel',
                                                            cascade='all, delete-orphan')
    hotel_room: Mapped[List['Room']] = relationship(back_populates='room_hotel',
                                                            cascade='all, delete-orphan')
    hotel_booking: Mapped[List['Booking']] = relationship(back_populates='booking_hotel',
                                                            cascade='all, delete-orphan')
    hotel_review: Mapped[List['Review']] = relationship(back_populates='review_hotel',
                                                            cascade='all, delete-orphan')


class HotelImage(Base):
    __tablename__ = 'hotel_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_image: Mapped[str] = mapped_column(String)
    hotel_id: Mapped[Optional[int]] = mapped_column(ForeignKey('hotel.id'), nullable=True)
    image_hotel: Mapped[Hotel] = relationship(Hotel, back_populates='images_hotel')


class Room(Base):
    __tablename__ = 'room'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_number: Mapped[int] = mapped_column(Integer)
    type_room: Mapped[TypeRoomChoices] = mapped_column(Enum(TypeRoomChoices), default=TypeRoomChoices.эконом)
    status: Mapped[StatusChoices] = mapped_column(Enum(StatusChoices), default=StatusChoices.свободен)
    price: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    room_description: Mapped[str] = mapped_column(Text)
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    room_hotel: Mapped[Hotel] = relationship(Hotel, back_populates='hotel_room')
    images_room: Mapped[List['RoomImage']] = relationship(back_populates='room_images',
                                                            cascade='all, delete-orphan')
    room_booking: Mapped[List['Booking']] = relationship(back_populates='booking_room',
                                                            cascade='all, delete-orphan')


class RoomImage(Base):
    __tablename__ = 'room_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_image: Mapped[str] = mapped_column(String)
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    room_images: Mapped[Room] = relationship(Room, back_populates='images_room')


class Booking(Base):
    __tablename__ = 'booking'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    check_in: Mapped[date] = mapped_column(Date)
    check_out: Mapped[date] = mapped_column(Date)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    hotel_id: Mapped[Optional[int]] = mapped_column(ForeignKey('hotel.id'), nullable=True)
    booking_hotel: Mapped[Hotel] = relationship(Hotel, back_populates='hotel_booking')
    room_id: Mapped[Optional[int]] = mapped_column(ForeignKey('room.id'), nullable=True)
    booking_room: Mapped[Room] = relationship(Room, back_populates='room_booking')
    user_id: Mapped[Optional[int]] = mapped_column(ForeignKey('user.id'), nullable=True)
    booking_user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_booking')


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    comment: Mapped[str] = mapped_column(Text, nullable=True)
    stars: Mapped[int] = mapped_column(Integer)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    hotel_id: Mapped[Optional[int]] = mapped_column(ForeignKey('hotel.id'), nullable=True)
    review_hotel: Mapped[Hotel] = relationship(Hotel, back_populates='hotel_review')
    user_id: Mapped[Optional[int]] = mapped_column(ForeignKey('user.id'), nullable=True)
    review_user: Mapped[UserProfile] = relationship(UserProfile, back_populates='user_review')