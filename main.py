import os
from src.load import load_data
from src.visualization import *
from src.report import generate_report
from src.preprocessing_data import *
from src.analysis import *
os.makedirs("images",exist_ok=True)


print("\n " + "=" * 60)
print("Loading Dataset")
print("="*60)

df=load_data("data/hotelbookings.csv")

print("\n" +"=" *60)
print("Data Preprocessing")
print("="*60)


dataset_info(df)

check_missing_values(df)

check_duplicates(df)

df= remove_duplicates(df)

save_clean_data(df)

booking_trends(df)

cancel_trends(df)

customer_types_count(df)

room_preferences(df)

lead_time(df)

country_wise_bookings(df)

seasonal_bookings(df)

#Business Analysis

print("\n" +"=" *60)
print("Business Analysis")
print("="*60)

total_bookings_by_Hotel(df)

total_monthly_bookings(df)

cancellation_rate(df)

Customer_type(df)

Average_stay(df)

Bookings_by_country(df)

Top_10_countries_bookings(df)

average_room_price(df)

Hotel_ranking(df)

Booking_by_meal(df)

print("\n" +"=" *60)
print("Generating Visualizations")
print("="*60)

booking_plot(df)

reservation_status_countplot(df)

countrywise_bookings(df)

room_type_histogram(df)

booking_cancelationspie(df)

hoteltype_countplot(df)

Leadtime_Histogram(df)

ADR_distribution(df)

Correlationship_heatmap(df)

Hotelpair_plot(df)

print("\n" +"=" *60)
print("Generating pdf report ")
print("="*60)

generate_report(df)

print("\n" +"=" *60)
print("Project Completed successfully")
print("="*60)