import vgamepad as vg
import time

gamepad = vg.VDS4Gamepad()

def va():
    gamepad.press_button(button=vg.DS4_BUTTONS.DS4_BUTTON_SQUARE)
    gamepad.update()
    time.sleep(0.001)
    gamepad.release_button(button=vg.DS4_BUTTONS.DS4_BUTTON_SQUARE)
    gamepad.update()
    
def vb():
    gamepad.press_button(button=vg.DS4_BUTTONS.DS4_BUTTON_CIRCLE)
    gamepad.update()
    time.sleep(0.001)
    gamepad.release_button(button=vg.DS4_BUTTONS.DS4_BUTTON_CIRCLE)
    gamepad.update()

def C(duration: float):
    gamepad.right_joystick_float(x_value_float=0, y_value_float=-1)
    gamepad.update()
    time.sleep(duration)
    gamepad.right_joystick_float(x_value_float=0, y_value_float=0)
    gamepad.update()

def D(duration: float):
    gamepad.right_joystick_float(x_value_float=1, y_value_float=-1)
    gamepad.update()
    time.sleep(duration)
    gamepad.right_joystick_float(x_value_float=0, y_value_float=0)
    gamepad.update()

def E(duration: float):
    gamepad.right_joystick_float(x_value_float=1, y_value_float=0)
    gamepad.update()
    time.sleep(duration)
    gamepad.right_joystick_float(x_value_float=0, y_value_float=0)
    gamepad.update()

def F(duration: float):
    gamepad.right_joystick_float(x_value_float=1, y_value_float=1)
    gamepad.update()
    time.sleep(duration)
    gamepad.right_joystick_float(x_value_float=0, y_value_float=0)
    gamepad.update()

def G(duration: float):
    gamepad.right_joystick_float(x_value_float=0, y_value_float=1)
    gamepad.update()
    time.sleep(duration)
    gamepad.right_joystick_float(x_value_float=0, y_value_float=0)
    gamepad.update()

def A(duration: float):
    gamepad.right_joystick_float(x_value_float=-1, y_value_float=1)
    gamepad.update()
    time.sleep(duration)
    gamepad.right_joystick_float(x_value_float=0, y_value_float=0)
    gamepad.update()

def B(duration: float):
    gamepad.right_joystick_float(x_value_float=-1, y_value_float=0)
    gamepad.update()
    time.sleep(duration)
    gamepad.right_joystick_float(x_value_float=0, y_value_float=0)
    gamepad.update()

def Dm(duration: float):
    gamepad.right_trigger_float(value_float=1)
    gamepad.update()
    time.sleep(0.001)
    gamepad.right_joystick_float(x_value_float=1, y_value_float=-1.0)
    gamepad.update()
    time.sleep(duration)
    gamepad.right_joystick_float(x_value_float=0, y_value_float=0)
    gamepad.update()
    time.sleep(0.001)
    gamepad.right_trigger_float(value_float=0)
    gamepad.update()

def Em(duration: float):
    gamepad.right_trigger_float(value_float=1)
    gamepad.update()
    time.sleep(0.001)
    gamepad.right_joystick_float(x_value_float=1, y_value_float=0)
    gamepad.update()
    time.sleep(duration)
    gamepad.right_joystick_float(x_value_float=0, y_value_float=0)
    gamepad.update()
    time.sleep(0.001)
    gamepad.right_trigger_float(value_float=0)
    gamepad.update()

def Gm(duration: float):
    gamepad.right_trigger_float(value_float=1)
    gamepad.update()
    time.sleep(0.001)
    gamepad.right_joystick_float(x_value_float=0, y_value_float=1)
    gamepad.update()
    time.sleep(duration)
    gamepad.right_joystick_float(x_value_float=0, y_value_float=0)
    gamepad.update()
    time.sleep(0.001)
    gamepad.right_trigger_float(value_float=0)
    gamepad.update()

def Am(duration: float):
    gamepad.right_trigger_float(value_float=1)
    gamepad.update()
    time.sleep(0.001)
    gamepad.right_joystick_float(x_value_float=-1, y_value_float=1)
    gamepad.update()
    time.sleep(duration)
    gamepad.right_joystick_float(x_value_float=0, y_value_float=0)
    gamepad.update()
    time.sleep(0.001)
    gamepad.right_trigger_float(value_float=0)
    gamepad.update()

def Bm(duration: float):
    gamepad.right_trigger_float(value_float=1)
    gamepad.update()
    time.sleep(0.001)
    gamepad.right_joystick_float(x_value_float=-1, y_value_float=0)
    gamepad.update()
    time.sleep(duration)
    gamepad.right_joystick_float(x_value_float=0, y_value_float=0)
    gamepad.update()
    time.sleep(0.001)
    gamepad.right_trigger_float(value_float=0)
    gamepad.update()
    
def Todestrieb():
    Quarter:float = 0.3243

def main():
    va()
    time.sleep(2)
    
if __name__ == '__main__':
    main()