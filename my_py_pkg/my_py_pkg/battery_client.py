#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from my_robot_interfaces.srv import SetLed

class BatteryNode(Node): 
    def __init__(self):
        super().__init__("battery_node") 

        self.battery_state_ = "full"
        self.counter_ = 0
        
        self.client_ = self.create_client(SetLed, "set_led")

        self.timer_ = self.create_timer(1.0, self.check_battery_status)
        
        self._service_ready_logged = False
        self.get_logger().info("Battery Node baslatildi. Simülasyon basliyor...")

    def check_battery_status(self):
        self.counter_ += 1
        self.get_logger().info(f"Saniye: {self.counter_} | Durum: {self.battery_state_}")

        if self.battery_state_ == "full" and self.counter_ == 4:
            self.battery_state_ = "empty"
            self.get_logger().warn("Batarya BOSALDI! LED yakiliyor...")
            self.call_set_led_service(3, True)   # 3 numaralı LED ON

        elif self.battery_state_ == "empty" and self.counter_ == 10:
            self.battery_state_ = "full"
            self.counter_ = 0
            self.get_logger().info("Batarya DOLDU. LED sonduruluyor...")
            self.call_set_led_service(3, False)  # 3 numaralı LED OFF

    def call_set_led_service(self, led_number, state):
        while not self.client_.wait_for_service(1.0):
            self.get_logger().warn("Servis bekleniyor...")

        if not self._service_ready_logged:
            self.get_logger().info("Servis bulundu: /set_led")
            self._service_ready_logged = True

        request = SetLed.Request()
        request.led_number = led_number
        request.state = state

        future = self.client_.call_async(request)
        future.add_done_callback(self.callback_set_led)

    def callback_set_led(self, future):
        try:
            response = future.result()
            if response.success:
                self.get_logger().info(f"Servis Yaniti: {response.message}")
            else:
                self.get_logger().error(f"Servis islemi basarisiz: {response.message}")
        except Exception as e:
            self.get_logger().error(f"Servis cagrisi sirasinda hata: {e}")

def main(args=None):
    rclpy.init(args=args)
    node = BatteryNode() 
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()
