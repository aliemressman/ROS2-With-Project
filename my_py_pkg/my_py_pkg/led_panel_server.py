#!/usr/bin/env python3
import rclpy
from rclpy.node import Node

from my_robot_interfaces.msg import LedPanelState
from my_robot_interfaces.srv import SetLed


class LedPanelNode(Node):
    def __init__(self):
        super().__init__("led_panel_node")

        # 3 LED'li panel: 0=OFF, 1=ON (bool da tutabilirdik)
        self.leds_state = [0, 0, 0]

        # Step 1: publisher
        self.pub_ = self.create_publisher(LedPanelState, "led_panel_state", 10)
        self.timer_ = self.create_timer(1.0, self.publish_state)

        # Step 2: service server
        self.srv_ = self.create_service(SetLed, "set_led", self.set_led_callback)

        self.get_logger().info("LED Panel Node started (publisher + service server).")

    def publish_state(self):
        msg = LedPanelState()
        msg.led_states = self.leds_state
        self.pub_.publish(msg)

    def set_led_callback(self, request: SetLed.Request, response: SetLed.Response):
        led_index = request.led_number - 1  # activity'lerde genelde 1-based

        if led_index < 0 or led_index >= len(self.leds_state):
            response.success = False
            response.message = f"Invalid led_number={request.led_number}. Must be 1..{len(self.leds_state)}"
            self.get_logger().warn(response.message)
            return response

        self.leds_state[led_index] = 1 if request.state else 0

        response.success = True
        response.message = f"LED {request.led_number} set to {'ON' if request.state else 'OFF'}"
        self.get_logger().info(response.message)
        return response


def main(args=None):
    rclpy.init(args=args)
    node = LedPanelNode()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == "__main__":
    main()
