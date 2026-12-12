import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2
from lab4_interfaces.msg import BBox, BBoxArray


class DetectionNode(Node):
    def __init__(self):
        super().__init__('detection_node')
        self.bridge = CvBridge()
        self.face_cascade = cv2.CascadeClassifier(
            '/usr/share/opencv4/haarcascades/haarcascade_frontalface_default.xml')
        self.subscription = self.create_subscription(
            Image, '/image_raw', self.image_callback, 10)
        self.image_pub = self.create_publisher(Image, '/image_with_detection', 10)
        self.bbox_pub = self.create_publisher(BBoxArray, '/raw_detection', 10)

    def image_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(gray, 1.1, 5)
        img_h, img_w = frame.shape[:2]
        focal = 0.87 * img_w
        face_width_m = 0.15
        bbox_array = BBoxArray()
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            box = BBox()
            box.x = float(x)
            box.y = float(y)
            box.w = float(w)
            box.h = float(h)
            z = face_width_m * focal / w
            cx = x + w / 2.0
            cy = y + h / 2.0
            box.pose.position.x = (cx - img_w / 2.0) * z / focal
            box.pose.position.y = (cy - img_h / 2.0) * z / focal
            box.pose.position.z = z
            box.pose.orientation.w = 1.0
            bbox_array.boxes.append(box)

        out_msg = self.bridge.cv2_to_imgmsg(frame, encoding='bgr8')
        out_msg.header = msg.header
        self.image_pub.publish(out_msg)
        self.bbox_pub.publish(bbox_array)


def main(args=None):
    rclpy.init(args=args)
    node = DetectionNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
