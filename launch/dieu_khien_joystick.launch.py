import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    pkg_name = 'xetuhanh1'
    
    joy_params = os.path.join(get_package_share_directory(pkg_name), 'config', 'dieu_khien_joystick.yaml')

    # Node giao tiếp trực tiếp với phần cứng tay cầm
    joy_node = Node(
        package='joy',
        executable='joy_node',
        parameters=[joy_params]
    )

    # Node biên dịch tín hiệu nút bấm thành lệnh vận tốc
    teleop_node = Node(
        package='teleop_twist_joy',
        executable='teleop_node',
        name='teleop_node',
        parameters=[joy_params],
        remappings=[('/cmd_vel', '/cmd_vel_joy')] # Chuyển output vào kênh joystick của twist_mux
    )

    return LaunchDescription([
        joy_node,
        teleop_node
    ])
