"""Offline hand tracking and serial relay commands."""
import argparse
import time
from gestures import GestureController, count_fingers

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', default='/dev/ttyACM0')
    parser.add_argument('--camera', default=0, type=int)
    args = parser.parse_args()
    import cv2
    import mediapipe as mp
    import serial

    state = GestureController()
    cap = cv2.VideoCapture(args.camera, cv2.CAP_V4L2)
    try:
        if not cap.isOpened():
            raise RuntimeError('Unable to open camera')
        with serial.Serial(args.port, 9600) as ser, mp.solutions.hands.Hands(max_num_hands=1) as hands:
            time.sleep(5)
            while True:
                ok, frame = cap.read()
                if not ok:
                    raise RuntimeError('Camera frame unavailable')
                frame = cv2.flip(frame, 1)
                result = hands.process(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                count = None
                if result.multi_hand_landmarks:
                    hand = result.multi_hand_landmarks[0]
                    mp.solutions.drawing_utils.draw_landmarks(frame, hand, mp.solutions.hands.HAND_CONNECTIONS)
                    count, _ = count_fingers(hand)
                command = state.update(count, time.monotonic())
                if command is not None:
                    ser.write(command.encode('ascii'))
                    print('Sent:', command)
                    time.sleep(0.3)
                label = 'ACTIVE' if state.active else 'LOCKED'
                color = (0, 255, 0) if state.active else (0, 0, 255)
                cv2.putText(frame, label, (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1, color, 2)
                cv2.imshow('Gesture Control', frame)
                if cv2.waitKey(1) == 27:
                    break
    finally:
        cap.release()
        cv2.destroyAllWindows()

if __name__ == '__main__':
    main()
