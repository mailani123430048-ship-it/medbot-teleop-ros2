<h1 align="center">🤖 MedBot Teleop — Sistem Kendali Robot Asisten Medis Berbasis ROS2</h1>

<p align="center">
  <b>UAS BM25-41203 — Robotika Medis</b><br>
  Program Studi Teknik Biomedis, Institut Teknologi Sumatera (ITERA)<br>
  <i>ROS2 Jazzy Jalisco • Ubuntu 24.04 LTS • Keyboard Input • Turtlesim Output</i>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/ROS2-Jazzy-22314E?style=for-the-badge&logo=ros&logoColor=white" alt="ROS2 Jazzy"/>
  <img src="https://img.shields.io/badge/Ubuntu-24.04%20LTS-E95420?style=for-the-badge&logo=ubuntu&logoColor=white" alt="Ubuntu 24.04"/>
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
</p>

---

## 📑 Daftar Isi
1. [Profil Anggota Kelompok](#-1-profil-anggota-kelompok)
2. [Pendahuluan & Arsitektur Sistem](#-2-pendahuluan--arsitektur-sistem)
3. [Langkah-Langkah Pembuatan Sistem](#-3-langkah-langkah-pembuatan-sistem)
   - [3.1 Persiapan Hardware & Software](#31-persiapan-hardware--software)
   - [3.2 Instalasi ROS2 Jazzy di Ubuntu 24.04](#32-instalasi-ros2-jazzy-di-ubuntu-2404)
   - [3.3 Membuat Workspace & Package ROS2](#33-membuat-workspace--package-ros2)
   - [3.4 Membuat Node Publisher (`keyboard_publisher.py`)](#34-membuat-node-publisher-keyboard_publisherpy)
   - [3.5 Membuat Node Subscriber (`turtle_controller.py`)](#35-membuat-node-subscriber-turtle_controllerpy)
   - [3.6 Konfigurasi `setup.py` dan `package.xml`](#36-konfigurasi-setuppy-dan-packagexml)
   - [3.7 Build Workspace ROS2](#37-build-workspace-ros2)
   - [3.8 Cara Menjalankan Sistem](#38-cara-menjalankan-sistem)
4. [Struktur Folder Package (`tree`)](#-4-struktur-folder-package-tree)
5. [Visualisasi RQT Graph (`rqt_graph`)](#-5-visualisasi-rqt-graph-rqt_graph)
6. [Hasil Pengujian Sistem](#-6-hasil-pengujian-sistem)
7. [Catatan Kendala & Troubleshooting](#-7-catatan-kendala--troubleshooting)

---

## 👥 1. Profil Anggota Kelompok

| No | Nama Lengkap | NIM | Peran dalam Projek |
| :-: | :--- | :---: | :--- |
| 1 | `[Isi Nama Anggota 1]` | `[Isi NIM]` | Perancangan Node Publisher & Pengujian |
| 2 | `[Isi Nama Anggota 2]` | `[Isi NIM]` | Perancangan Node Subscriber & Integrasi Turtlesim |
| 3 | `[Isi Nama Anggota 3]` | `[Isi NIM]` | Dokumentasi GitHub, RQT Graph & Troubleshooting |

---

## 📌 2. Pendahuluan & Arsitektur Sistem

### Latar Belakang
Dalam bidang **Teknik Biomedis**, teknologi robotika medis banyak dimanfaatkan untuk teleoperasi robot asisten rumah sakit, seperti robot pengantar obat/alat medis di ruang isolasi maupun robot navigasi presisi di area sensitif. Sebelum diimplementasikan pada perangkat keras fisik, arsitektur kendali robot terlebih dahulu diuji menggunakan simulasi berbasis **ROS2 (Robot Operating System 2)**.

### Konsep Sistem (`medbot_teleop`)
Projek ini membangun sebuah *package* sistem cerdas bernama **`medbot_teleop`** yang terdiri dari **dua node ROS2** dengan komunikasi *Publisher–Subscriber*:

1. **Node Publisher (`/keyboard_publisher`)**  
   Menerima input langsung dari **keyboard** pengguna (`W/A/S/D` untuk arah gerak, `1/2` untuk memilih mode kecepatan *Precision* atau *Normal*, serta `Spasi/X` untuk *Emergency Stop*), kemudian mem-publish perintah string ke topik `/medbot_cmd`.
2. **Node Subscriber (`/turtle_controller`)**  
   Berlangganan (*subscribe*) ke topik `/medbot_cmd`, memproses logika profil kecepatan (*Normal* untuk transportasi standar vs *Precision* untuk area steril/sensitif), lalu mengirim sinyal perintah kecepatan (`geometry_msgs/msg/Twist`) ke topik `/turtle1/cmd_vel` untuk menggerakkan **Turtlesim** sebagai *output device*.

### Diagram Arsitektur Komunikasi ROS2

```mermaid
flowchart LR
    KB["⌨️ Input Device\n(Keyboard)"] --> PUB["/keyboard_publisher\n(Node Publisher)"]
    PUB -- "topik: /medbot_cmd\n(std_msgs/String)" --> SUB["/turtle_controller\n(Node Subscriber)"]
    SUB -- "topik: /turtle1/cmd_vel\n(geometry_msgs/Twist)" --> OUT["🐢 /turtlesim\n(Output Device)"]
```

### Ringkasan Node dan Topik

| Komponen | Nama | Tipe / Pesan | Fungsi |
| :--- | :--- | :--- | :--- |
| **Node 1 (Publisher)** | `/keyboard_publisher` | Python Node (`rclpy`) | Membaca input tombol keyboard dan mengirim perintah teks |
| **Topik Internal** | `/medbot_cmd` | `std_msgs/msg/String` | Jalur komunikasi perintah dari Publisher ke Subscriber |
| **Node 2 (Subscriber)** | `/turtle_controller` | Python Node (`rclpy`) | Menerima perintah, menerapkan mode kecepatan, dan mengirim sinyal gerak |
| **Topik Output** | `/turtle1/cmd_vel` | `geometry_msgs/msg/Twist` | Sinyal kecepatan linear & angular menuju simulator Turtlesim |
| **Output Device** | `/turtlesim` | `turtlesim_node` | Visualisasi pergerakan robot secara *real-time* |

---

## 🛠️ 3. Langkah-Langkah Pembuatan Sistem

### 3.1 Persiapan Hardware & Software

| Kategori | Spesifikasi yang Digunakan |
| :--- | :--- |
| **Hardware** | Laptop / PC dengan **Keyboard** sebagai *input device* dan **Layar** sebagai penampil simulasi |
| **Sistem Operasi** | **Ubuntu 24.04.5 LTS (Noble Numbat)** *(Native / WSL2)* |
| **Middleware Robotika** | **ROS2 Jazzy Jalisco** |
| **Bahasa Pemrograman** | **Python 3** (`rclpy`, `std_msgs`, `geometry_msgs`) |
| **Tools Pendukung** | `turtlesim`, `rqt_graph`, `colcon`, `tree` |

---

### 3.2 Instalasi ROS2 Jazzy di Ubuntu 24.04

> **Catatan:** Lewati langkah ini jika ROS2 Jazzy sudah terpasang (cek dengan `echo $ROS_DISTRO` → harus menampilkan `jazzy`).

1. **Pastikan locale UTF-8 aktif:**
   ```bash
   sudo apt update && sudo apt install -y locales
   sudo locale-gen en_US en_US.UTF-8
   sudo update-locale LC_ALL=en_US.UTF-8 LANG=en_US.UTF-8
   export LANG=en_US.UTF-8
   ```

2. **Tambahkan repositori resmi ROS2:**
   ```bash
   sudo apt install -y software-properties-common curl
   sudo add-apt-repository universe
   sudo curl -sSL https://raw.githubusercontent.com/ros/rosdistro/master/ros.key -o /usr/share/keyrings/ros-archive-keyring.gpg
   echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/ros-archive-keyring.gpg] http://packages.ros.org/ros2/ubuntu $(. /etc/os-release && echo $UBUNTU_CODENAME) main" | sudo tee /etc/apt/sources.list.d/ros2.list > /dev/null
   ```

3. **Instal ROS2 Jazzy Desktop, Turtlesim, RQT Graph, Colcon, dan Tree:**
   ```bash
   sudo apt update
   sudo apt install -y ros-jazzy-desktop ros-jazzy-turtlesim ros-jazzy-rqt-graph python3-colcon-common-extensions tree
   ```

4. **Aktifkan *environment* ROS2 secara otomatis di setiap terminal baru:**
   ```bash
   echo "source /opt/ros/jazzy/setup.bash" >> ~/.bashrc
   source ~/.bashrc
   ```

5. **Verifikasi instalasi:**
   ```bash
   echo $ROS_DISTRO
   which tree rqt_graph
   ```

---

### 3.3 Membuat Workspace & Package ROS2

1. **Buat direktori workspace ROS2:**
   ```bash
   mkdir -p ~/ros2_ws/src
   cd ~/ros2_ws/src
   ```

2. **Buat package Python baru bernama `medbot_teleop`:**
   ```bash
   ros2 pkg create medbot_teleop --build-type ament_python --dependencies rclpy std_msgs geometry_msgs
   ```

---

### 3.4 Membuat Node Publisher (`keyboard_publisher.py`)

Buat file `~/ros2_ws/src/medbot_teleop/medbot_teleop/keyboard_publisher.py` menggunakan editor pilihan (`nano` atau VS Code):

```bash
nano ~/ros2_ws/src/medbot_teleop/medbot_teleop/keyboard_publisher.py
```

Isi dengan kode berikut:

```python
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
            if key_lower == 'q' or key == '\x03':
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
```

---

### 3.5 Membuat Node Subscriber (`turtle_controller.py`)

Buat file `~/ros2_ws/src/medbot_teleop/medbot_teleop/turtle_controller.py`:

```bash
nano ~/ros2_ws/src/medbot_teleop/medbot_teleop/turtle_controller.py
```

Isi dengan kode berikut:

```python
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
```

---

### 3.6 Konfigurasi `setup.py` dan `package.xml`

Buka `~/ros2_ws/src/medbot_teleop/setup.py` dan daftarkan kedua node pada bagian `entry_points`:

```python
    entry_points={
        'console_scripts': [
            'keyboard_publisher = medbot_teleop.keyboard_publisher:main',
            'turtle_controller = medbot_teleop.turtle_controller:main',
        ],
    },
```

Pastikan juga `package.xml` mencantumkan dependensi:
```xml
  <exec_depend>rclpy</exec_depend>
  <exec_depend>std_msgs</exec_depend>
  <exec_depend>geometry_msgs</exec_depend>
  <exec_depend>turtlesim</exec_depend>
```

---

### 3.7 Build Workspace ROS2

Kembali ke root workspace, lakukan build dengan `colcon`, lalu *source* hasilnya:

```bash
cd ~/ros2_ws
colcon build --packages-select medbot_teleop
source install/setup.bash
```

> **Tips:** Agar tidak perlu mengetik `source ~/ros2_ws/install/setup.bash` berulang kali di setiap terminal baru, tambahkan ke `~/.bashrc`:
> ```bash
> echo "source ~/ros2_ws/install/setup.bash" >> ~/.bashrc
> ```

---

### 3.8 Cara Menjalankan Sistem

Buka **3 jendela/tab terminal** (pastikan ROS2 dan workspace sudah di-*source*):

- **Terminal 1 — Jalankan Output Device (`turtlesim`):**
  ```bash
  ros2 run turtlesim turtlesim_node
  ```

- **Terminal 2 — Jalankan Node Subscriber (`turtle_controller`):**
  ```bash
  source ~/ros2_ws/install/setup.bash
  ros2 run medbot_teleop turtle_controller
  ```

- **Terminal 3 — Jalankan Node Publisher (`keyboard_publisher`):**
  ```bash
  source ~/ros2_ws/install/setup.bash
  ros2 run medbot_teleop keyboard_publisher
  ```

- **Terminal 4 (Opsional) — Tampilkan RQT Graph:**
  ```bash
  rqt_graph
  ```

#### Daftar Tombol Kontrol

| Tombol | Perintah (`/medbot_cmd`) | Aksi pada Turtlesim |
| :---: | :--- | :--- |
| `W` | `FORWARD` | Bergerak maju |
| `S` | `BACKWARD` | Bergerak mundur |
| `A` | `LEFT` | Berputar ke kiri |
| `D` | `RIGHT` | Berputar ke kanan |
| `1` | `MODE_PRECISION` | Kecepatan rendah (`linear=0.8`, `angular=0.8`) |
| `2` | `MODE_NORMAL` | Kecepatan normal (`linear=2.0`, `angular=1.8`) |
| `Spasi` / `X` | `STOP` | *Emergency Stop* (`linear=0.0`, `angular=0.0`) |
| `Q` | `STOP` | Menghentikan node publisher dengan aman |

---

## 📂 4. Struktur Folder Package (`tree`)

Struktur direktori package `medbot_teleop` diperiksa menggunakan perintah:

```bash
tree ~/ros2_ws/src/medbot_teleop
```

```text
medbot_teleop/
├── medbot_teleop
│   ├── __init__.py
│   ├── keyboard_publisher.py
│   └── turtle_controller.py
├── package.xml
├── resource
│   └── medbot_teleop
├── setup.cfg
└── setup.py
```

### Screenshot `tree` Folder Package
<!-- Ganti file docs/tree_package.png dengan screenshot hasil perintah `tree ~/ros2_ws/src/medbot_teleop` dari terminal kamu -->
<p align="center">
  <img src="docs/tree_package.png" alt="Screenshot Tree Folder Package medbot_teleop" width="80%">
</p>

---

## 📊 5. Visualisasi RQT Graph (`rqt_graph`)

Saat seluruh node dijalankan (`keyboard_publisher`, `turtle_controller`, dan `turtlesim_node`), graf komunikasi antar-node ditampilkan menggunakan perintah `rqt_graph` dengan mode **Nodes/Topics (all)**:

<!-- Ganti file docs/rqt_graph.png dengan screenshot jendela rqt_graph saat ketiga node berjalan -->
<p align="center">
  <img src="docs/rqt_graph.jpg" alt="Screenshot RQT Graph medbot_teleop" width="90%">
</p>

**Analisis RQT Graph:**
- Node **`/keyboard_publisher`** mem-publish perintah ke topik **`/medbot_cmd`**.
- Node **`/turtle_controller`** men-subscribe topik **`/medbot_cmd`** dan meneruskan perintah kecepatan ke topik **`/turtle1/cmd_vel`**.
- Node **`/turtlesim`** menerima pesan dari topik **`/turtle1/cmd_vel`** untuk menggerakkan kura-kura pada layar simulasi.

---

## 🎯 6. Hasil Pengujian Sistem

### Output Pergerakan pada Turtlesim
<p align="center">
  <img src="docs/demo_turtlesim.png" alt="Hasil Simulasi Pergerakan Turtlesim" width="85%">
</p>

### Log Terminal Node Publisher (`keyboard_publisher`)
Pengujian mencakup seluruh perintah navigasi (`FORWARD`, `BACKWARD`, `LEFT`, `RIGHT`), pergantian mode kecepatan (`MODE_PRECISION` & `MODE_NORMAL`), *Emergency Stop* (`STOP`), serta penanganan peringatan (*warning*) saat tombol tidak dikenali ditekan.
<p align="center">
  <img src="docs/demo_publisher_log.jpg" alt="Log Terminal Keyboard Publisher" width="85%">
</p>

---

## 🚧 7. Catatan Kendala & Troubleshooting

Berikut catatan kendala yang ditemui selama pengembangan sistem beserta langkah penyelesaiannya:

### 1. Error `Package 'medbot_teleop' not found` saat menjalankan `ros2 run`
- **Gejala:** Setelah `colcon build` berhasil, perintah `ros2 run medbot_teleop keyboard_publisher` memunculkan pesan `Package 'medbot_teleop' not found`.
- **Penyebab:** Terminal baru belum memuat (*source*) skrip setup lokal dari workspace (`~/ros2_ws/install/setup.bash`).
- **Solusi:** Jalankan `source ~/ros2_ws/install/setup.bash` di setiap terminal sebelum menjalankan node, atau tambahkan baris tersebut ke `~/.bashrc`.

### 2. Error `No executable found` pada node buatan sendiri
- **Gejala:** Package ditemukan oleh ROS2, namun node `keyboard_publisher` atau `turtle_controller` tidak dikenali saat `ros2 run`.
- **Penyebab:** Nama executable belum didaftarkan di bagian `entry_points` (`console_scripts`) pada file `setup.py`, atau workspace belum di-build ulang setelah mengedit `setup.py`.
- **Solusi:** Pastikan kedua node terdaftar di `setup.py`, lalu jalankan ulang `colcon build --packages-select medbot_teleop` dan `source install/setup.bash`.

### 3. Tampilan `rqt_graph` kosong / tidak menampilkan node dan topik
- **Gejala:** Jendela `rqt_graph` terbuka, tetapi kanvas putih kosong padahal ketiga node sudah berjalan dan muncul di `ros2 node list`.
- **Penyebab:** Kotak filter *exclude* (kotak teks kanan di bagian atas `rqt_graph`) secara default terisi karakter `/` sehingga menyembunyikan seluruh node dan topik ROS2 (karena semua nama diawali `/`), atau filter *Dead sinks / Leaf topics* aktif.
- **Solusi:** Kosongkan kedua kotak teks filter di sebelah kanan dropdown **Nodes/Topics (all)**, hilangkan centang pada **Dead sinks** jika perlu, lalu klik tombol **Refresh** (ikon panah melingkar di pojok kiri atas).

### 4. Terminal menjadi kacau setelah keluar mendadak dari `keyboard_publisher`
- **Gejala:** Teks yang diketik di terminal tidak muncul atau baris tidak rapi setelah program dihentikan paksa.
- **Penyebab:** Pembacaan tombol tanpa *Enter* menggunakan mode terminal *raw* (`tty.setraw`), sehingga jika program berhenti sebelum memulihkan pengaturan `termios`, terminal tetap berada di mode *raw*.
- **Solusi:** Menambahkan blok `try ... finally` pada `keyboard_publisher.py` agar `termios.tcsetattr(...)` selalu dieksekusi saat keluar. Jika terminal terlanjur tidak normal, cukup ketik perintah `reset` lalu tekan Enter.

---

<p align="center">
  <b>Institut Teknologi Sumatera (ITERA) — Teknik Biomedis</b><br>
  <i>BM25-41203 Robotika Medis</i>
</p>
