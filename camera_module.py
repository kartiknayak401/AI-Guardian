import cv2

def start_camera():
    cap = cv2.VideoCapture(0)

    face_detected = False

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        cv2.imshow("Camera - ChahatAI Guardian", frame)

        # Demo: press 'd' to simulate detection
        if cv2.waitKey(1) & 0xFF == ord('d'):
            face_detected = True
            print("Face detected!")

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    return face_detected