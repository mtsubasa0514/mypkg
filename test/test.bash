#!/bin/bash -xv
# SPDX-FileCopyrightText: 2026 Tsubasa Matsumoto
# SPDX-License-Identifier: BSD-3-Clause

dir=~
[ "$1" != "" ] && dir="$1"

source /opt/ros/jazzy/setup.bash
cd $dir/ros2_ws
colcon build
source $dir/ros2_ws/install/setup.bash
timeout 10 ros2 launch mypkg talk_listen.launch.py > /tmp/mypkg.log

cat /tmp/mypkg.log |
grep 'Listen: 10'
