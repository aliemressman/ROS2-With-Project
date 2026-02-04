from setuptools import find_packages, setup

package_name = 'my_py_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='aliemresisman',
    maintainer_email='aliemresisman@todo.todo',
    description='TODO: Package description',
    license='TODO: License declaration',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
            "py_node = my_py_pkg.my_first_node:main", # ros ile kullanabilmemiz icin olusturdugunmuz executable adımız.
            "robot_news_station = my_py_pkg.robot_news_station:main", # NEW ENTRY POINT
            "smartphone = my_py_pkg.smartphone:main", # NEW ENTRY POINT
            "number_publisher = my_py_pkg.activity02_publisher:main", 
            "number_subscriber = my_py_pkg.activity02_subscriber:main",
            "add_two_ints_server = my_py_pkg.add_two_ints_server:main",
            "add_two_ints_client_no_oop = my_py_pkg.add_two_ints_client_no_oop:main",
            "add_two_ints_client = my_py_pkg.add_two_ints_client:main",
            "hw_status_publisher = my_py_pkg.hardware_status_publisher:main",
            "led_panel_server = my_py_pkg.led_panel_server:main",
            "battery_client = my_py_pkg.battery_client:main",
            "camera_driver = my_py_pkg.camera_driver:main",
        ],
    },
)
