import cv2
import cv2.aruco as aruco
import numpy as np

def load_calibration():
    camera_matrix = np.array([[640.0, 0.0, 320.0],
                              [0.0, 640.0, 240.0],
                              [0.0, 0.0, 1.0]], dtype=np.float32)
    dist_coeffs = np.zeros((5, 1), dtype=np.float32)
    return camera_matrix, dist_coeffs

def draw_cube(frame, corners, rvec, tvec, camera_matrix, dist_coeffs):
    axis = np.float32([
        [0, 0, 0],
        [0, 0.05, 0],
        [0.05, 0.05, 0],
        [0.05, 0, 0],
        [0, 0, -0.05],
        [0, 0.05, -0.05],
        [0.05, 0.05, -0.05],
        [0.05, 0, -0.05]
    ])

    imgpts, _ = cv2.projectPoints(axis, rvec, tvec, camera_matrix, dist_coeffs)
    imgpts = np.int32(imgpts).reshape(-1, 2)

    frame = cv2.drawContours(frame, [imgpts[:4]], -1, (0, 255, 0), -3)
    for i in range(4):
        frame = cv2.line(frame, tuple(imgpts[i]), tuple(imgpts[i + 4]), (255, 0, 0), 2)
    frame = cv2.drawContours(frame, [imgpts[4:]], -1, (0, 0, 255), 2)
    return frame

def ar_main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Could not access webcam.")
        return

    camera_matrix, dist_coeffs = load_calibration()

    aruco_dict = aruco.getPredefinedDictionary(aruco.DICT_4X4_50)
    parameters = aruco.DetectorParameters()
    detector = aruco.ArucoDetector(aruco_dict, parameters)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        corners, ids, _ = detector.detectMarkers(gray)

        if ids is not None:
            aruco.drawDetectedMarkers(frame, corners, ids)
            for i, corner in enumerate(corners):
                img_points = corner[0]
                obj_points = np.array([
                    [-0.025, 0.025, 0],
                    [ 0.025, 0.025, 0],
                    [ 0.025,-0.025, 0],
                    [-0.025,-0.025, 0]
                ], dtype=np.float32)

                success, rvec, tvec = cv2.solvePnP(obj_points, img_points, camera_matrix, dist_coeffs)

                if success:
                    cv2.drawFrameAxes(frame, camera_matrix, dist_coeffs, rvec, tvec, 0.03)
                    frame = draw_cube(frame, corner, rvec, tvec, camera_matrix, dist_coeffs)

        cv2.imshow("AR Demo", frame)
        if cv2.waitKey(1) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    ar_main()
