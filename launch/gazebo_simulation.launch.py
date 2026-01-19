import os

from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    pkg_gazebo_ros = get_package_share_directory('gazebo_ros')

    # Gazebo 모델 경로 (mentorpia1 폴더의 부모!)
    gazebo_model_path = "/home/user/mentor/src/mentorpia1_simulator/gazebo_model"

    set_gazebo_model_path = SetEnvironmentVariable(
        name='GAZEBO_MODEL_PATH',
        value=gazebo_model_path
    )

    # Gazebo Classic 실행
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(pkg_gazebo_ros, 'launch', 'gazebo.launch.py')
        )
    )

    # mentorpia1 spawn (SDF 직접)
    spawn_mentorpia1 = Node(
        package='gazebo_ros',
        executable='spawn_entity.py',
        arguments=[
            '-entity', 'mentorpia1',
            '-file',
            '/home/user/mentor/src/mentorpia1_simulator/gazebo_model/mentorpia1/model.sdf',
            '-x', '0',
            '-y', '0',
            '-z', '0.2'
        ],
        output='screen'
    )


    return LaunchDescription([
        set_gazebo_model_path,
        gazebo,
        spawn_mentorpia1,
    ])
