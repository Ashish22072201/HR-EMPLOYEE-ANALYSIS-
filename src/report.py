from reportlab.platypus import(
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image

)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
import os 

def generate_pdf_report(df):

    os.makedirs("reports",exist_ok=True)

    pdf = SimpleDocTemplate("reports/Hr_Report.pdf")

    styles = getSampleStyleSheet()

    story =[]

    # Title 

    story.append(Paragraph("Employee Performance & Hr Analytics Report ", styles["Title"]))
    story.append(Spacer(1,20))

    # Dataset Overview 
    story.append(Paragraph("Dataset Overview",styles["Heading1"]))
    story.append(Paragraph(f"Total Rows :{len(df)}",styles["Normal"]))
    story.append(Paragraph(f"Total Columns :{len(df.columns)}",styles["Normal"]))
    story.append(Spacer(1,15))

    # Data Cleaning 

    story.append(Paragraph("Data Cleaning ",styles["Heading1"]))
    story.append(Paragraph(": Missing values handled",styles["Normal"]))
    story.append(Paragraph(": Duplicate Records Removed",styles["Normal"]))
    story.append(Spacer(1,15))

    #Statistical 

    story.append(Paragraph("Statistical Summary",styles["Heading1"]))

    summary = df.describe().round(2)

    for column in summary.columns:

        story.append(
            Paragraph(
                f"<b>{column}</b><br/>{summary[column].to_string()}",
                styles["Code"]
            )
        )

        story.append(Spacer(1,10))

    # Visualization 
    story.append(Paragraph("Visualization ",styles["Heading1"]))

    images = [
        "Age_distribution.png",
        "Average_Salary_Department.png",
        "Correlation_Heatmap.png",
        "Department_Count.png",
        "Education_count.png",
        "Experience_Salary.png",
        "Experience_Boxplot.png",
        "Gender_count.png",
        "Pair_Plot.png",
        "Salary_Boxplot.png",
        "salary_Distribution.png",
        "Work_Mode_Pie.png"
    ]
    for img in images:
        if os.path.exists(f"images/{img}"):
            story.append(Image(f"images/{img}",width=6*inch,height=4*inch))
            story.append(Spacer(1,10))

    # Business Insights 

    story.append(Paragraph("Business Insights",styles["Heading1"])) 
    story.append(Paragraph(": Highest Salary Department ",styles["Normal"]))
    story.append(Paragraph(": Average Performance Calculated",styles["Normal"]))
    story.append(Paragraph(": Attrition Analysed ",styles["Normal"]))
    story.append(Spacer(1,15))

    # Conclusion 
    story.append(Paragraph("Conclusion",styles["Heading1"]))
    story.append(
        Paragraph(
            "The **Employee Performance & HR Analytics** project successfully analyzes HR data using **Python, MySQL, Pandas, Matplotlib, Seaborn, and ReportLab**. The project begins with data cleaning and preprocessing to ensure accurate and reliable analysis. The cleaned dataset is then imported into MySQL, where SQL queries are used to extract meaningful business insights such as department-wise employee count, average salary, top-paid employees, attrition analysis, work mode distribution, and gender distribution. " \
            "Using Python, the project performs descriptive statistics, correlation analysis, salary analysis, performance analysis, and department-wise comparisons. Various visualizations help understand employee demographics, salary trends, experience distribution, education levels, work modes, and performance patterns. Finally, all findings are summarized in a professionally generated PDF report. " 
            "This project demonstrates how data analytics can support HR departments in making data-driven decisions related to employee performance, salary planning, workforce distribution, and attrition management. It also highlights practical skills in data preprocessing, SQL, data analysis, visualization, report generation, and end-to-end project development, making it a strong portfolio project for Data Analyst and Data Science roles.",

            styles["Normal"]
        )
    )

    pdf.build(story)

    print("PDF REPORT GENERATED SUCCESSFULLY")