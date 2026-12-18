# İki Kaplumbağa - ROS 2 Launch Ödevi

<img width="1063" height="537" alt="Ekran Görüntüsü - 2026-12-18 14-07-06" src="https://github.com/user-attachments/assets/45843bcd-4b8f-47e1-a093-d209a729bf70" />



Bu depo, ROS 2 Humble ve turtlesim kullanılarak iki kaplumbağanın ayrı namespace'lerde çalıştırılmasını gösterir.

## Gereksinimler

- Ubuntu 22.04
- ROS 2 Humble
- `turtlesim`
- `rqt_graph`
- `colcon`

Gerekli ROS paketleri yüklü değilse:

```bash
sudo apt update
sudo apt install ros-humble-turtlesim ros-humble-rqt-graph
```

## Workspace'i hazırlama

Depoyu klonlayıp workspace dizinine girin:

```bash
git clone https://github.com/gulsum135/iki_kaplumbaga_ws.git
cd iki_kaplumbaga_ws
source /opt/ros/humble/setup.bash
```

## Derleme

```bash
rosdep install --from-paths src --ignore-src -r -y
colcon build
source install/setup.bash
```

## Çalıştırma

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py
```

Hız değerlerini launch argümanlarıyla değiştirmek için:

```bash
ros2 launch launch_py iki_kaplumbaga.launch.py hiz1:=1.0 hiz2:=2.0
```

## ROS graph kontrolü

Yeni bir terminal açıp ROS ortamını ve workspace'i kaynaklayın:

```bash
source /opt/ros/humble/setup.bash
cd ~/iki_kaplumbaga_ws
source install/setup.bash
ros2 node list
ros2 topic list
ros2 run rqt_graph rqt_graph
```

Beklenen temel node'lar:

- `/kt1/sim`
- `/kt2/sim`
- `/kt1/daire_param`
- `/kt2/daire_param`

Her kaplumbağanın hız kontrol node'u kendi namespace'i içinde `turtle1/cmd_vel` konusuna yayın yapar.
