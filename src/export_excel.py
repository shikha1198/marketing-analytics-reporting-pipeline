from openpyxl import Workbook
from config import REPORT_MONTH
from openpyxl.styles import Font, PatternFill
from datetime import datetime


def export_results(results):

    workbook = Workbook()

    # -----------------------------
    # KPI Sheet
    # -----------------------------
    kpi_sheet = workbook.active
    kpi_sheet.title = "KPIs"

    kpi_sheet["A1"] = "Marketing KPI Report"
    kpi_sheet["A1"].font = Font(size=16, bold=True)

    kpi_sheet["A2"] = "Generated On"
    kpi_sheet["B2"] = datetime.now().strftime("%d-%m-%Y %H:%M")

    kpi_sheet["A4"] = "KPI"
    kpi_sheet["B4"] = "Value"

    header_fill = PatternFill(
        start_color="4F81BD",
        end_color="4F81BD",
        fill_type="solid"
    )

    for cell in ["A4", "B4"]:
        kpi_sheet[cell].fill = header_fill
        kpi_sheet[cell].font = Font(color="FFFFFF", bold=True)

    row = 5

    # -----------------------------
    # Loop through results
    # -----------------------------

    for key, value in results.items():

        # -------------------------
        # KPI (Single Value)
        # -------------------------

        if not isinstance(value, list):

            kpi_name = key.replace("_", " ").title()

            kpi_sheet.cell(row=row, column=1).value = kpi_name
            kpi_sheet.cell(row=row, column=2).value = value

            row += 1

        # -------------------------
        # Trend Report
        # -------------------------

        else:

            trend_sheet = workbook.create_sheet(
                title=key.replace("_", " ").title()
            )

            trend_sheet["A1"] = key.replace("_", " ").title()
            trend_sheet["A1"].font = Font(size=16, bold=True)

            trend_sheet["A3"] = "Category"
            trend_sheet["B3"] = "Value"

            for cell in ["A3", "B3"]:
                trend_sheet[cell].fill = header_fill
                trend_sheet[cell].font = Font(color="FFFFFF", bold=True)

            trend_row = 4

            for record in value:

                trend_sheet.cell(
                    row=trend_row,
                    column=1
                ).value = record[0]

                trend_sheet.cell(
                    row=trend_row,
                    column=2
                ).value = record[1]

                trend_row += 1

            trend_sheet.column_dimensions["A"].width = 30
            trend_sheet.column_dimensions["B"].width = 20

    kpi_sheet.column_dimensions["A"].width = 35
    kpi_sheet.column_dimensions["B"].width = 20


    filename = REPORT_MONTH.replace("-", "_")

    workbook.save(f"output/monthly_report_{filename}.xlsx")

    print("✅ Excel Report Created Successfully!")