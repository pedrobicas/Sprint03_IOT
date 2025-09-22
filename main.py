import cv2
import mediapipe as mp
import argparse

# Inicializa MediaPipe Face Detection e Pose
mp_face_detection = mp.solutions.face_detection
mp_drawing = mp.solutions.drawing_utils
mp_pose = mp.solutions.pose

def run_recognition(video_source, min_conf):
    # Abre o vídeo (arquivo ou webcam)
    cap = cv2.VideoCapture(video_source)

    if not cap.isOpened():
        print("Erro ao abrir o vídeo ou webcam.")
        return

    # Inicializa os modelos do MediaPipe
    face_detection = mp_face_detection.FaceDetection(min_detection_confidence=min_conf)
    pose = mp_pose.Pose()

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Converte para RGB (MediaPipe usa RGB)
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # Detecta rostos
        face_results = face_detection.process(rgb_frame)

        if face_results.detections:
            for detection in face_results.detections:
                mp_drawing.draw_detection(frame, detection)

        # Detecta pose
        pose_results = pose.process(rgb_frame)
        if pose_results.pose_landmarks:
            mp_drawing.draw_landmarks(
                frame, pose_results.pose_landmarks, mp_pose.POSE_CONNECTIONS
            )

            # Exemplo simples: braço levantado 
            landmarks = pose_results.pose_landmarks.landmark
            left_shoulder = landmarks[mp_pose.PoseLandmark.LEFT_SHOULDER]
            left_elbow = landmarks[mp_pose.PoseLandmark.LEFT_ELBOW]
            left_wrist = landmarks[mp_pose.PoseLandmark.LEFT_WRIST]

            if (
                left_wrist.y < left_elbow.y < left_shoulder.y
            ):  # eixo Y cresce para baixo na imagem
                cv2.putText(
                    frame,
                    "Braco esquerdo levantado",
                    (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    2,
                )

        # Mostra resultado
        cv2.imshow("Reconhecimento Facial + Pose", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Reconhecimento Facial + Pose com MediaPipe")
    parser.add_argument("--mode", type=str, required=True, choices=["recognize"], help="Modo de execucao")
    parser.add_argument("--input", type=str, default=0, help="Fonte de video (arquivo ou webcam)")
    parser.add_argument("--min_conf", type=float, default=0.5, help="Confianca minima para deteccao")
    args = parser.parse_args()

    if args.mode == "recognize":
        run_recognition(args.input, args.min_conf)
