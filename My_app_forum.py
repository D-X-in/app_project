import certifi
import os
os.environ['SSL_CRET_FILE'] = certifi.where()
from Global import appData
from kivymd.uix.textfield import MDTextField
from kivy.uix.textinput import TextInput
from kivy.app import App
from kivy.core.window import Window
from kivy.utils import platform
from kivy.lang import Builder
from kivymd.app import MDApp
from kivy.uix.screenmanager import ScreenManager
from kivy.uix.screenmanager import Screen
from cate import cate
from mandel_layouts import ListItem
appData.last_screens = []

if platform in ('win', 'macosx'):
    Window.size = (414, 736)
    
class MyApp(MDApp):
    ### The app starts with a single screen. The screen defination is loaded from the KV file
     def build(self):
        self.title = 'cate'
            ### load KV files individually
        Builder.load_file('cate.kv')
            ### Create screen instances and add them to the screen manager
            ### With the screen manager, we can change the screens in the app
        screenmanager = ScreenManager()
        screenmanager.add_widget(cate(name='cate'))
        
        appData.screenmanager = screenmanager

        return screenmanager

### appData is a global name defined in Global.py
### Now appData.app refers to the app
### We can add anything to appData and get them back in different py files
appData.topic = 'cate'
appData.app = MyApp()
appData.app.run()