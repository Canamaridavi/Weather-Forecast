import requests, customtkinter, math, os
from dotenv import load_dotenv
class Weather:
    def __init__(self):
        self.app = customtkinter.CTk()
        self.app.title('Weather Forecast')
        self.app.geometry('400x300')
        customtkinter.set_appearance_mode('dark')
        self.app.resizable(False, False)
        self.emojis = {
                    'clear sky': '☀️',
                    'few clouds': '🌤️',
                    'broken clouds': '⛅',
                    'rain': '🌧️',
                    'thunderstorm': '⛈️',
                    'light rain': '🌦️',
                    'scattered clouds': '🌥️',
                    'snow': '❄️'
                }
        self.ConfigDotenv()
        self.interface()
    def ConfigDotenv(self):
        load_dotenv()

    def interface(self):
        self.entry = customtkinter.CTkEntry(
            master=self.app,
            placeholder_text='',
            width=200,
        )
        self.entry.pack(pady=5, padx=5)
        button = customtkinter.CTkButton(master=self.app, text='Search', command=self.get_weather)
        button.pack(pady=5, padx=5)
        self.label = customtkinter.CTkLabel(
            master=self.app,
            text='',
            font=('Arial', 25, 'bold'),
            height=200,
            width=500,
            fg_color='dark gray',
            text_color='black'
        )
        self.label.pack(padx=10, pady=10)
    def get_weather(self):
        try:
            city = self.entry.get()
            url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={os.environ.get('API_key')}"
            response = requests.get(url).json()

            temp = response ['main']['temp']
            temp = math.floor(temp - 273.15)
        
            feels_like = response ['main']['feels_like']
            feels_like = math.floor(feels_like - 273.15)
        
            humidity = response ['main']['humidity']
        
            description = response ['weather'][0]['description']
            if temp < 15:
                self.label.configure(fg_color='light blue')
            elif temp <26:
                self.label.configure(fg_color='green')
            else:
                self.label.configure(fg_color='dark orange')

            emoji = self.emojis.get(description, '🌡️')
            self.label.configure(text=f'{city}.\n{temp}°/{feels_like}°\n{description}{emoji}\nUmidity: {humidity}%')
        except Exception as e:
            print(e)
            self.label.configure(text="City not found", fg_color='dark gray')

parar = Weather()
parar.app.mainloop()