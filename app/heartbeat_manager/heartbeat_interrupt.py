# app/heartbeat_manager/heartbeat_interrupt.py
import threading
import time

class HeartWithbeatInterrupt:
    def __init__(self) -> None:
        self.task_no = 1
        self.current_msg = "This is heartbeat!"
        self.msg_event = threading.Event()
        self.new_msg = None
        self.lock = threading.Lock()

    def update_message(self, msg: str) -> None:
        """Update message and trigger event."""
        with self.lock:
            self.new_msg = msg
            print(f"Update message: {msg}")
            self.msg_event.set()

    def main_loop(self) -> None:
        """Main loop function, handles task_no loop and message sending."""
        while True:
            # Check for new messages
            if self.msg_event.is_set():
                with self.lock:
                    self.current_msg = self.new_msg
                    self.new_msg = None
                    self.msg_event.clear()
            
            # Print the task_no and current_msg
            print(f"Task Number: {self.task_no}, Message: {self.current_msg}")

            # The task_no loop (1-255)
            self.task_no = (self.task_no % 255) + 1

            # Restore the default heartbeat message (if interrupted)
            if self.current_msg != "This is heartbeat!":
                self.current_msg = "This is heartbeat!"
            
            time.sleep(1)

    def start(self):
        """Start the main loop thread."""
        self.main_thread = threading.Thread(target=self.main_loop)
        self.main_thread.daemon = True
        self.main_thread.start()


if __name__ == "__main__":
    
    heartbeat_system = HeartWithbeatInterrupt()
    heartbeat_system.start()

    # Main thread continues to run, can receive external input.
    try:
        while True:
            user_input = input("Press new message (or press 'Enter' to continue heartbeat):")
            if user_input:
                heartbeat_system.update_message(user_input)
            time.sleep(1)
    except KeyboardInterrupt:
        print("Exiting...")