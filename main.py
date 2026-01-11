
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
import webbrowser
import os

class ShohraLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        # إضافة ويدجت الصورة
        img_path = os.path.join(os.path.dirname(__file__), "M.PNG")
        if os.path.exists(img_path):
            # Image: allow_stretch False يحافظ على النسبة؛ size_hint_y يمكن تغييره
            self.img = Image(source=img_path, size_hint_y=None, height=300, allow_stretch=False, keep_ratio=True)
            self.add_widget(self.img)
        else:
            # إذا لم توجد الصورة، يمكن إضافة زر أو رسالة بديلة (أو تجاهل)
            self.img = None

        # زر فتح الموقع
        btn_open = Button(text="افتح موقع الشهرة", size_hint_y=None, height=60)
        btn_open.bind(on_release=self.open_site)
        self.add_widget(btn_open)

    def open_site(self, *args):
        url = "https://sites.google.com/view/shohra?usp=sharing"
        webbrowser.open(url)

class ShohraApp(App):
    def build(self):
        self.title = "الشهرة"
        return ShohraLayout()

if __name__ == "__main__":
    ShohraApp().run()
