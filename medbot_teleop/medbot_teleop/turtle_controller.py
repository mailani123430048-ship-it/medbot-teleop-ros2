import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist


class TurtleController(Node):
    """Subscriber /medbot_cmd yang menerjemahkan perintah menjadi gerak turtlesim."""

    SPEED_PROFILES = {
        'PRECISION': {'linear': 0.8, 'angular': 0.8},
        'NORMAL': {'linear': 2.0, 'angular': 1.8},
    }

    def __init__(self):
        super().__init__('turtle_controller')
        self.mode = 'NORMAL'

        self.subscription = self.create_subscription(
            String,
            '/medbot_cmd',
            self.command_callback,
            10,
        )
        self.cmd_vel_publisher = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10,
        )

        self.get_logger().info(
            'Node turtle_controller aktif. Menunggu perintah di /medbot_cmd (Mode: NORMAL)...'
        )

    def command_callback(self, msg: String):
        cmd = msg.data.strip().upper()
        twist = Twist()

        if cmd == 'MODE_PRECISION':
            self.mode = 'PRECISION'
            self.get_logger().info(
                'Mode diubah ke PRECISION (linear=0.8, angular=0.8) - Area Steril/Presisi'
            )
            return

        if cmd == 'MODE_NORMAL':
            self.mode = 'NORMAL'
            self.get_logger().info(
                'Mode diubah ke NORMAL (linear=2.0, angular=1.8) - Transportasi Standar'
            )
            return

        speed = self.SPEED_PROFILES[self.mode]

        if cmd == 'FORWARD':
            twist.linear.x = speed['linear']
        elif cmd == 'BACKWARD':
            twist.linear.x = -speed['linear']
        elif cmd == 'LEFT':
            twist.angular.z = speed['angular']
        elif cmd == 'RIGHT':
            twist.angular.z = -speed['angular']
        elif cmd == 'STOP':
            twist.linear.x = 0.0
            twist.angular.z = 0.0
        else:
            self.get_logger().warn(f'Perintah tidak valid: "{cmd}"')
            return

        self.cmd_vel_publisher.publish(twist)
        self.get_logger().info(
            f'[{self.mode}] Menerima "{cmd}" -> /turtle1/cmd_vel '
            f'(linear.x={twist.linear.x:.1f}, angular.z={twist.angular.z:.1f})'
        )


def main(args=None):
    rclpy.init(args=args)
    node = TurtleController()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
