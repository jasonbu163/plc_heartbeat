# app/heartbeat_manager/advance_heartbeat.py
import threading
import time
import queue

class AdvanceHeartbeatSystem:
    
    DEFAULT_MSG: str = "This is heartbeat!"

    def __init__(self) -> None:
        self.task_no = 1
        self.current_msg = self.DEFAULT_MSG
        self.msg_queue = queue.Queue()
        self.running = True

    def update_message(self, msg: str) -> None:
        """Update message to message queue."""
        print(f"Update message: {msg}")
        self.msg_queue.put(msg)

    def main_loop(self) -> None:
        """Main loop function."""
        while self.running:
            # Check for new messages (non-blocking)
            try:
                new_msg = self.msg_queue.get_nowait()
                self.current_msg = new_msg
            except queue.Empty:
                # No new messages, use the default message.
                self.current_msg = self.DEFAULT_MSG

            # Print the task_no and current_msg
            print(f"Task Number: {self.task_no}, Message: {self.current_msg}")

            # The task_no loop (1-255)
            self.task_no = (self.task_no % 255) + 1

            time.sleep(1)

    def stop(self):
        """Stop the main loop"""
        self.running = False

    def start(self):
        """Start the main loop"""
        self.thread = threading.Thread(target=self.main_loop)
        self.thread.daemon = True
        self.thread.start()


if __name__ == "__main__":

    heartbeat_system = AdvanceHeartbeatSystem()
    heartbeat_system.start()

    # Simulate external message sending
    time.sleep(2)
    heartbeat_system.update_message("This is a new message.")

    time.sleep(5)
    heartbeat_system.update_message("This is another new message.")

    # Let the program run for a while.
    time.sleep(10)
    heartbeat_system.stop()