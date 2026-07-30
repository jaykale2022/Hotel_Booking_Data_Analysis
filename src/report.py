import os
import io
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Image, 
    Spacer
)
import matplotlib.pyplot as plt
from reportlab.lib.units import inch
from src.visualization import *
# from reportlab.graphics.shapes import Drawing, String
from svglib.svglib import svg2rlg
from src.load import *
df=load_data("data/hotelbookings.csv")
elements=[]
Styles=getSampleStyleSheet()
def generate_report(df):
    os.makedirs("report",exist_ok=True)

    pdf=SimpleDocTemplate(
        "report/PDF_report.pdf"
    )
    
    


    elements.append(
        Paragraph(
            "Hotel Booking Exploratory Data Analysis Report ",
            Styles["Title"]
        )
    )
    elements.append(Spacer(1,20))


    
    elements.append(
        Paragraph(
            "<b>Dataset Summary</b>",
            Styles["Heading2"]
        )
    )
    elements.append(Spacer(1,20))

    elements.append(
        Paragraph(
            f"Total Bookings:{len(df)}",
            Styles["BodyText"]
        )
    )
    elements.append(
        Paragraph(
            f"Total columns:{len(df.columns)}",
            Styles["BodyText"]
        )
    )
    elements.append(
        Paragraph(
            f"Missing Values:{df.isnull().sum()}",
            Styles["BodyText"]
        )
    )
    elements.append(Spacer(1,20))

#Revenue analysis
    elements.append(
        Paragraph(
            "Hotel Revenue Analysis",
            Styles["Title"]
        )
    )
    elements.append(
        Paragraph(
            f"Average Daily Rate :{df['adr'].where(df['is_canceled']==0).mean()}",
            Styles["BodyText"]
        )
    )
    elements.append(
        Paragraph(
            f"Maximum Daily Rate :{df['adr'].where(df['is_canceled']==0).max()}",
            Styles["BodyText"]
        )
    )
    elements.append(
        Paragraph(
            f"Minimum Daily Rate :{df['adr'].where(df['is_canceled']==0).min()}",
            Styles["BodyText"]
        )
    )
    elements.append(Spacer(1,20))


    elements.append(
        Paragraph(
            "Business Insights",
            Styles["Title"]
        )
    )
    room=df.where(df['is_canceled']==1).groupby('reserved_room_type')['is_canceled'].value_counts().idxmax()
    elements.append(
        Paragraph(
            f"Room type with most Cancellation percentage: {room[0]}",
            Styles["BodyText"]
        )
    )
    country=df.groupby('country')['is_canceled'].value_counts().idxmax()
    elements.append(
        Paragraph(
            f"Country of guests with the highest booking: {country[0]}",
            Styles["BodyText"]
        )
    )
    customer=df.groupby('customer_type')['is_canceled'].value_counts().idxmax()
    elements.append(
        Paragraph(
            f"Most popular customer type :{customer[0]}",
            Styles["BodyText"]
        )
    )
    leadtime=df['lead_time'].mean()
    elements.append(
        Paragraph(
            f"Average Lead time :{leadtime}",
            Styles["BodyText"]
        )
    )
    month=df.groupby('arrival_date_month')['adr'].max().idxmax()
    elements.append(
            Paragraph(
                f"Most profitable month by ADR:{month}",
                Styles["BodyText"]
            )
        )

    elements.append(Spacer(1,20))
    
    elements.append(
            Paragraph(
                "<b> Revenue Analysis Summary </b>: ",
                Styles["Heading2"]
            )
    )

    
    elements.append(
            Paragraph("1.Review Average Daily rate across Room type.",
            Styles["BodyText"])
            
    )
        
    elements.append(
            Paragraph(
                "2. Optimise on reducing average lead time. ",
                Styles["BodyText"]
            )
    )
    elements.append(
            Paragraph(
                "3.Improve on cancellation percentage across room types.",
                Styles["BodyText"]
            )
    )
    print()
    elements.append(
            Paragraph(
                "4.Monitor ADR across different seasons regularly.",
                Styles["BodyText"]
            )
    )
    print()
    elements.append(
            Paragraph(
                "5.Continue data-driven Hotel Revenue improvement.",
                Styles["BodyText"]
            )
    )
    elements.append(Spacer(1,20))

    elements.append(
        Paragraph(
            "Data Visualization Charts",
            Styles["Heading2"]
        )
    )
    fig=booking_plot(df)
    draw_fig(fig,"booking_plot")
    elements.append(Spacer(1,20))

    fig=reservation_status_countplot(df)
    draw_fig(fig,"reservation_status_countplot")
    elements.append(Spacer(1,20))

    fig=countrywise_bookings(df)
    draw_fig(fig,"countrywise_bookings")
    elements.append(Spacer(1,20))
    fig=room_type_histogram(df)
    draw_fig(fig,"room_type_histogram")
    elements.append(Spacer(1,20))
    fig=booking_cancelationspie(df)
    draw_fig(fig,"booking_cancelationspie")
    elements.append(Spacer(1,20))
    fig=hoteltype_countplot(df)
    draw_fig(fig,"hoteltype_countplot")
    elements.append(Spacer(1,20))
    fig=Leadtime_Histogram(df)
    draw_fig(fig,"Leadtime_Histogram")
    elements.append(Spacer(1,20))
    fig=ADR_distribution(df)
    draw_fig(fig,"ADR_distribution")
    elements.append(Spacer(1,20))
    fig=Correlationship_heatmap(df)
    draw_fig(fig,"Correlationship_heatmap")
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    elements.append(Spacer(1,20))
    fig=Hotelpair_plot(df)
    draw_fig(fig,"Pairplot on hotel dataset")

    pdf.build(elements)
    print("="*50)
    print("Final Report.pdf Generated successfully")
    print("="*50)
    
def draw_fig(fig,title):
    img_data = io.BytesIO()
    fig.savefig(img_data, format="svg")
    img_data.seek(0)
    drawing = svg2rlg(img_data)
    elements.append(
            Paragraph(
                f"{title}",
                Styles["BodyText"]
            )
        )
    elements.append(drawing)
    
