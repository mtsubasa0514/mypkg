#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 松本翼
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from person_msgs.msg import Person


def cb(msg):
    global node
    node.get_logger().info("Listen: %s" % msg)


def main():
    global node
    rclpy.init()
    node = Node("listener")
    pub = node.create_subscription(Person, "person", cb, 10)
    rclpy.spin(node)
