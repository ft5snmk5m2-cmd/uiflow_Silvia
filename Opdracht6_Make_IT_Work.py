import os, sys, io
import M5
from M5 import *
import m5ui
import lvgl as lv
from hardware import Rotary



page0 = None
page1 = None
label0 = None
label1 = None
rotary = None


pageNr = None


def setup():
  global page0, page1, label0, label1, rotary, pageNr

  M5.begin()
  Widgets.setRotation(0)
  m5ui.init()
  page0 = m5ui.M5Page(bg_c=0xffffff)
  page1 = m5ui.M5Page(bg_c=0xffffff)
  label0 = m5ui.M5Label("Hanze", x=42, y=92, text_c=0x000000, bg_c=0xffffff, bg_opa=0, font=lv.font_montserrat_48, parent=page0)
  label1 = m5ui.M5Label("EKSIT", x=50, y=92, text_c=0x000000, bg_c=0xffffff, bg_opa=0, font=lv.font_montserrat_48, parent=page1)
  # images aangepast naar 240px en <100kb, maar werkte niet, dus voor de vorm geswitched naar labels.
  #label0 is de tekst Hanze en label1 is de tekst EKSIT.
  
  #Je ziet eerst pagina 0, ofwel "Hanze".
  pageNr = 0
  page0.screen_load()
  rotary = Rotary()

#om en om krijg je pagina 0 of 1 te zien, met bijbehorend label, wanneer je aan de knop draait.
def loop():
  global page0, page1, label0, label1, rotary, pageNr
  M5.update()
  if (rotary.get_rotary_value()) != 0:#als er elke keer aan de draaiknop gedraaid wordt krijgt dit een paginanummer (0 of 1).
     rotary.reset_rotary_value()       
     if pageNr == 0: #als het paginanummer geljk aan 0 is, dan krijg je pagina 1 te zien, ofwel label 1 "EKSIT".
        pageNr = 1
        page1.screen_load()
     else:           #als het paginanummer niet gelijk aan 0 is, dan krijg je pagina 0 te zien, ofwel label 0 "Hanze".
        pageNr = 0
        page0.screen_load()


if __name__ == '__main__':
  try:
    setup()
    while True:
      loop()
  except (Exception, KeyboardInterrupt) as e:
    try:
      m5ui.deinit()
      from utility import print_error_msg
      print_error_msg(e)
    except ImportError:
      print("please update to latest firmware")
