from kivy.uix.screenmanager import Screen

'''
To access the global values, you can simply import appData from Global.
- add or replace a global value: appData.abc = 123
- get an existing global value: v = appData.abc
'''
from Global import appData
import certifi
import os
os.environ['SSL_CERT_FILE'] = certifi.where()

from kivymd.app import MDApp
from kivy.uix.screenmanager import Screen, ScreenManager
from kivy.lang import Builder
from mandel_layouts import ListItem

class forum(Screen):
    def set_name(self):
        appData.myname = self.ids.txt_name.text.strip()

class Boxlayout(Screen):
    def clickme(self):
        print('Oh, you click me!')



      