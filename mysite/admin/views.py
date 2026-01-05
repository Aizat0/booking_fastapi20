from mysite.database.models import UserProfile, Country, Service, RefreshToken, Hotel, HotelImage, Review, Room, RoomImage, Booking, City
from sqladmin import ModelView


class UserProfileAdmin(ModelView, model=UserProfile):
    column_list = [UserProfile.first_name, UserProfile.last_name]

class CountryAdmin(ModelView, model=Country):
    column_list = [Country.country_name]

class RefreshTokenAdmin(ModelView, model=RefreshToken):
    column_list = [RefreshToken.token]

class CityAdmin(ModelView, model=City):
    column_list = [City.city_name]

class ServiceAdmin(ModelView, model=Service):
    column_list = [Service.service_name]

class HotelAdmin(ModelView, model=Hotel):
    column_list = [Hotel.hotel_name, Hotel.hotel_stars, Hotel.street]

class HotelImageAdmin(ModelView, model=HotelImage):
    column_list = [HotelImage.hotel_image]

class RoomAdmin(ModelView, model=Room):
    column_list = [Room.room_number, Room.type_room, Room.status, Room.price]

class RoomImageAdmin(ModelView, model=RoomImage):
    column_list = [RoomImage.room_image]

class BookingAdmin(ModelView, model=Booking):
    column_list = [Booking.check_in, Booking.check_out, Booking.created_date]

class ReviewAdmin(ModelView, model=Review):
    column_list = [Review.comment, Review.stars, Review.created_date]