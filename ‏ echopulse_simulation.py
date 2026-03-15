import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

NORMAL_LEVEL = 50
WARNING_LEVEL = 70
FLOOD_LEVEL = 90


class EchoPulseApp(App):

    def build(self):

        self.layout = BoxLayout(orientation='vertical')

        self.title = Label(text="EchoPulse Flood Monitoring System")
        self.layout.add_widget(self.title)

        self.result = Label(text="Press Start Monitoring")
        self.layout.add_widget(self.result)

        start_button = Button(text="Start Monitoring")
        start_button.bind(on_press=self.monitor)

        self.layout.add_widget(start_button)

        return self.layout


    def monitor(self, instance):

        level = random.randint(30,100)

        text = f"Water Level: {level}\n"

        if level < WARNING_LEVEL:
            text += "Status: Normal"

        elif level < FLOOD_LEVEL:
            text += "Status: Warning\n"
            text += "Radar Activated"

        else:
            text += "Status: FLOOD DETECTED\n"
            text += "Radar Activated\n"

            ph = round(random.uniform(6,8),2)
            turb = random.randint(1,10)
            temp = random.randint(15,30)

            text += f"pH: {ph}\n"
            text += f"Turbidity: {turb}\n"
            text += f"Temperature: {temp}"

        self.result.text = text


EchoPulseApp().run()
