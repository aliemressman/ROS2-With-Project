#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from example_interfaces.msg import Int64
from example_interfaces.srv import SetBool

class NumberSubscriberNode(Node): # MODIFIED NAME
    def __init__(self):
        super().__init__("number_counter") # MODIFIED NAME

        self.counter_ = 0

        self.subscriptions_ = self.create_subscription(Int64,"number",self.listener_callback,10)
        self.number_count_publisher_ = self.create_publisher(Int64,"number_count",10)
        self.reset_counter_service_ = self.create_service(SetBool, "reset_counter", self.callback_reset_counter) # 
        
        self.get_logger().info("Number Subscriber and Publisher Node has been started.")

    # Subscribe function
    def listener_callback(self, msg: Int64):
        self.counter_ += msg.data
        new_msg = Int64()
        new_msg.data = self.counter_
        self.number_count_publisher_.publish(new_msg)
        
    # Service function
    def callback_reset_counter(self, request: SetBool.Request, response: SetBool.Response):
        if request.data == True:
            self.counter_ = 0
            response.success = True
            response.message = "Counter has been reset."
        else:
            response.success = False
            response.message = "Counter was not reset."
        return response

def main(args=None):
    rclpy.init(args=args)
    node = NumberSubscriberNode() # MODIFIED NAME
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()