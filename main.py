# importing files

import speech_recognition as sr 
import webbrowser
import pyttsx3

engine = pyttsx3.init()

# function to speak text
def speak(text):
    engine.say(text)
    engine.runAndWait()

# function to process commands
def processed_comand(comand):
    
    if "open youtube" in comand:
        speak("opening youtube")
        webbrowser.open("https://www.youtube.com")
    elif ("open google" in comand) or ("open browser" in comand):
        speak("opening google")
        webbrowser.open("https://www.google.com")
    elif "open stackoverflow" in comand:
        speak("opening stackoverflow")
        webbrowser.open("https://www.stackoverflow.com")
    elif "play music" in comand:
        speak("playing music")
        webbrowser.open("https://www.spotify.com")
    elif "the time" in comand:
        from datetime import datetime
        now = datetime.now()
        current_time = now.strftime("%H:%M:%S")
        speak(f"sir the time is {current_time}")
    elif "open code" in comand:
        speak("opening visual studio code")
        codePath = "C:\\Users\\hp\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
        os.startfile(codePath)
    elif "exit" in comand:
        speak("exiting sir, have a good day")
        exit()
    elif "play" in comand:
        import music
        song = comand.replace("play", "")
        song.lower()
        

    else:
        speak("i am sorry sir, i can't do that right now")
        print("command not recognized")

# input function for testing purposes
# def input_comand():
#     comand = input("enter your command: ")
#     return comand

# main function
if __name__ == "__main__":
    speak("initializing jarvis")

# infinite loop to keep the program running
    while(True):
        r = sr.Recognizer()
        print("recognizing...")

        try:
            comand = ""
            with sr.Microphone() as source:
                print("listening...")
                audio = r.listen(source, timeout=2, phrase_time_limit=2)
                comand = r.recognize_google(audio).lower()

            # comand = input_comand()  # testing purposes

            if(comand.lower() == "jarvis"):
                speak("boliye sir ji")
                print("jarvis activated")

                with sr.Microphone() as source:
                    print("listening...")
                    audio = r.listen(source, timeout=5, phrase_time_limit=5)
                comand = r.recognize_google(audio).lower()
                # comand = input_comand()   # testing purposes
                processed_comand(comand)

        except Exception as e:
            print("error; {0}".format(e))
