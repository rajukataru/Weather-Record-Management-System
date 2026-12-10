
import streamlit as st
from database import get_connection
from datetime import date
import csv
import io

st.set_page_config(
    page_title="Weather Record Management System",
    page_icon="🌦️",
    layout="wide"
)

st.title("🌦️ Weather Record Management System")
st.write("Store, search, and analyze weather records for different cities.")

tab1, tab2, tab3 = st.tabs([
    "Add Weather Record",
    "Search Records",
    "Weather Reports"
])


# TAB 1: ADD WEATHER RECORD
with tab1:
    st.subheader("Enter Weather Details")

    with st.form("weather_form"):
        city = st.text_input("City Name")
        record_date = st.date_input("Record Date", value=date.today())
        min_temp = st.number_input("Minimum Temperature (°C)", value=20.0)
        max_temp = st.number_input("Maximum Temperature (°C)", value=30.0)
        humidity = st.number_input(
            "Humidity (%)", min_value=0.0, max_value=100.0, value=60.0
        )
        rainfall = st.number_input("Rainfall (mm)", min_value=0.0, value=0.0)

        submitted = st.form_submit_button("Save Weather Record")

    if submitted:
        if not city.strip():
            st.error("Please enter a city name.")
        elif min_temp > max_temp:
            st.error("Minimum temperature cannot exceed maximum temperature.")
        else:
            conn = None
            cursor = None
            try:
                conn = get_connection()
                cursor = conn.cursor()

                cursor.execute(
                    """
                    INSERT INTO weather_records
                    (city, record_date, min_temp, max_temp, humidity, rainfall)
                    VALUES (%s, %s, %s, %s, %s, %s)
                    """,
                    (
                        city.strip().title(),
                        record_date,
                        min_temp,
                        max_temp,
                        humidity,
                        rainfall
                    )
                )

                conn.commit()
                st.success("Weather record saved successfully!")

            except Exception as e:
                if conn:
                    conn.rollback()
                st.error(f"Could not save record: {e}")
                st.info(
                    "Check your MySQL connection. A city can have only one "
                    "record per date in this database."
                )

            finally:
                if cursor:
                    cursor.close()
                if conn:
                    conn.close()


# TAB 2: SEARCH WEATHER RECORDS
with tab2:
    st.subheader("Search Weather Records")

    search_city = st.text_input("Enter city name", key="search_city")

    if st.button("Search Records"):
        conn = None
        cursor = None

        try:
            conn = get_connection()
            cursor = conn.cursor()

            cursor.execute(
                """
                SELECT record_id, city, record_date, min_temp, max_temp,
                       humidity, rainfall
                FROM weather_records
                WHERE city LIKE %s
                ORDER BY record_date DESC
                """,
                (f"%{search_city.strip()}%",)
            )

            records = cursor.fetchall()

            if records:
                st.write(
                    "| ID | City | Date | Min °C | Max °C | Humidity % | Rainfall mm | Average °C |"
                )
                st.write("|---|---|---|---:|---:|---:|---:|---:|")

                averages = []

                for row in records:
                    avg_temp = (float(row[3]) + float(row[4])) / 2
                    averages.append(avg_temp)

                    st.write(
                        f"| {row[0]} | {row[1]} | {row[2]} | "
                        f"{row[3]} | {row[4]} | {row[5]} | {row[6]} | "
                        f"{avg_temp:.2f} |"
                    )

                st.metric(
                    "Average Temperature for Search (°C)",
                    f"{sum(averages) / len(averages):.2f}"
                )
            else:
                st.warning("No records found for this city.")

        except Exception as e:
            st.error(f"Search failed: {e}")

        finally:
            if cursor:
                cursor.close()
            if conn:
                conn.close()


# TAB 3: WEATHER REPORTS
with tab3:
    st.subheader("Weather Reports")

    conn = None
    cursor = None

    try:
        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT record_id, city, record_date, min_temp, max_temp,
                   humidity, rainfall
            FROM weather_records
            ORDER BY record_date DESC
            """
        )

        records = cursor.fetchall()

        if not records:
            st.info("No weather records yet. Add some records first.")

        else:
            total_records = len(records)
            average_temps = [
                (float(row[3]) + float(row[4])) / 2 for row in records
            ]
            highest_temp = max(float(row[4]) for row in records)

            col1, col2, col3 = st.columns(3)
            col1.metric("Total Records", total_records)
            col2.metric(
                "Overall Average Temperature (°C)",
                f"{sum(average_temps) / total_records:.2f}"
            )
            col3.metric("Highest Maximum Temperature (°C)", f"{highest_temp:.2f}")

            st.subheader("All Weather Records")

            headers = [
                "ID", "City", "Date", "Min Temp", "Max Temp",
                "Humidity", "Rainfall"
            ]
            table_data = [headers]

            for row in records:
                table_data.append([str(value) for value in row])

            st.table(table_data)

            # Calculate city-wise average temperature
            city_totals = {}

            for row in records:
                city_name = row[1]
                avg_temp = (float(row[3]) + float(row[4])) / 2

                if city_name not in city_totals:
                    city_totals[city_name] = []

                city_totals[city_name].append(avg_temp)

            city_summary = {
                city_name: sum(temps) / len(temps)
                for city_name, temps in city_totals.items()
            }

            st.subheader("City-wise Average Temperature")
            st.bar_chart(city_summary)

            # CSV report download
            output = io.StringIO()
            writer = csv.writer(output)

            writer.writerow([
                "Record ID", "City", "Date", "Minimum Temperature",
                "Maximum Temperature", "Humidity", "Rainfall"
            ])

            for row in records:
                writer.writerow(row)

            st.download_button(
                "Download Weather Report (CSV)",
                data=output.getvalue(),
                file_name="weather_report.csv",
                mime="text/csv"
            )

    except Exception as e:
        st.error(f"Could not load weather reports: {e}")

    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()
