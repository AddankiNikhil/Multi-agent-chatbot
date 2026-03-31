# import speech_recognition as sr
import os
import subprocess
import requests
# import webbrowser
# import wikipedia
import datetime
import psutil  # For battery status and system info
from voice_generator import audio_saver
AUDIO_DIR = "Audio_content"
# OpenWeatherMap API Key (Replace with your actual key)
api_key = "83ccb788f78694d572f631660edb7556"

# def recognize_speech():
#     recognizer = sr.Recognizer()
#     with sr.Microphone() as source:
#         print("Listening...")
#         recognizer.adjust_for_ambient_noise(source)
#         try:
#             audio = recognizer.listen(source, timeout=5)
#             command = recognizer.recognize_google(audio).lower()
#             print(f"You said: {command}")
#             return command
#         except sr.UnknownValueError:
#             print("Sorry, I could not understand the audio.")
#         except sr.RequestError:
#             print("Could not request results, please check your internet connection.")
#         except sr.WaitTimeoutError:
#             print("Listening timed out.")
#         except KeyboardInterrupt:
#             print("Program interrupted by user.")
#             exit()
#     return ""

def open_application(command):
    apps = {
        "open google": "start chrome",
        "open chrome": "start chrome",
        "open firefox": "start firefox",
        "open edge": "start msedge",
        "open notepad": "notepad",
        "open word": "start winword",
        "open excel": "start excel",
        "open powerpoint": "start powerpnt",
        "open command prompt": "cmd",
        "open calculator": "calc",
        "open gmail": "start https://mail.google.com/",
        "open youtube": "start https://www.youtube.com/",
        "open whatsapp": "start https://web.whatsapp.com/",
        "open zoom": "start zoom",
        "open skype": "start skype",
        "open spotify": "start spotify",
        "open settings": "start ms-settings:",
        "open task manager": "start taskmgr",
        "open file explorer": "start explorer",
        "open control panel": "start control",
        "open paint": "mspaint",
        "open vs code": "code",
        "open pycharm": "pycharm64",
        "open android studio": "studio64",
        "open terminal": "wt",
        "open linkedin": "start https://www.linkedin.com/",
        "open github": "start https://github.com/",
        "open stack overflow": "start https://stackoverflow.com/",
        "open twitter": "start https://twitter.com/",
        "open facebook": "start https://www.facebook.com/",
    }

    if command in apps:
        action=apps[command]
        try:
            subprocess.run(action, shell=True, check=True)
            path= "Opening " + command.replace('open ', '').title()+".wav"
            path=os.path.join(AUDIO_DIR,path)
            audio_saver("Opening " + command.replace('open ', '').title(), path)
            return path
        except subprocess.CalledProcessError as e:
            path="Error opening application: " + str(e)+".wav"
            path=os.path.join(AUDIO_DIR,path)
            audio_saver("Error opening application: " + str(e), path)            
            return path
        
    elif "current time" in command:
        now = datetime.datetime.now().strftime("%H:%M:%S")
        # print(f"The current time is {now}")
        path="The current time is "+now+".wav"
        path=os.path.join(AUDIO_DIR,path)
        audio_saver("The current time is "+now, path)
        return path
    elif "current date" in command:
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        # print(f"Today's date is {today}")
        path="Today's date is "+today+".wav"
        path=os.path.join(AUDIO_DIR,path)
        audio_saver("Today's date is "+today, path) 
        return path
    elif "weather" in command:
        return get_weather()
    elif "current location" in command:
        return get_location()
    elif "battery status" in command:
        return check_battery()
    elif "system info" in command:
        return get_system_info()
    elif "latest news" in command:
        return get_news()
    elif "shutdown computer" in command:
        os.system("shutdown /s /t 5")
        print("Shutting down in 5 seconds...")
    elif "restart computer" in command:
        os.system("shutdown /r /t 5")
        print("Restarting in 5 seconds...")
    elif "log off" in command:
        os.system("shutdown /l")
        print("Logging off...")
    else:
        path="Application_not_recognized.wav"
        path=os.path.join(AUDIO_DIR,path)
        audio_saver("Sorry,Application or command not recognized", path)
        return path
def get_weather():
    url = "http://ip-api.com/json/"
    location_data = requests.get(url).json()
    city = location_data.get("city", "")

    if city:
        weather_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
        weather_data = requests.get(weather_url).json()
        if weather_data.get("main"):
            temp = weather_data["main"]["temp"]
            description = weather_data["weather"][0]["description"]
            # print(f"The current weather in {city} is {description} with a temperature of {temp}°C.")
            path=f"The current weather in {city} is {description} with a temperature of {temp}°C.wav"
            path=os.path.join(AUDIO_DIR,path)
            audio_saver(f"The current weather in {city} is {description} with a temperature of {temp}°C", path)
            return path
        else:
            path="Could_not_retrieve_weather_information.wav"
            path=os.path.join(AUDIO_DIR,path)
            audio_saver("Sorry,Could not retrieve weather information", path)
            return path
            # print("Could not retrieve weather information.")
    else:
        path="Could_not_determine_location.wav"
        path=os.path.join(AUDIO_DIR,path)
        audio_saver("Could not determine location", path)
        return path
        # print("Could not determine location.")

def get_location():
    url = "http://ip-api.com/json/"
    location_data = requests.get(url).json()
    city = location_data.get("city", "Unknown")
    country = location_data.get("country", "Unknown")
    path=f"Your current location is {city}, {country}.wav"
    path=os.path.join(AUDIO_DIR,path)
    audio_saver(f"Your current location is {city}, {country}", path)
    return path
    # print(f"Your current location is {city}, {country}.")

def check_battery():
    battery = psutil.sensors_battery()
    if battery:
        percent = battery.percent
        path=f"Battery percentage: {percent}%.wav"
        path=os.path.join(AUDIO_DIR,path)
        audio_saver(f"Battery percentage: {percent}%", path)
        return path
        # print(f"Battery percentage: {percent}%")
    else:
        path="Battery status not available.wav"
        path=os.path.join(AUDIO_DIR,path)
        audio_saver("Battery status not available", path)
        return path
        # print("Battery status not available.")

def get_system_info():
    cpu_usage = psutil.cpu_percent(interval=1)
    ram_usage = psutil.virtual_memory().percent
    path=f"CPU Usage: {cpu_usage}%. RAM Usage: {ram_usage}%.wav"
    path=os.path.join(AUDIO_DIR,path)
    audio_saver(f"CPU Usage: {cpu_usage}%. RAM Usage: {ram_usage}%", path)
    return path
    # print(f"CPU Usage: {cpu_usage}%")
    # print(f"RAM Usage: {ram_usage}%")

def get_news():
    news_api_key = "77cf708303114f7bad30e1380d55c332"  # Replace with an actual News API key
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={news_api_key}"
    news_data = requests.get(url).json()
    
    if "articles" in news_data:
        news="The News is as follows"
        for i, article in enumerate(news_data["articles"][:5], start=1):
            print(f"{i}. {article['title']}")  # Print the news headline
        path="news.wav"
        path=os.path.join(AUDIO_DIR,path)
        audio_saver(news, path)
        return path
    else:
        # print("Could not retrieve news.")
        path="no_news.wav"
        path=os.path.join(AUDIO_DIR,path)
        audio_saver("Could not retrieve news", path)
        return path
# if __name__ == "__main__":
#     while True:
#         command = recognize_speech()
#         if command:
#             if "exit" in command or "quit" in command:
#                 print("Exiting program.")
#                 break
#             open_application(command)