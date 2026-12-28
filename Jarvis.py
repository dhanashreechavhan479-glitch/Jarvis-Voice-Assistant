import pyttsx3 
import speech_recognition as sr 
import datetime
import wikipedia 
import webbrowser
import os
import smtplib
import pyaudio
import pyautogui
from playsound import playsound

engine = pyttsx3.init('sapi5') 
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)


def speak(audio):
    engine.say(audio)
    engine.runAndWait()


def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour>=0 and hour<12:
        speak("Good Morning!")

    elif hour>=12 and hour<18:
        speak("Good Afternoon!")   

    else:
        speak("Good Evening! I am Robot. Please tell me how may I help you")
        speak("I am Robot. Please tell me how may I help you")       

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing...")    
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")

    except Exception as e:
        # print(e)    
        print("Say that again please...")  
        return "None"
    return query



import smtplib
import ssl
import os
from email.message import EmailMessage

def sendEmail(to, content):
    sender = "dhanashreechavhan479@gmail.com"
    password = os.environ.get("GMAIL_APP_PASSWORD", "").replace(" ", "")

    try:
        msg = EmailMessage()
        msg["From"] = sender
        msg["To"] = to
        msg["Subject"] = "Message from Jarvis"
        msg.set_content(content)

        with smtplib.SMTP("smtp.gmail.com", 587, timeout=30) as server:
            server.ehlo()
            server.starttls(context=ssl.create_default_context())
            server.ehlo()

            print("Logging in...")
            server.login(sender, password)

            print("Sending email...")
            server.send_message(msg)

        print("Email sent successfully!")
        return True

    except Exception as e:
        print("Email error:", type(e).__name__, e)
        return False
    
import requests
from urllib.parse import quote

def searchWikipedia(query):
    search_query = query.lower().replace("wikipedia", "").strip()

    if not search_query:
        speak("Please tell me what to search.")
        return

    
    if search_query == "python":
        search_query = "Python (programming language)"

    url = (
        "https://en.wikipedia.org/api/rest_v1/page/summary/"
        + quote(search_query.replace(" ", "_"), safe="")
    )

    try:
        speak("Searching Wikipedia")
        response = requests.get(
            url,
            headers={"User-Agent": "JarvisAssistant/1.0"},
            timeout=15
        )
        response.raise_for_status()
        data = response.json()

        if data.get("type") == "disambiguation":
            speak("Please be more specific and search again.")
            return

        result = data.get("extract", "").strip()
        if not result:
            speak("No information found.")
            return

        print("\nAccording to Wikipedia:")
        print(result)
        speak("According to Wikipedia")
        speak(result)

    except requests.exceptions.RequestException as e:
        print("Wikipedia request error:", e)
        speak("I couldn't retrieve the Wikipedia page.")
    except ValueError as e:
        print("Response error:", e)
        speak("I couldn't read the response.")

if __name__ == "__main__":
    wishMe()
    while True:
        query = takeCommand().lower()
        if 'wikipedia' in query.lower():
            searchWikipedia(query)
            

        elif 'open youtube' in query:
            webbrowser.open("youtube.com")

        elif 'open google' in query:
            webbrowser.open("google.com")

        elif 'open flipkart' in query:
            webbrowser.open("https://www.flipkart.com/")
            
        elif 'open whatsapp' in query:
            os.system("start whatsapp:")
            
        elif 'take screenshot' in query:
            image = pyautogui.screenshot()
            image.save("C:/Users/Dhanashree/Videos/Pictures/Screenshots/4.png")
            print("Screenshot saved!")
            
        elif 'weather' in query:
            def get_weather(city):
                import requests  
                API_KEY = "198a5ba018bc042ad4e69563fd3effd2"  
                url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
                response = requests.get(url).json()
                if response.get("main"):
                    temp = response["main"]["temp"]
                    desc = response["weather"][0]["description"]
                    return f"{city.title()}: {desc}, {temp}°C"
                else:
                    return "City not found."
            city = input("Enter city name: ")
            print(get_weather(city))



        elif 'play music' in query:
            import pygame
            import time
            pygame.mixer.init()
            pygame.mixer.music.load("C:/Users/HP/Desktop/mp3/shree.mp3")
            pygame.mixer.music.play()
            print("Music started...")
        elif 'stop music' in query:
            pygame.mixer.music.stop()
            print("Music stopped.")
            
        elif 'shutdown' in query:
            import os
            os.system("shutdown /s /t 60")
            
        
        elif 'the time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")    
            speak(f"Sir, the time is {strTime}")
        
        elif 'email' in query:
            speak("Please enter your message.")

            content = input("Enter your message: ").strip()

            if content:
                to = "dhanashreechavhan479@gmail.com"

                print("Message:", content)
                print("Starting email function...")

                speak("Sending your email.")

                if sendEmail(to, content):
                    speak("Your email has been sent successfully.")
                else:
                    speak("Sorry, email sending failed.")
            else:
                speak("The message cannot be empty.")
                
        elif 'live image' in query:
            import cv2
            cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)
            if not cap.isOpened():
                print("Error: Cannot access webcam!")
                exit()
            print("Webcam Started Successfully!")
            print("Press C to Capture Screenshot")
            print("Press Q to Exit")
            while True:
                ret, frame = cap.read()
                if not ret:
                    print("Unable to read camera frame")
                    break
                cv2.imshow("Webcam Screenshot", frame)
                key = cv2.waitKey(1) & 0xFF
                if key == ord('c'):
                    filename = "C:/Users/Dhanashree/Videos/Pictures/1.jpg"
                    success = cv2.imwrite(filename, frame)
                    if success:
                        print("Screenshot Saved Successfully!")
                        print("Location:", filename)
                    else:
                        print("Error: Image not saved!")

                    break
                elif key == ord('q'):
                    print("Webcam Closed!")
                    break
            cap.release()
            cv2.destroyAllWindows()

            