import pandas as pd
from src.load import load_data

def dataset_info(df):
    print("\n=============First 5 Hotel booking rows=============")
    print(df.head())

    print("\n=============Last 5 Hotel rows==============")
    print(df.tail())

    print("\n=============Dataset Info============")
    print(df.info())

    print("\n=============Dataset shape===========")
    print(df.shape)

    print("\n=============columns=================")
    
    print(df.columns)

    print("\n=============Data types==============")
    print(df.dtypes)

    print("\n=============statistical summary=====")
    print(df.describe())

def check_missing_values(df):
    print("\n===========check missing values======")
    print(df.isnull().sum())

def check_duplicates(df):
    print("\n===========Duplicate records=========")
    print(df.duplicated().sum())

def remove_duplicates(df):
    df=df.drop_duplicates()
    return df

def save_clean_data(df):
    df.to_csv("data/hotelbookings_cleaned.csv",index=False)
    print("\n cleaned dataset saved successfully")

def booking_trends(df):
    print("booking counts vs hotel analysis ")
    print(df.groupby('reservation_status_date')['hotel'].value_counts())
def cancel_trends(df):
    print("cancelation counts vs reservation status date Analysis ")
    print(df.groupby('reservation_status_date')['is_canceled'].value_counts())
    
def customer_types_count(df):
    print("Customer type count Analysis")
    print(df.groupby('reservation_status_date')['customer_type'].value_counts())
    
def room_preferences(df):
    print("reserved room type counts")
    print(df['assigned_room_type'].value_counts())
    
def lead_time(df):
    print("Max lead time per hotel analysis ")
    print(df.groupby('hotel')['lead_time'].max())

def country_wise_bookings(df):
    print("booking count based on country")
    print(df['country'].value_counts())

def seasonal_bookings(df):
    print("booking count according to seasons/quarters") 
    d=pd.Series((df['arrival_date_month'].value_counts()))
    months=df['arrival_date_month'].unique()
    for i in range(0,12,3):
        print(months[i:i+3],":",sum(d[i:i+3]))

