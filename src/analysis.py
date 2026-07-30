from datetime import date

import numpy as np
import pandas as pd

from src.load import load_data
#  Find total bookings by hotel type.
def total_bookings_by_Hotel(df):
    print("total bookings by hotel type")
    print(df.where(df['is_canceled']==0).groupby("hotel")['is_canceled'].value_counts())
#  Calculate monthly booking trends.
def total_monthly_bookings(df):
    print(df.where(df['is_canceled']==0).groupby('arrival_date_month')['is_canceled'].value_counts())
#  Find cancellation percentage.
def cancellation_rate(df):
    print("Reserved Room wise cancellation percentage")
    print(df.where(df['is_canceled']==1).groupby("reserved_room_type")['is_canceled'].value_counts().idxmax())
    print("Assigned Room wise cancellation percentage")
    print(df.groupby("assigned_room_type")['is_canceled'].value_counts())
    d1=df.groupby('reserved_room_type')['is_canceled'].value_counts()
    print(d1)
    d2=df.groupby('assigned_room_type')['is_canceled'].value_counts()
    print(d2)
#  Analyze customer type.
def Customer_type(df):
    print("customer type based cancellation analysis ")
    print(df.groupby('customer_type')['is_canceled'].value_counts())

#  Calculate average stay duration.
def Average_stay(df):
    print("Average stay duration")


    print(((pd.to_datetime( df['arrival_date_year'].astype(str) + ' ' + df['arrival_date_month'] + ' ' + df['arrival_date_day_of_month'].astype(str)).where(df['reservation_status']=='Check-Out')-pd.to_datetime(df['reservation_status_date']).where(df['reservation_status']=='Check-Out'))).dt.days)
#  Retrieve bookings by country.
def Bookings_by_country(df):
    print(' bookings by country')
    print(df['country'].where(df['reservation_status']=='Check-Out').value_counts())


#  Find top 10 countries with the highest bookings.
def Top_10_countries_bookings(df):
    print("Top 10 countries room bookings")
    print(df.groupby('is_canceled')['country'].value_counts().head(10))

#  Find average room price.
def average_room_price(df):
    print("Average room price")
    print(df['adr'].where(df['is_canceled']==0).mean())
#  Rank hotels based on bookings.
def Hotel_ranking(df):
    print("Top hotels by bookings")
    print(df.where(df['reservation_status']=='Check-Out').groupby('reservation_status')['hotel'])
#  Find booking distribution by meal type.
def Booking_by_meal(df):
    print("bookings based on meal type")
    print(df.where(df['is_canceled']==0).groupby('meal')['is_canceled'].value_counts())

