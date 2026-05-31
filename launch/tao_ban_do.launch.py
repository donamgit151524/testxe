import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    pkg_name = 'xetuhanh1'
    
    # Đường dẫn tới file thông số cấu hình SLAM của bạn
    slam_params_file = os.path.join(get_package_share_directory(pkg_name), 'config', 'mapper_params_online_async.yaml')
    
    # Gọi file chạy mặc định của gói slam_toolbox
    slam_toolbox = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([os.path.join(
            get_package_share_directory('slam_toolbox'), 'launch', 'online_async_launch.py'
        )]),
        launch_arguments={
            'use_sim_time': 'true',  # Đổi thành false nếu chạy trên robot thật
            'slam_params_file': slam_params_file
        }.items()
    )

    return LaunchDescription([
        slam_toolbox
    ])
