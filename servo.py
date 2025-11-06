import pigpio
import time

# Define the GPIO pin connected to the servo's signal wire
SERVO_PIN = 18  # Example: GPIO 18

# Define the pulse width range for your specific servo
# These values often correspond to the min, mid, and max angles (e.g., 0, 90, 180 degrees)
MIN_PULSE_WIDTH = 1000  # Microseconds for minimum angle (e.g., 0 degrees)
MID_PULSE_WIDTH = 1500  # Microseconds for middle angle (e.g., 90 degrees)
MAX_PULSE_WIDTH = 2000  # Microseconds for maximum angle (e.g., 180 degrees)

# Initialize pigpio
pi = pigpio.pi()

if not pi.connected:
    print("pigpio daemon not running. Please start it with 'sudo pigpiod'")
    exit()

try:
    # Set the servo to the middle position
    print(f"Moving servo on GPIO {SERVO_PIN} to middle position...")
    pi.set_servo_pulsewidth(SERVO_PIN, MID_PULSE_WIDTH)
    time.sleep(2)

    # Move to the minimum position
    print(f"Moving servo on GPIO {SERVO_PIN} to minimum position...")
    pi.set_servo_pulsewidth(SERVO_PIN, MIN_PULSE_WIDTH)
    time.sleep(2)

    # Move to the maximum position
    print(f"Moving servo on GPIO {SERVO_PIN} to maximum position...")
    pi.set_servo_pulsewidth(SERVO_PIN, MAX_PULSE_WIDTH)
    time.sleep(2)

    # Return to the middle position
    print(f"Moving servo on GPIO {SERVO_PIN} to middle position...")
    pi.set_servo_pulsewidth(SERVO_PIN, MID_PULSE_WIDTH)
    time.sleep(2)

except KeyboardInterrupt:
    print("Program interrupted by user.")

finally:
    # Stop the servo pulses (important to release the servo)
    print(f"Stopping servo pulses on GPIO {SERVO_PIN}...")
    pi.set_servo_pulsewidth(SERVO_PIN, 0)
    # Disconnect from pigpio daemon
    pi.stop()
    print("pigpio connection closed.")