from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
	return LaunchDescription([
		node(
			package='demo_nodes_py',
			executable='listener'
			)
		])
