import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
engine=pyttsx3.init()

audio='hello Shaaank'
BossName="Shaaank"
callable="boss"
def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def time():
    Time=datetime.datetime.now().strftime("%I:%M:%S") #(In place of  I)H-->24hr format

    speak("The current Time is")
    speak(Time)

def date():
    year=datetime.datetime.now().year
    month=datetime.datetime.now().month
    date=datetime.datetime.now().date
    day=datetime.datetime.now().day
    speak("today is")
    speak(day)
    speak(month)
    speak(year)
    
    #speak(day)

def wishme():
    
    speak(f"Mr. {BossName}")
    hour=datetime.datetime.now().hour
    if hour >3 and hour <12 :
        word="good morning"+callable
        speak(word)
    elif hour>12 and hour<18:
        word="good afternoon"+callable
        speak(word)
    else:
        word="good evening"+callable
        speak(word)
    speak("How can i assist you")

def takecommand():
    r=sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening.....")
        r.pause_threshold=1
        
        audio = r.listen(source)

    try:
        print("Recognizing.....")
        query = r.recognize_google(audio, language='en-US')
        print(query)
    except Exception as e:
        print(e)
        print("Say that again Please....")
        return "None"
    return query

if __name__ == "__main__":

    while True:
        query=takecommand().lower()
        
        if 'hello' in query:
            wishme()
        elif 'time' in query:
            time()   
        elif 'day' in query:
            date()
        elif 'bye' in query:
            speak("Bye Sir! , see you later")
        elif 'exit'  in query:
            break
        elif 'wikipedia' in query:
            speak("searching")
            query=query.replace('wekipedia','')
            result=wikipedia.summary(query,sentences=3)
            speak("According to wikipedia")
            speak(result)
        else:
            speak("please Repeat")

            
      

    

