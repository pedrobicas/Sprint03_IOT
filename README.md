# Projeto: Reconhecimento/Identificação Facial (local) — MediaPipe + OpenCV (LBPH)

README e instruções principais foram incluídas. Ver abaixo para uso com vídeo.

## Uso com vídeo de demonstração
Para usar um arquivo de vídeo (por exemplo `video_iot.mp4`) em vez da webcam, rode:

```
python main.py --mode recognize --input video_iot.mp4
```

O script também detecta quando o braço é levantado (MediaPipe Pose). Para salvar automaticamente frames quando o braço for levantado use:

```
python main.py --mode recognize --input video_iot.mp4 --save_on_arm --label_save demo_arm
```

As imagens serão salvas em `dataset/demo_arm/` como 200x200 em tons de cinza.
