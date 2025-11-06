import pigpio
import time

# Define the GPIO pin connected to the ESC signal wire
ESC_GPIO_PIN = 17  # Change this to your chosen GPIO pin

# Define the pulse width values for min, max, and stop (in microseconds)
# These values can vary slightly depending on your specific ESC,
# but 1000us (min), 2000us (max), and 1500us (mid/stop) are common.
MIN_PULSE_WIDTH = 1000
MAX_PULSE_WIDTH = 2000
STOP_PULSE_WIDTH = 0  # 0 stops servo pulses

def arm_esc(pi_instance, esc_pin, min_pulse, max_pulse):
    """Arms the ESC by sending max and then min throttle signals."""
    print("Arming ESC...")
    pi_instance.set_servo_pulsewidth(esc_pin, max_pulse)
    time.sleep(2)  # Wait for ESC to recognize max throttle
    pi_instance.set_servo_pulsewidth(esc_pin, min_pulse)
    time.sleep(1)  # Wait for ESC to recognize min throttle
    print("ESC armed.")

def set_throttle(pi_instance, esc_pin, pulse_width):
    """Sets the throttle of the ESC."""
    if MIN_PULSE_WIDTH <= pulse_width <= MAX_PULSE_WIDTH:
        pi_instance.set_servo_pulsewidth(esc_pin, pulse_width)
    else:
        print(f"Warning: Pulse width {pulse_width} is out of range ({MIN_PULSE_WIDTH}-{MAX_PULSE_WIDTH}).")

def stop_esc(pi_instance, esc_pin):
    """Stops the ESC by sending a 0 pulse width."""
    pi_instance.set_servo_pulsewidth(esc_pin, STOP_PULSE_WIDTH)
    print("ESC stopped.")

if __name__ == "__main__":
    pi = None
    try:
        # Connect to the pigpio daemon
        pi = pigpio.pi()
        if not pi.connected:
            raise RuntimeError("Failed to connect to pigpio daemon.")

        # Arm the ESC
        arm_esc(pi, ESC_GPIO_PIN, MIN_PULSE_WIDTH, MAX_PULSE_WIDTH)

        # Example: gradually increase and decrease throttle
        print("Increasing throttle...")
        for pulse in range(MIN_PULSE_WIDTH + 100, MAX_PULSE_WIDTH, 50):
            set_throttle(pi, ESC_GPIO_PIN, pulse)
            time.sleep(0.1)

        print("Decreasing throttle...")
        for pulse in range(MAX_PULSE_WIDTH, MIN_PULSE_WIDTH, -50):
            set_throttle(pi, ESC_GPIO_PIN, pulse)
            time.sleep(0.1)

        # Stop the motor (optional, depending on your application)
        set_throttle(pi, ESC_GPIO_PIN, MIN_PULSE_WIDTH)
        time.sleep(1)

    except RuntimeError as e:
        print(f"Error: {e}")
    except KeyboardInterrupt:
        print("Program interrupted by user.")
    finally:
        if pi is not None:
            stop_esc(pi, ESC_GPIO_PIN)
            pi.stop()  # Disconnect from pigpio daemon
            print("Disconnected from pigpio.")