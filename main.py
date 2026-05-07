"""
RFID Access Control System
Main execution module for handling RFID reading, OLED display, 
servo control, logging, and runtime card registration.
"""

from mfrc522 import MFRC522
from machine import Pin, PWM, I2C
import utime
import os

# Import local modules
import config
import access_log
import user_manager

# ==========================================
# Hardware Initialization
# ==========================================

# I2C and OLED
try:
    i2c = I2C(0, scl=Pin(config.OLED_SCL), sda=Pin(config.OLED_SDA), freq=config.I2C_FREQ)
    import ssd1306
    oled = ssd1306.SSD1306_I2C(128, 64, i2c, addr=config.OLED_ADDR)
    oled_connected = True
    oled_is_on = True
except Exception as e:
    print("OLED Init Error:", e)
    oled_connected = False
    oled_is_on = False

# RFID Reader
try:
    reader = MFRC522(
        sck=config.RFID_SCK,
        mosi=config.RFID_MOSI,
        miso=config.RFID_MISO,
        rst=config.RFID_RST,
        cs=config.RFID_CS
    )
except Exception as e:
    print("RFID Init Error:", e)

# LEDs
red_led   = Pin(config.RED_LED_PIN, Pin.OUT)
green_led = Pin(config.GREEN_LED_PIN, Pin.OUT)
blue_led  = Pin(config.BLUE_LED_PIN, Pin.OUT)

# Buzzer using PWM for tones
buzzer = PWM(Pin(config.BUZZER_PIN))
buzzer.duty_u16(0)

# Servo
servo = PWM(Pin(config.SERVO_PIN))
servo.freq(50)

# ==========================================
# Helper Functions
# ==========================================

def oled_wake():
    """Wakes up the OLED if it was sleeping."""
    global oled_is_on
    if oled_connected and not oled_is_on:
        oled.poweron()
        oled_is_on = True

def oled_sleep():
    """Puts the OLED to sleep to save power."""
    global oled_is_on
    if oled_connected and oled_is_on:
        oled.fill(0)
        oled.show()
        oled.poweroff()
        oled_is_on = False

def oled_show(line1="", line2="", line3="", line4=""):
    """Displays up to 4 lines of text on the OLED screen."""
    if not oled_connected:
        return
    oled_wake()
    try:
        oled.fill(0)
        oled.text(line1, 0, 0)
        oled.text(line2, 0, 16)
        oled.text(line3, 0, 32)
        oled.text(line4, 0, 48)
        oled.show()
    except Exception as e:
        print("OLED Update Error:", e)

def servo_angle(angle):
    """Sets the servo to a specific angle (0-180)."""
    angle = max(0, min(180, angle))
    min_duty = 1638
    max_duty = 8192
    duty = int(min_duty + (angle / 180) * (max_duty - min_duty))
    servo.duty_u16(duty)

def lock_door():
    """Locks the door by rotating servo to locked angle."""
    servo_angle(config.SERVO_LOCKED_ANGLE)

def unlock_door():
    """Unlocks the door by rotating servo to unlocked angle."""
    servo_angle(config.SERVO_UNLOCKED_ANGLE)

def play_tone(freq, duration_ms):
    """Plays a tone on the buzzer."""
    if freq > 0:
        buzzer.freq(freq)
        buzzer.duty_u16(32768)  # 50% duty cycle
    else:
        buzzer.duty_u16(0)
    utime.sleep_ms(duration_ms)
    buzzer.duty_u16(0)

def beep_success():
    """Plays a happy success chime."""
    play_tone(1000, 100)
    play_tone(2000, 150)

def beep_error():
    """Plays a harsh error buzz."""
    for _ in range(3):
        play_tone(300, 200)
        utime.sleep_ms(100)

def beep_startup():
    """Plays a startup melody."""
    play_tone(800, 100)
    play_tone(1200, 100)
    play_tone(1600, 200)
    
def beep_admin():
    """Plays a special tone for admin mode."""
    play_tone(1500, 100)
    play_tone(1000, 100)
    play_tone(1500, 100)

def leds_off():
    """Turns off all RGB LEDs."""
    red_led.off()
    green_led.off()
    blue_led.off()

def led_state(r, g, b):
    """Sets the RGB LED state."""
    red_led.value(r)
    green_led.value(g)
    blue_led.value(b)

def read_card():
    """
    Attempts to detect and read an RFID card.
    
    Returns:
        tuple: (uid as list, user_name from card data as str) or (None, None)
    """
    try:
        stat, _ = reader.request(reader.REQIDL)
        if stat == reader.OK:
            stat, uid = reader.SelectTagSN()
            if stat == reader.OK:
                uid = list(uid)
                if reader.auth(reader.AUTHENT1A, config.BLOCK_ADDR, config.DEFAULT_KEY, uid) == reader.OK:
                    stat, data = reader.read(config.BLOCK_ADDR)
                    if stat == reader.OK:
                        text = ''.join(chr(i) for i in data if 32 <= i <= 126).strip()
                        reader.stop_crypto1()
                        return uid, text
                else:
                    # Authentication failed, still return UID but no name
                    return uid, ""
    except Exception as e:
        print("RFID Read Error:", e)
    return None, None

def admin_mode():
    """
    Enters Admin Mode to register a new card.
    Waits up to 10 seconds for a new card.
    """
    print("--- ADMIN MODE ACTIVE ---")
    oled_show("ADMIN MODE", "Scan new card", "to register...", "Timeout: 10s")
    led_state(1, 0, 1)  # Purple/Magenta for Admin Mode
    beep_admin()
    
    start_time = utime.ticks_ms()
    last_uid = None
    
    while utime.ticks_diff(utime.ticks_ms(), start_time) < 10000:
        reader.init()
        uid, name = read_card()
        
        if uid is not None and uid != config.ADMIN_CARD_UID:
            if uid != last_uid:
                last_uid = uid
                uid_str = "-".join([str(x) for x in uid])
                if not name:
                    name = f"User_{uid_str[-5:]}"
                
                print(f"Registering Card: {uid_str}")
                success = user_manager.add_user(uid, name)
                
                if success:
                    oled_show("SUCCESS!", "Card Registered:", name[:16], "")
                    beep_success()
                    led_state(0, 1, 0)
                else:
                    oled_show("NOTICE", "Card Already", "Registered!", "")
                    beep_error()
                    led_state(1, 0, 0)
                
                utime.sleep(2)
                return
        utime.sleep_ms(100)
    
    # Timeout
    print("Admin mode timeout.")
    oled_show("ADMIN MODE", "Timeout.", "No card added.", "")
    beep_error()
    utime.sleep(2)

# ==========================================
# Main Execution
# ==========================================

def main():
    print("=== RFID ACCESS CONTROL ===")
    print("System starting...")
    
    access_log.init_log()
    
    leds_off()
    buzzer.duty_u16(0)
    lock_door()
    
    oled_show("RFID SYSTEM", "Starting...", "", "")
    utime.sleep(1)
    
    beep_startup()
    
    total_scans = access_log.get_total_scans()
    
    last_uid = None
    last_scan_time = 0
    last_activity_time = utime.ticks_ms()
    
    try:
        while True:
            reader.init()
            
            # Power Management
            current_time = utime.ticks_ms()
            if utime.ticks_diff(current_time, last_activity_time) > config.OLED_TIMEOUT_MS:
                oled_sleep()
                leds_off()
            else:
                if oled_is_on:
                    # Only update display if it's on to avoid flickering
                    led_state(0, 0, 1)  # Blue scanning
                    oled_show("Scan Card...", "Locked", f"Scans: {total_scans}", "")
            
            uid, name = read_card()
            
            if uid is None:
                # Clear last_uid if no card is present and cooldown has passed
                if last_uid is not None and utime.ticks_diff(current_time, last_scan_time) > config.COOLDOWN_TIME_MS:
                    last_uid = None
                utime.sleep_ms(200)
                continue
                
            # Activity detected, wake up displays
            last_activity_time = current_time
            oled_wake()
            
            if uid == last_uid and utime.ticks_diff(current_time, last_scan_time) < config.COOLDOWN_TIME_MS:
                utime.sleep_ms(200)
                continue
                
            # New scan
            last_uid = uid
            last_scan_time = current_time
            total_scans += 1
            
            uid_str = "-".join([str(x) for x in uid])
            print(f"\nCard Detected: UID={uid_str}, Name={name}")
            
            # Check for Admin Card
            if uid == config.ADMIN_CARD_UID:
                admin_mode()
                last_activity_time = utime.ticks_ms()
                continue
            
            oled_show("Card Detected!", "", "Reading...", "")
            utime.sleep_ms(300)
            
            authorized, user_name = user_manager.is_authorized(uid)
            
            if authorized:
                display_name = name if name else user_name
                print("ACCESS GRANTED:", display_name)
                access_log.log_event(uid, display_name, "GRANTED")
                
                led_state(0, 1, 0)  # Green
                beep_success()
                
                oled_show("ACCESS GRANTED", f"Hello {display_name[:12]}", "", "Door Unlocked")
                
                unlock_door()
                utime.sleep(config.DOOR_OPEN_TIME_SEC)
                
                lock_door()
                leds_off()
                
                oled_show("Door Locked", "", "", "")
                utime.sleep(1)
                
            else:
                print("ACCESS DENIED")
                access_log.log_event(uid, name, "DENIED")
                
                led_state(1, 0, 0)  # Red
                beep_error()
                
                oled_show("ACCESS DENIED", "Unauthorized", "", "Card: " + uid_str[:12])
                
                utime.sleep(2)
                leds_off()
                
            # Reset activity timer after action
            last_activity_time = utime.ticks_ms()
                
    except KeyboardInterrupt:
        print("\nSystem stopped by user")
        buzzer.duty_u16(0)
        leds_off()
        lock_door()
        servo.duty_u16(0)
        oled_wake()
        oled_show("SYSTEM OFF", "", "", "")
    except Exception as e:
        print(f"\nFatal Error: {e}")
        buzzer.duty_u16(0)
        leds_off()
        lock_door()

if __name__ == "__main__":
    main()