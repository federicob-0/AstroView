# ASTROVIEW
#### Description:
This project is called AstroView and lets users see the beauties of space, with pictures and their explanations, in the form of a PDF report, using the NASA Astronomy Picture of the Day API.
I hope others can enjoy this or find it useful.

#### API Configuration:
This program uses the NASA API DEMO KEY by default, so there’s no need for users to get their own API KEY, the DEMO KEY comes with an hourly limit of 30 requests and a daily limit of 50 requests, which is enough to use the program yourself.
However, if one wants higher requests limits, sign up at <https://api.nasa.gov/> and create a .env file inside the project directory where you’ll put your own key, just paste it between quotes as a string and don’t change the variable name, as follows:  
NASA_API_KEY="your_api_key"  
Refer to the .env.example file for an example.

#### Files:
- **astroview.py** file contains the main program code.
- **requirements.txt** file contains the 3 PyPI libraries used, allowing for an easy install of this program's dependencies, these are requests, fpdf2, and python-dotenv.
- **DejaVuSans.ttf** file contains a font that is used exclusively for the creation of the PDF report.
- **.env.example** file contains an example of how you should set up your own API key.
- **report.pdf** contains the PDF file that is created after the program finishes running successfully, the file is 2 pages long, showing the picture on the first page, and the date, title and explanation on the second one. The title on the second page is also clickable and contains the URL for the picture or the video depending on which one was uploaded for the day by NASA.

#### Exceptions:
- if a user doesn't input a valid date, the program will exit with an error message;
- if a user inputs a date in the wrong format, the program will exit with an error message. The date must follow the ISO 8601 format (yyyy-mm-dd), for example 2023-08-25;
- if no picture is found for a specific date, the program will exit with an error message;
- if the NASA API fails to return a valid response, the program will exit with an error message;
- if the response contains invalid JSON, the program will exit with an error message;
- if a user inputs a date before 1995-06-16 (the first day an APOD picture was posted) or after today's date, the program will exit with an error message.
