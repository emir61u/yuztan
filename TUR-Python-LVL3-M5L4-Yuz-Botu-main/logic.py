import cv2


def process_image(image_path, output_path):
    # Yüzleri tespit etmek için önceden eğitilmiş bir sınıflandırıcı yükleme
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

    # Görüntüyü yükleme
    image = cv2.imread(image_path)

    # Dedektör performansını artırmak için görüntüyü gri tonlamaya dönüştürme
    gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

    # Görüntüdeki yüzleri tespit etme
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

    # Tespit edilen her yüzün etrafındaki alanı bulanıklaştırma
    for (x, y, w, h) in faces:
        # Yüz bölgesini çıkarma
        face_region = image[y:y+h, x:x+w]

        # Bulanıklaştırma uygulama
        blurred_face = cv2.GaussianBlur(face_region, (99,99), 30)

        # Yüz alanını bulanık görüntüyle değiştirme
        image[y:y+h, x:x+w] = blurred_face

    # İşlenmiş görüntüyü kaydetme
    cv2.imwrite(output_path,image)


# Kodun işlevselliğini kontrol etme
#process_image("face.png", "output.png")
 

import cv2

def capture_video():
    # İlk bağlı video kaynağını açma (genellikle bilgisayar kamerası)
    cap = cv2.VideoCapture(0)

    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    if not cap.isOpened():
        print("Hata: Kamera açılamadı!")
        return

    while True:
        # Bir kare yakalama
        ret, frame = cap.read()
        gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
        if not ret:
            print("Hata: Kare yakalanamadı!")
            break
        for (x, y, w, h) in faces:
            # Yüz bölgesini çıkarma
            face_region = frame[y:y+h//2, x:x+w]

            # Bulanıklaştırma uygulama
            blurred_face = cv2.GaussianBlur(face_region, (99,99), 30)

            # Yüz alanını bulanık görüntüyle değiştirme
            frame[y:y+h//2, x:x+w] = blurred_face

        # Kareyi görüntüleme
        cv2.imshow('Video from Camera', frame)

        # 'q' tuşuna basarak işlemi sonlandırma
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # Kaynakları serbest bırakma
    cap.release()
    cv2.destroyAllWindows()

# Video yakalama fonksiyonunu çalıştırma
capture_video()