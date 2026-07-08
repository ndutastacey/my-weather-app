import sys
import requests
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt

class WeatherApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        
    def initUI(self):
        self.setWindowTitle('Weather App')
        self.setGeometry(300, 300, 400, 250)
        
        layout = QVBoxLayout()

        self.prompt_label = QLabel('Enter city name: ', self)
        layout.addWidget(self.prompt_label)

        self.city_input = QLineEdit(self)
        layout.addWidget(self.city_input)

        self.btn = QPushButton('Get Weather', self)
        self.btn.clicked.connect(self.run_weather_logic)
        layout.addWidget(self.btn)
        
        self.output_label1 = QLabel('', self)
        layout.addWidget(self.output_label1)
        
        self.output_label2 = QLabel('', self)
        layout.addWidget(self.output_label2)
        
        self.output_label3 = QLabel('', self)
        layout.addWidget(self.output_label3)
        
        self.setLayout(layout)

    def run_weather_logic(self):
        api_key = '764f88dd533c89949cddba587f6884b6'

        user_input = self.city_input.text()

        weather_data = requests.get(f'http://api.openweathermap.org/data/2.5/weather?q={user_input}&appid={api_key}')


        if weather_data.json()['cod'] == '404':
            self.output_label1.setText("City does not exist")
            self.output_label2.setText("")
            self.output_label3.setText("")

        else:
            self.output_label1.setText(str(weather_data.status_code))

            weather = weather_data.json()['weather'][0]['main']
            temperature = round(weather_data.json()['main']['temp']-273.15)

            self.output_label2.setText(f"The weather in {user_input} is {weather}")
            self.output_label3.setText(f"The temperature in {user_input} is {temperature} degrees celsius")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = WeatherApp()
    window.show()
    sys.exit(app.exec_())

