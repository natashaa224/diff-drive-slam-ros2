# Differential Drive Robot with SLAM and HMI

A ROS 2 simulation of a 2-wheel differential drive robot with 
real-time SLAM mapping and a PyQt5 HMI interface for manual control.

## System Requirements
- Ubuntu 22.04
- ROS 2 Humble
- Gazebo Harmonic

## Dependencies
- slam_toolbox
- python3-pyqt5
- ros-humble-ros-gzharmonic

## Installation

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/diff-drive-slam-ros2.git
```

### 2. Build
```bash
cd ~/ros2_ws
colcon build --packages-select diff_drive_robot
source install/setup.bash
```

## How to Run

### Terminal 1 — Start Gazebo
```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
gz sim ~/ros2_ws/src/diff_drive_robot/worlds/empty_world.sdf
```

### Terminal 2 — Launch Robot + SLAM + RViz
```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 launch diff_drive_robot robot_slam.launch.py
```

### Terminal 3 — Launch HMI
```bash
source /opt/ros/humble/setup.bash
source ~/ros2_ws/install/setup.bash
ros2 run diff_drive_robot hmi
```

## Features
- 2-wheel differential drive robot simulation
- Real-time SLAM mapping using slam_toolbox
- PyQt5 HMI with arrow button controls
- Speed control slider
- Keyboard shortcuts (arrow keys + space to stop)
- RViz visualization of robot and map

## Project Structure
diff_drive_robot/
├── urdf/

│ └── robot.urdf.xacro # Robot model

├── launch/

│ ├── display.launch.py # RViz only

│ └── robot_slam.launch.py # Full simulation

├── worlds/

│ └── empty_world.sdf # Gazebo world

└── diff_drive_robot/

└── hmi.py # PyQt5 HMI controller

## Future Work
- Nav2 autonomous point-to-point navigation
- Obstacle avoidance
- Map saving and loading
- Click-to-navigate HMI interface
