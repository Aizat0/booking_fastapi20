from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import StatusChoices, RoleChoices, TypeRoomChoices
from datetime import date, datetime
from decimal import Decimal

class UserProfileSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    phone_number: Optional[str]
    age: Optional[int]

class UserProfileLoginSchema(BaseModel):
    username: str
    password: str


class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    password: str
    phone_number: Optional[str]
    age: Optional[int]
    role: RoleChoices
    created_date: date
    user_image: Optional[str]

class CountryInputSchema(BaseModel):
    country_name: str
    country_image: str

class CountryOutSchema(BaseModel):
    id: int
    country_name: str
    country_image: str


class CityInputSchema(BaseModel):
    city_name: str
    city_image: str

class CityOutSchema(BaseModel):
    id: int
    city_name: str
    city_image: str
    country_id: Optional[int]

class ServiceInputSchema(BaseModel):
    service_name: str
    service_image: str

class ServiceOutSchema(BaseModel):
    id: int
    service_name: str
    service_image: str

class HotelInputSchema(BaseModel):
    hotel_name: str
    hotel_stars: int
    street: str
    postal_index: Optional[int]
    description: str

class HotelOutSchema(BaseModel):
    id: int
    hotel_name: str
    hotel_stars: int
    street: str
    postal_index: Optional[int]
    description: str
    city_id: Optional[int]
    country_id: Optional[int]
    service_id: Optional[int]



class HotelImageInputSchema(BaseModel):
    hotel_image: str

class HotelImageOutSchema(BaseModel):
    id: int
    hotel_image: str
    hotel_id: Optional[int]


class RoomInputSchema(BaseModel):
    room_number: int
    type_room: TypeRoomChoices
    status: StatusChoices
    price: Decimal
    room_description: str
    hotel_id: int

class RoomOutSchema(BaseModel):
    id: int
    room_number: int
    type_room: TypeRoomChoices
    status: StatusChoices
    price: Decimal
    room_description: str
    hotel_id: int

class RoomImageInputSchema(BaseModel):
    room_image: str
    room_id: int

class RoomImageOutSchema(BaseModel):
    id: int
    room_image: str
    room_id: int


class BookingInputSchema(BaseModel):
    check_in: date
    check_out: date


class BookingOutSchema(BaseModel):
    id: int
    check_in: date
    check_out: date
    created_date: datetime
    hotel_id: Optional[int]
    room_id: Optional[int]
    user_id: Optional[int]

class ReviewInputSchema(BaseModel):
    comment: str
    stars: int

class ReviewOutSchema(BaseModel):
    id: int
    comment: str
    stars: int
    created_date: datetime
    hotel_id: Optional[int]
    user_id: Optional[int]