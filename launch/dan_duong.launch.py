import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    pkg_name = 'xetuhanh1'
    
    use_sim_time = LaunchConfiguration('use_sim_time', default='true')
    map_dir = LaunchConfiguration('map', default=os.path.join(get_package_share_directory(pkg_name), 'luu_file', 'ban_do_cua_toi.yaml'))
    nav2_param_path = os.path.join(get_package_share_directory(pkg_name), 'config', 'tham_so_nav2.yaml')

    nav2_bringup_dir = get_package_share_directory('nav2_bringup')
    
    nav2_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(os.path.join(nav2_bringup_dir, 'launch', 'bringup_launch.py')),
        launch_arguments={
            'use_sim_time': use_sim_time,
            'map': map_dir,
            'params_file': nav2_param_path
        }.items()
    )

    return LaunchDescription([
        nav2_launch
    ])
