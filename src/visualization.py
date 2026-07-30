import matplotlib.pyplot as plt

import seaborn as sns
import numpy as np
import pandas as pd



def booking_plot(df):
    months=df['arrival_date_month'].unique()
    monthly_bookings=np.array(df['arrival_date_month'].value_counts())
    print(type(monthly_bookings))
    fig,ax=plt.subplots()
    ax.set(xlabel='month',ylabel='guest count')
    ax.plot(months,monthly_bookings)
    plt.xticks(rotation=45)
    ax.grid()
    fig.savefig("images/bookings per month.png")
    fig.show()
    plt.close()
    return fig
# Add text elements
   
    

def reservation_status_countplot(df):
    plt.figure(figsize=(8,5))
    fig,ax=plt.subplots()
    sns.countplot(x="reservation_status",data=df)
    plt.xlabel("Month")
    plt.ylabel("Reservation_status")
    ax.grid()
    fig.savefig("images/reservationCount.png")
    plt.close()
    return fig


def countrywise_bookings(df):
    fig,ax=plt.subplots()
    countries=[str(i) for i in df['country'].unique()]
    values=np.array(df['country'].value_counts())
    plt.bar(countries[:10],values[:10],color='blue')
    plt.xticks(rotation=45)
    plt.title('country VS bookings analysis')
    plt.xlabel('country')
    plt.ylabel('bookings')
    ax.grid()
    plt.savefig("images/country_bookings.png")
    plt.show()
    plt.close()
    return fig

def room_type_histogram(df):
    d=pd.DataFrame(df)
    plt.figure(figsize=(8,5))
    fig,ax=plt.subplots()
    sns.histplot(data=d.sample(900),x="reserved_room_type",bins=500,kde=True)
    plt.title("Assigned Room types distribution")
    plt.xlabel("Room type distribution ")
    plt.ylabel("count")
    ax.grid()
    fig.savefig("images/room_type_hist.png")
    plt.show()
    plt.close()
    return fig
    

def booking_cancelationspie(df):
    plt.figure(figsize=(7,7))
    fig,ax=plt.subplots()
    labels=["not canceled","canceled"]
    df["is_canceled"].value_counts().plot(
        kind="pie",
        autopct="%1.1f%%"
    )
    plt.title("Cancel vs Not canceled")
    ax.legend(labels,title="bookings")
    ax.grid()
    fig.savefig("images/booking_cancellationspie.png")
    plt.show()
    plt.close()
    return fig
    

def hoteltype_countplot(df):
    plt.figure(figsize=(8,5))
    fig,ax=plt.subplots()
    sns.countplot(x="hotel",data=df)
    plt.title("Hotel type Distribution")
    plt.xlabel("Hotel type")
    plt.ylabel("count")
    ax.grid()
    fig.savefig("images/hoteltype_distribution.png")
    plt.show()
    plt.close()
    return fig

def Leadtime_Histogram(df):
    d=pd.DataFrame(df)
    plt.figure(figsize=(8,5))
    fig,ax=plt.subplots()
    g=sns.histplot(data=d,x="lead_time",bins=20,kde=True)
    plt.title("Lead Time Distribution")
    plt.xlabel("Lead Time (in minutes) ")
    plt.ylabel("lead time distribution")
    ax.grid()
    g.figure.savefig("images/leadtime_histogram.png")
    plt.show()
    plt.close()
    return g.figure

def ADR_distribution(df):
    d=pd.DataFrame(df)
    plt.figure(figsize=(8,5))
    fig,ax=plt.subplots()
    sns.histplot(data=d.sample(1000),x="adr",bins=20,kde=True)
    plt.title("ADR Distribution")
    plt.xlabel("ADR range")
    plt.ylabel("adr distribution")
    ax.grid()
    plt.savefig("images/ADR_distribution.png")
    plt.show()
    plt.close()
    return fig

def Correlationship_heatmap(df):
    plt.figure(figsize=(7,6))
    fig,ax=plt.subplots()
    co_matrix=df.corr(numeric_only=True)
    sns.heatmap(co_matrix,cmap="YlGnBu",annot=True)
    ax.grid()
    fig.savefig("images/heatmap.png")
    plt.show()
    plt.close()
    return fig

def Hotelpair_plot(df):
    plt.figure(figsize=(7,5))
    d=pd.DataFrame(df[['hotel','is_canceled',"lead_time"]])
    g=sns.pairplot(d,kind='scatter')    
    g.figure.savefig("images/pairplot.png")
    
    plt.show()
    plt.close()
    return g.figure
