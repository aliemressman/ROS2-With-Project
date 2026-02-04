#!/usr/bin/env python3
import rclpy
from rclpy.node import Node

class MyCustomNode(Node): # MODIFIED NAME
    def __init__(self):
        super().__init__("node_name") # MODIFIED NAME


def main(args=None):
    rclpy.init(args=args)
    node = MyCustomNode() # MODIFIED NAME
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == "__main__":
    main()