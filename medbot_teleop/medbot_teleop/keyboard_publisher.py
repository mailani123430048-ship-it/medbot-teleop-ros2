import sys
import select
import termios
import tty

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


HELP_MENU = """
============================================================
   MEDBOT TELEOP - KEYBOARD PUBLISHER (ROS2 Jazzy)
   Simulasi Kendali Robot Asisten Medis
============================================================
Kontrol Navigasi:
   W : Maju (FORWARD)
   S : Mundur (BACKWARD)
   A : Belok Kiri (LEFT)
   D : Belok Kanan (RIGHT)

Mode Kecepatan & Keamanan:
   1 : Mode Presisi / Area Steril (kecepatan rendah)
   2 : Mode Normal / Pengantaran (kecepatan standar)
   Spasi / X : Emergency Stop (STOP)

   Q / Ctrl+C : Keluar
============================================================
Tekan tombol untuk mengirim perintah...
"""

KEY_MAPPING = {
    'w': 'FORWARD',
    's': 'BACKWARD',
    'a': 'LEFT',
    'd': 'RIGHT',
    '1': 'MODE_PRECISION',
    '2': 'MODE_NORMAL',
    ' ': 'STOP',
    'x': 'STOP',
}


def get_key(settings, timeout=0.1):
    """Membaca satu karakter tombol dari keyboard tanpa perlu menekan Enter."""
    tty.setraw(sys.stdin.fileno())
    rlist, _, _ = select.select([sys.stdin], [], [], timeout)
    key = sys.stdin.read(1) if rlist else ''
    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
    return key


class KeyboardPublisher(Node):
    def __init__(self):
        super().__init__('keyboard_publisher')
        self.publisher_ = self.create_publisher(String, '/medbot_cmd', 10)
        self.get_logger().info('Node keyboard_publisher aktif. Mem-publish ke topik /medbot_cmd')

    def publish_command(self, command: str):
        msg = String()
        msg.data = command
        self.publisher_.publish(msg)
        self.get_logger().info(f'Perintah dikirim: "{command}"')


def main(args=None):
    settings = termios.tcgetattr(sys.stdin)
    rclpy.init(args=args)
    node = KeyboardPublisher()

    print(HELP_MENU)
    try:
        while rclpy.ok():
            key = get_key(settings)
            if not key:
                continue

            key_lower = key.lower()
            if key_lower == 'q' or key == '\x03':  # 'q' atau Ctrl+C
                node.publish_command('STOP')
                node.get_logger().info('Menghentikan keyboard_publisher...')
                break

            if key_lower in KEY_MAPPING:
                node.publish_command(KEY_MAPPING[key_lower])
            else:
                node.get_logger().warn(
                    f'Tombol tidak dikenali: {repr(key)}. Gunakan W/A/S/D, 1/2, Spasi/X, atau Q.'
                )
    except KeyboardInterrupt:
        pass
    finally:
        termios.tcsetattr(sys.stdin, termios.TCSADRAIN, settings)
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
