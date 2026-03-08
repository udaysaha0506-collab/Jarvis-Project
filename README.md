Jarvis Voice Assistant (Python)
Project Overview

Jarvis is a simple voice-controlled assistant built using Python.
It listens to voice commands, converts speech into text, processes the command, and responds using text-to-speech.

The project demonstrates practical usage of Python libraries for speech recognition, automation, and voice interaction. It simulates a basic virtual assistant capable of performing several useful daily tasks.

Features

Jarvis currently supports the following functionalities:

Smart Greeting System
Automatically greets the user with Good Morning, Good Afternoon, or Good Evening based on the current system time.

Wikipedia Search
Searches Wikipedia for a given topic and reads out a short summary.

Open Applications
Opens installed applications on the computer using voice commands.

Open Websites
Quickly opens commonly used websites such as Google and YouTube in the default web browser.

Tell Current Time
Announces the current system time using text-to-speech.

Tell Jokes
Responds with random jokes to make the interaction more engaging.

Basic Calculations
Performs simple mathematical calculations based on spoken input.

Technologies Used

Python

SpeechRecognition

Pyttsx3 (Text-to-Speech)

Wikipedia API

Webbrowser module

Datetime module

Project Structure
Jarvis/
│
├── main.py            # Main program file
├── requirements.txt   # Project dependencies
├── README.md          # Project documentation
├── .gitignore         # Files ignored by Git
└── .venv/             # Virtual environment (not pushed to GitHub)
Installation
1. Clone the Repository
git clone https://github.com/yourusername/jarvis-voice-assistant.git
cd jarvis-voice-assistant
2. Create a Virtual Environment
python -m venv .venv
3. Activate the Virtual Environment

Windows

.venv\Scripts\activate

Mac / Linux

source .venv/bin/activate
4. Install Dependencies
pip install -r requirements.txt
Run the Project
python main.py

After running the program, Jarvis will start listening for voice commands.

Example Commands

You can try commands such as:

"Open Google"

"Open YouTube"

"Search Wikipedia for Python"

"What is the time?"

"Tell me a joke"

"Calculate 5 plus 10"

Author

Uday Saha
B.Tech Computer Science Engineering Student

License

This project is open-source and available for educational purposes.