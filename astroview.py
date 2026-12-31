import requests
from fpdf import FPDF
from dotenv import load_dotenv
import os
from datetime import date as d
import sys
import argparse

load_dotenv()
API_KEY = os.getenv("NASA_API_KEY", "DEMO_KEY")


class InvalidDateError(ValueError):
    pass


class APOD:
    def __init__(self, date, explanation, url, title, video_url):
        self.date = date
        self.explanation = explanation
        self.url = url
        self.title = title
        self.link = video_url or url

    def __str__(self):
        return f"Date: {self.date}\nTitle: {self.title}\nURL: {self.link}"

    @classmethod
    def get_data(cls, api_key="DEMO_KEY", date=None):
        if date is None:
            date = d.today()
        else:
            # Raises ValueError if date is a word or not ISO 8601 format
            date = d.fromisoformat(date)
            if date < d.fromisoformat("1995-06-16") or date > d.today():
                raise InvalidDateError(
                    "Date must be between 1995-06-16 and today. Date can't be tomorrow."
                )
        request_date = f"{str(date.year)[2:]}{date.month:02}{date.day:02}"
        response = requests.get(
            f"https://science.nasa.gov/wp-json/wp/v2/apod-basic/{request_date}?api_key={api_key}",
            timeout=15,
        )
        response.raise_for_status()
        return response.json()

    @classmethod
    def create_object(cls, data):
        if not isinstance(data, dict):
            raise TypeError("Data must be a dict from NASA APOD API")
        if data["media_type"].lower() == "video":
            url = data.get("thumbnail_url")
            video_url = data.get("url", "")
        else:
            url = data.get("hdurl", data.get("url"))
            video_url = ""
        return cls(data["date"], data["explanation"], url, data["title"], video_url)

    def create_report(self):
        pdf = FPDF()
        # image
        pdf.set_page_background((00, 00, 00))
        pdf.add_page(orientation="L")
        pdf.image(self.url, w=pdf.epw, h=pdf.eph, keep_aspect_ratio=True)
        pdf.set_page_background(None)
        pdf.add_page(format="a3")
        # date
        for style in ["", "b", "i", "bi"]:
            pdf.add_font(style=style, fname="DejaVuSans.ttf")
        pdf.set_font("DejaVuSans", size=24)
        pdf.cell(text=self.date, center=True, new_x="LMARGIN", new_y="NEXT")
        pdf.ln(2)
        # title
        pdf.set_font("DejaVuSans", size=34)
        pdf.multi_cell(
            w=0,
            h=15,
            text=self.title,
            link=self.link,
            align="C",
            new_x="LMARGIN",
            new_y="NEXT",
        )
        pdf.ln(8)
        # explanation
        pdf.set_font("DejaVuSans", size=22)
        pdf.write_html(self.explanation.removeprefix("<strong>Explanation:</strong>"))
        pdf.output("report.pdf")


def main():
    # parse command-line arguments to extract date
    args = parse_arguments()

    print("Fetching data...")

    # get data from NASA API for the specific date
    apod_data = get_apod_data(api_key=API_KEY, date=args.date)
    # create instance of class APOD from data received
    apod = create_apod_object(apod_data)
    # create PDF report from class APOD object
    create_apod_report(apod)

    print(apod)
    print("✅ The PDF report was successfully created.")


def create_apod_object(data):
    try:
        return APOD.create_object(data)
    except TypeError:
        sys.exit(
            "Unable to process the data, try again or choose a different date if the issue persists."
        )


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Creates an Astronomical picture of the day report based on date given, today by default."
    )
    parser.add_argument(
        "-d",
        "--date",
        help="the date used to create a report (default: today) (example: 2024-07-29)",
    )
    return parser.parse_args()


def get_apod_data(api_key="DEMO_KEY", date=None):
    try:
        return APOD.get_data(api_key=api_key, date=date)
    except requests.exceptions.JSONDecodeError:
        sys.exit("Unable to decode the data, try again later if the issue persists.")
    except requests.exceptions.Timeout:
        sys.exit("The request timed out, try again later if the issue persists.")
    except requests.exceptions.HTTPError as e:
        sys.exit(f"The server returned an error, try again later if it persists. ({e.response.status_code})")
    except requests.exceptions.RequestException:
        sys.exit("An error occured while handling the request, try again later if the issue persists.")
    except InvalidDateError as e:
        sys.exit(e)
    except ValueError:
        sys.exit("Invalid date, use a YYYY-MM-DD format (Example: 2024-07-29).")


def create_apod_report(apod):
    try:
        apod.create_report()
    except FileNotFoundError:
        sys.exit("A picture for this day was not found, choose a different date.")


if __name__ == "__main__":
    main()
