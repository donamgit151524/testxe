import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    pkg_name = 'xetuhanh1'

    # 1. Gọi file công bố trạng thái robot (RSP)
    rsp = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([os.path.join(
            get_package_share_directory(pkg_name),'launch','cong_bo_trang_thai_robot.launch.py'
        )]), launch_arguments={'use_sim_time': 'false'}.items()
    )

    # 2. Khởi động bộ trộn Twist Mux
    twist_mux_params = os.path.join(get_package_share_directory(pkg_name), 'config', 'bo_tron_twist.yaml')
    twist_mux = Node(
        package="twist_mux",
        executable="twist_mux",
        parameters=[twist_mux_params, {'use_sim_time': False}],
        remappings=[('/cmd_vel_out','/diff_cont/cmd_vel_unstamped')]
    )

    # 3. Khởi động Controller Manager (giao tiếp với Arduino)
    controller_params_file = os.path.join(get_package_share_directory(pkg_name), 'config', 'bo_dieu_khien.yaml')
    controller_manager = Node(
        package="controller_manager",
        executable="ros2_control_node",
        parameters=[{'robot_description': ''}, controller_params_file]
    )

    # 4. Spawner cho các controllers
    delayed_controller_manager = TimerAction(period=3.0, actions=[controller_manager])

    diff_drive_spawner = Node(
        package="controller_manager",
        executable="spawner.py",
        arguments=["diff_cont"],
    )
    delayed_diff_drive_spawner = TimerAction(period=5.0, actions=[diff_drive_spawner])

    joint_broad_spawner = Node(
        package="controller_manager",
        executable="spawner.py",
        arguments=["joint_broad"],
    )
    delayed_joint_broad_spawner = TimerAction(period=5.0, actions=[joint_broad_spawner])

    return LaunchDescription([
        rsp,
        twist_mux,
        delayed_controller_manager,
        delayed_diff_drive_spawner,
        delayed_joint_broad_spawner
    ])
