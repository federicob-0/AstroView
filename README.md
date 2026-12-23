# ASTROVIEWER
#### Video Demo:  <https://youtu.be/ViFAtKo-iVk>
#### Description:
This project is called AstroViewer and lets users see the beauties of space, with pictures and their explanations, in the form of a PDF report, using the NASA Astronomy Picture of the Day API.
I came up with this idea since I'm a big fan of astronomy myself and wanted to create something I could use every day, not just something I'd throw away after creating it.
I hope others can enjoy this program or find it useful.

This program uses the NASA API DEMO KEY as the default one, so there’s no need for users to get their own API KEY, the DEMO KEY comes with an hourly limit of 30 and a daily limit of 50 requests, enough to use the program yourself.
Though if one wants an hourly limit of 1,000 requests, sign up at <https://api.nasa.gov/> and create a .env file inside the project directory where you’ll write the following:
NASA_API_KEY="your_api_key"
just paste yours between quotes as a string and don’t change the variable name.

#### Files:
**project.py** file contains the main program code, which includes:
- various libraries namely requests, fpdf2, python-dotenv, os, datetime, sys, argparse and validator-collection.
- a class named "APOD"(Astronomy Picture of the Day), containing:
    - 5 instance variables storing all the informations for a picture(date, description, title, URL and link), with the link variable dynamically changing based on the date since one might find a video instead of a picture depending on what NASA uploaded;
    - \_\_str\_\_ method returning a short summary of the picture, showing date, title and link;
    - 2 class methods, namely "get_data" and "create_object", the first one using the requests library to fetch data from the API and returning it, while the other uses that data to create an object of class APOD and returns it;
    - create_report instance method uses the fpdf2 library and the object to create a PDF report.
- a main function containing all the functions calls for the program and used to better follow its processes, some of these are:
    - parse_arguments function uses the argparse library to extract the date input at the command line, returning it, and also shows how to correctly run the program when typing '-h' or '--help' at the command line;
    - check_date function takes as input the date from the previous function and returns it if correctly identified as a date, exiting with an error message if not;
    - check_apod_data function takes as input the JSON response, returning it if correctly identified as one, exiting with an error message if not.

**test_project.py** file contains the tests for the 3 functions "check_date", "check_apod_data" and "create_apod_object".

**requirements.txt** file contains the 4 PyPI libraries used, allowing for an easy install of this program's dependencies, these are requests, fpdf2, python-dotenv and validator-collection.

**DejaVuSans.ttf** file contains a font that is used exclusively for the creation of the PDF report, while testing the program I found a picture explanation that contained some characters that weren't supported by the library's default font HELVETICA, I set the new default to this font which supports all characters, hopefully eliminating similar problems in the future.

**report.pdf** contains the PDF file that is created after the program finishes running successfully, the file is 2 pages long, showing the picture on the first page and the date, title and explanation on the second one. The title on the second page is also clickable and contains the URL for the picture or the video depending on which one was uploaded for the day by NASA.

#### Exceptions:
- if a user doesn't input a valid date, the program will exit with an error message;
- if a user inputs a wrong date format, the program will exit with an error message;
- if no picture is found for a specific date, the program will exit with an error message;
- if NASA API has problems returning a valid response, the program will exit with an error message;
- if the response contains invalid JSON, the program will exit with an error message;
- if for some reason, NASA API doesn't return a single dictionary for this program to process, the program will exit with an error message;
- if a user inputs a date before 1995-06-16 or after today's date, the program will exit with an error message.
