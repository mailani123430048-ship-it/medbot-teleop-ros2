from setuptools import find_packages, setup

package_name = 'medbot_teleop'

setup(
    name=package_name,
    version='1.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Tim Robotika Medis ITERA',
    maintainer_email='mahasiswa@student.itera.ac.id',
    description='Sistem cerdas teleoperasi robot asisten medis berbasis ROS2 Jazzy dengan input keyboard dan output turtlesim.',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'keyboard_publisher = medbot_teleop.keyboard_publisher:main',
            'turtle_controller = medbot_teleop.turtle_controller:main',
        ],
    },
)
