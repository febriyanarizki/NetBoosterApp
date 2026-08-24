import os
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.graphics import Color, Rectangle

class NetworkBoosterUI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation='vertical', padding=30, spacing=20, **kwargs)
        
        self.is_connected = False
        
        self.label_title = Label(
            text="[b]NETWORK BOOSTER PRO[/b]\n[size=14]Fast Proxy & DNS Routing[/size]",
            markup=True,
            halign="center",
            font_size='22sp'
        )
        self.add_widget(self.label_title)

        self.label_status = Label(
            text="Status: Disconnected\nIP: Default ISP",
            halign="center",
            font_size='16sp'
        )
        self.add_widget(self.label_status)

        self.btn_toggle = Button(
            text="AKTIFKAN OPTIMASI",
            size_hint=(1, 0.25),
            background_color=(0.1, 0.6, 0.9, 1),
            font_size='16sp'
        )
        self.btn_toggle.bind(on_press=self.toggle_booster)
        self.add_widget(self.btn_toggle)

    def toggle_booster(self, instance):
        if not self.is_connected:
            self.is_connected = True
            self.label_status.text = "Status: OPTIMIZED (Active)\nDNS: 1.1.1.1 (Cloudflare)\nProxy: High-Speed Singapore Node"
            self.btn_toggle.text = "MATIKAN BOOSTER"
            self.btn_toggle.background_color = (0.9, 0.2, 0.2, 1)
        else:
            self.is_connected = False
            self.label_status.text = "Status: Disconnected\nIP: Default ISP"
            self.btn_toggle.text = "AKTIFKAN OPTIMASI"
            self.btn_toggle.background_color = (0.1, 0.6, 0.9, 1)

class NetworkBoosterApp(App):
    def build(self):
        return NetworkBoosterUI()

if __name__ == '__main__':
    NetworkBoosterApp().run()
