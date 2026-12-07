import os
import csv
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

CSV_FILE = "study_log.csv"

DAYS = {
    1: "Monday",
    2: "Tuesday",
    3: "Wednesday",
    4: "Thursday",
    5: "Friday",
    6: "Saturday",
    7: "Sunday"
}


class StudySession:
    def __init__(self, day, subject, minutes):
        self.day = day
        self.subject = subject
        self.minutes = minutes

    def to_row(self):
        return [self.day, self.subject, self.minutes]


def add_session():
    try:
        day = int(input("Enter day (1-7): "))

        if day not in DAYS:
            print("Invalid day! Enter between 1 and 7.")
            return

        subject = input("Enter subject: ").strip()

        if not subject:
            print("Subject cannot be empty.")
            return

        minutes = int(input("Enter minutes studied: "))

        if minutes <= 0:
            print("Minutes must be a positive whole number.")
            return

        session = StudySession(day, subject, minutes)

        file_exists = os.path.exists(CSV_FILE)

        with open(CSV_FILE, "a", newline="") as file:
            writer = csv.writer(file)

            if not file_exists or os.path.getsize(CSV_FILE) == 0:
                writer.writerow(["day", "subject", "minutes"])

            writer.writerow(session.to_row())

        print("Study session saved successfully!")

    except ValueError:
        print("Invalid input! Enter whole numbers for day and minutes.")

    except OSError as error:
        print("File error:", error)


def view_sessions():
    try:
        df = pd.read_csv(CSV_FILE)

        if df.empty:
            print("No study sessions found.")
            return

        df["Day Name"] = df["day"].map(DAYS)

        print("\n========== SAVED SESSIONS ==========")
        print(df.to_string(index=False))

    except FileNotFoundError:
        print("Error: study_log.csv file not found.")

    except (pd.errors.EmptyDataError, ValueError) as error:
        print("Unable to read CSV:", error)


def show_summary():
    try:
        df = pd.read_csv(CSV_FILE)

        if df.empty:
            print("No data available.")
            return

        minutes = pd.to_numeric(
            df["minutes"], errors="raise"
        ).to_numpy()

        total = np.sum(minutes)
        average = np.mean(minutes)
        longest = np.max(minutes)

        print("\n========== STUDY SUMMARY ==========")
        print("Total Study Time:", total, "minutes")
        print("Average Per Session:", round(average, 2), "minutes")
        print("Longest Session:", longest, "minutes")

        print("\nTotal Minutes By Subject:")
        print(df.groupby("subject")["minutes"].sum())

        print("\nTotal Minutes By Day:")
        daily = df.groupby("day")["minutes"].sum()
        daily = daily.reindex(range(1, 8), fill_value=0)
        daily.index = [DAYS[d] for d in daily.index]
        print(daily)

    except FileNotFoundError:
        print("Error: CSV file not found.")

    except (ValueError, KeyError) as error:
        print("Summary error:", error)


def display_charts():
    try:
        df = pd.read_csv(CSV_FILE)

        if df.empty:
            print("No data available for charts.")
            return

        df["minutes"] = pd.to_numeric(
            df["minutes"], errors="raise"
        )

        # Bar Chart
        subject_data = df.groupby("subject")["minutes"].sum()

        plt.figure(figsize=(8, 5))
        subject_data.plot(kind="bar")

        plt.title("Total Study Minutes by Subject")
        plt.xlabel("Subject")
        plt.ylabel("Total Minutes")
        plt.tight_layout()
        plt.savefig("subject_study_chart.png")
        plt.show()
        plt.close()

        # Line Chart
        daily_data = df.groupby("day")["minutes"].sum()
        daily_data = daily_data.reindex(range(1, 8), fill_value=0)

        plt.figure(figsize=(8, 5))
        plt.plot(
            [DAYS[d] for d in daily_data.index],
            daily_data.values,
            marker="o"
        )

        plt.title("Total Study Minutes by Day")
        plt.xlabel("Day")
        plt.ylabel("Total Minutes")
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.savefig("daily_study_chart.png")
        plt.show()
        plt.close()

        print("Both charts generated successfully!")

    except FileNotFoundError:
        print("Error: CSV file not found.")

    except (ValueError, KeyError, OSError) as error:
        print("Chart error:", error)


def main():

    print("\nWelcome to Weekly Study Time Tracker!")

    while True:

        print("\n========== MAIN MENU ==========")
        print("1. Add Study Session")
        print("2. View Saved Sessions")
        print("3. Show Study Summary")
        print("4. Display Charts")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            add_session()

        elif choice == "2":
            view_sessions()

        elif choice == "3":
            show_summary()

        elif choice == "4":
            display_charts()

        elif choice == "5":
            print("Thank you! Goodbye.")
            break

        else:
            print("Invalid choice! Please select 1-5.")


if __name__ == "__main__":
    main()
