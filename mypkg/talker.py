#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 松本翼
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from person_msgs.msg import Person


class Talker():
    def __init__(self, node):
        self.pub = node.create_publisher(Person, "person", 10)
        self.n = 0
        node.create_timer(0.5, self.cb)

    def cb(self):
        msg = Person()
        msg.name = "上田隆一"
        msg.age = self.n
        self.pub.publish(msg)
        self.n += 1


def main():
    rclpy.init()
    node = Node("talker")
    talker = Talker(node)
    rclpy.spin(node)
