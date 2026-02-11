import my_oled
import time

state = 0


while True:
  print(state)
    #pass
    time.sleep(1)
    state = state + 1
  if state > 4:
    state = 0
  if state == 0:
    my_oled.print_text("test",0,0)
  if state == 1:
    my_oled.print_text("something else",114,64)
  if state == 2:
    oled.fill(0)
    my_oled.oled.line(0,0,10,10,1)
    oled.show()
  if state == 3:
    oled.fill(0)
    my_oled.graphics.fill_rect(0,0,10,10,1)
    oled.show()
    
  
  
  
