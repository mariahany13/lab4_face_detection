# Lab 4: Face Detection with ROS 2

A ROS 2 pipeline that publishes camera frames, detects faces
using OpenCV (Haar cascade), and publishes the results.

## Packages

- lab4_interfaces: custom messages BBox.msg and BBoxArray.msg
- lab4_detection: image_publisher node and detection_node

## Topics

| Topic | Type | Purpose |
|-------|------|---------|
| /image_raw | sensor_msgs/Image | Frames from the camera |
| /image_with_detection | sensor_msgs/Image | Frames with green boxes |
| /raw_detection | lab4_interfaces/BBoxArray | List of detected boxes |

## Requirements

- Ubuntu with ROS 2 Lyrical
- OpenCV with python3 (cv_bridge)
- Haar cascade file at
  /usr/share/opencv4/haarcascades/haarcascade_frontalface_default.xml

## Build

Put both packages inside the src folder of a workspace, then:

    cd ~/arm_ws
    colcon build --packages-select lab4_interfaces lab4_detection
    source install/setup.bash

## Run

Terminal 1:

    ros2 run lab4_detection image_publisher

Terminal 2:

    ros2 run lab4_detection detection_node

Terminal 3 (view the result):

    ros2 run rqt_image_view rqt_image_view /image_with_detection

Terminal 4 (see the boxes):

    ros2 topic echo /raw_detection

## Screenshots
![Detection result](screenshots/rqt_detection.png)
![Boxes topic](screenshots/raw_detection.png)

## Bonus: Estimated Pose

Each BBox has a geometry_msgs/Pose estimate. Depth is computed from
the box width assuming a real face width of 15 cm and an estimated
focal length (no camera calibration), so values are approximate.
Orientation is identity (no rotation estimate).

![Pose output](screenshots/pose_detection.png)
