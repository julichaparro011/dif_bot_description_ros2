from launch import LaunchDescription
from launch.actions import ExecuteProcess


def generate_launch_description():

    spawn_robot = ExecuteProcess(
        cmd=[
            'ros2', 'run', 'ros_gz_sim', 'create',
            '-file', '/tmp/dif_bot_final.urdf',
            '-name', 'dif_bot',
            '-x', '0',
            '-y', '0',
            '-z', '0.15',
            '-allow_renaming', 'true'
        ],
        output='screen'
    )

    return LaunchDescription([
        spawn_robot
    ])
