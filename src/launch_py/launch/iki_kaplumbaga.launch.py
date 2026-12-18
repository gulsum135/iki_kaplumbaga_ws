import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.parameter_descriptions import ParameterValue
from launch_ros.actions import Node


def generate_launch_description():
    hiz1_arg = DeclareLaunchArgument(
        'hiz1',
        default_value='1.0',
        description='Birinci kaplumbağanın doğrusal hızı'
    )

    hiz2_arg = DeclareLaunchArgument(
        'hiz2',
        default_value='1.5',
        description='İkinci kaplumbağanın doğrusal hızı'
    )

    config_file = os.path.join(
        get_package_share_directory('launch_py'),
        'config',
        'kaplumbaga_params.yaml'
    )

    kaplumbaga1 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt1',
        name='sim',
        output='screen'
    )

    kaplumbaga2 = Node(
        package='turtlesim',
        executable='turtlesim_node',
        namespace='kt2',
        name='sim',
        output='screen'
    )

    hareket1 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt1',
        name='daire_param',
        parameters=[
            config_file,
            {'speed': ParameterValue(LaunchConfiguration('hiz1'), value_type=float)}
        ],
        output='screen'
    )

    hareket2 = Node(
        package='launch_py',
        executable='daire_param',
        namespace='kt2',
        name='daire_param',
        parameters=[
            config_file,
            {'speed': ParameterValue(LaunchConfiguration('hiz2'), value_type=float)}
        ],
        output='screen'
    )

    return LaunchDescription([
        hiz1_arg,
        hiz2_arg,
        kaplumbaga1,
        kaplumbaga2,
        hareket1,
        hareket2
    ])
