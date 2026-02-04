#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from rclpy.parameter import Parameter
from example_interfaces.msg import String

class CameraDriverNode(Node):
    def __init__(self):
        super().__init__("camera_driver")

        # Parametreler
        self.declare_parameter("usb_device", "/dev/video0")
        self.declare_parameter("fps", 10)
        self.declare_parameter("simulation_mode", True)

        # Parametre değerlerini al
        self.usb_device_ = self.get_parameter("usb_device").value
        self.fps_ = self.get_parameter("fps").value
        self.simulation_mode_ = self.get_parameter("simulation_mode").value
        
        # Parametre değişikliklerini dinle
        self.add_on_set_parameters_callback(self.parameters_callback)

        # Publisher ve Timer
        self.publisher_ = self.create_publisher(String, "camera_info", 10)
        self.timer_period = 1.0
        self.timer_ = self.create_timer(self.timer_period,self.publish_camera_info)

    def publish_camera_info(self):
        msg = String()
        msg.data = f"Camera Info - USB Device: {self.usb_device_}, FPS: {self.fps_}, Simulation Mode: {self.simulation_mode_}"
        self.publisher_.publish(msg)

    def parameters_callback(self, params: list[Parameter]):
        for param in params:
            if param.name == "usb_device":
                self.usb_device_ = param.value
            elif param.name == "fps":
                self.fps_ = param.value
            elif param.name == "simulation_mode":
                self.simulation_mode_ = param.value


def main(args=None):
    rclpy.init(args=args)
    node = CameraDriverNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()