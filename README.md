# ROS2 Robotik Proje

Bu proje, ROS2 (Robot Operating System 2) kullanarak robotik uygulamalar geliştirmek için tasarlanmış kapsamlı ve profesyonel bir yazılım çerçevesidir. C++ ve Python dillerinde yazılmış modüler paketlerden oluşmaktadır.

## 📋 Proje Yapısı

### 1. **my_robot_interfaces**
Özel ROS2 mesaj ve servis tanımlamalarını içeren paket. Tüm paketler tarafından kullanılan merkezi veri yapılarını tanımlar.

**Mesajlar (msg):**
- `HardwareStatus.msg` - Donanım durumu bilgisini taşıyan mesaj
- `LedPanelState.msg` - LED panel durumu tanımı
- `Turtle.msg` - Kaplumbağa bilgisini taşıyan mesaj
- `TurtleArray.msg` - Kaplumbağa dizisini taşıyan mesaj

**Servisler (srv):**
- `ComputeRectangleArea.srv` - Dikdörtgen alanını hesaplayan servis
- `SetLed.srv` - LED kontrolü yapan servis
- `CatchTurtle.srv` - Kaplumbağa yakalama servisi

### 2. **my_cpp_pkg**
C++ dilinde yazılmış ROS2 düğümlerini içeren paket.

**Temel Uygulamalar:**
- `my_first_node.cpp` - Temel ROS2 düğümü örneği
- `robot_news_station.cpp` - Yayıncı (Publisher) düğümü
- `smartphone.cpp` - Abone (Subscriber) düğümü
- `hardware_status_publisher.cpp` - Donanım durumu yayıncısı

**Client-Server Uygulamaları:**
- `add_two_ints_server.cpp` - Servis sunucusu örneği
- `add_two_ints_client.cpp` - Servis istemcisi örneği
- `add_two_ints_client_no_oop.cpp` - Prosedürel stil örneği

**Şablonlar:**
- `template_cpp_node.cpp` - Yeni C++ düğümleri için başlangıç şablonu

### 3. **my_py_pkg**
Python dilinde yazılmış ROS2 düğümlerini içeren paket.

**Temel Uygulamalar:**
- `my_first_node.py` - Temel Python ROS2 düğümü
- `robot_news_station.py` - Python yayıncısı
- `smartphone.py` - Python abone
- `hardware_status_publisher.py` - Donanım durumu yayıncısı

**Client-Server Uygulamaları:**
- `add_two_ints_server.py` - Python servis sunucusu
- `add_two_ints_client.py` - Python servis istemcisi
- `add_two_ints_client_no_oop.py` - Prosedürel stil servis istemcisi
- `battery_client.py` - Özel batarya istemcisi

**LED Kontrol Sistemleri:**
- `led_panel_server.py` - LED panel sunucusu
- `led_panel_client.py` - LED panel istemcisi

**Aktivite Örnekleri:**
- `activity02_publisher.py` - Aktivite 2 yayıncısı
- `activity02_subscriber.py` - Aktivite 2 abone
- `camera_driver.py` - Kamera sürücüsü

**Şablonlar:**
- `template_python_node.py` - Yeni Python düğümleri için başlangıç şablonu

### 4. **my_robot_bringup**
Tüm ROS2 uygulamalarını başlatmak için launch dosyalarını ve konfigürasyonları içeren paket.

**Launch Dosyaları:**
- `number_app.launch.py` - Sayı yayıncı/abone uygulaması (Python)
- `number_app.launch.xml` - Sayı yayıncı/abone uygulaması (XML)
- `number_app_from_python.launch.xml` - Python launch dosyasını XML'den çağırma
- `robot_news_station.launch.xml` - Robot haber istasyonu uygulaması
- `turtlesim_catch_them_all.launch.xml` - Kaplumbağa avı oyunu uygulaması

**Konfigürasyon Dosyaları:**
- `number_app.yaml` - Sayısal uygulama parametreleri
- `robot_news_station.yaml` - Robot haber istasyonu parametreleri
- `catch_them_all_config.yaml` - Kaplumbağa avı oyunu parametreleri

### 5. **turtlesim_catch_them_all**
TurtleSim kullanarak kaplumbağa avı oyununu uygulayan eğitim projesi.

**Modüller:**
- `turtle_controller.py` - Kaplumbağa kontrolörü (hedefteki kaplumbağayı yakalar)
- `turtle_spawner.py` - Rastgele kaplumbağaları belirli aralıklarla oluşturan spawn sistemi

**Özellikler:**
- Rastgele kaplumbağa spawning
- En yakın veya sıradaki kaplumbağayı hedefleme
- Dinamik yapılandırma parametreleri
- Servis tabanlı iletişim

### 6. **yaml_params**
ROS2 parametreleri için YAML konfigürasyon dosyaları.

**Dosyalar:**
- `camera_params.yaml` - Kamera parametreleri
- `number_params.yaml` - Sayısal parametreler

## 🚀 Teknoloji Stack

- **ROS2** - Robot Operating System 2 (Temel Framework)
- **C++** - Yüksek performans gerektiren uygulamalar için
- **Python** - Hızlı geliştirme ve prototipleme için
- **CMake** - C++ projeleri build sistemi
- **Ament** - ROS2 build ve paket yönetim sistemi

## 📦 Gereksinimler

- **ROS2** (Tested with ROS2 distribution)
- **Python 3.8+**
- **C++11 veya üstü**
- **rclcpp** (ROS2 C++ client library)
- **rclpy** (ROS2 Python client library)

## 🔧 Kurulum ve Derleme

### 1. Ön Koşullar
```bash
# ROS2 ortamını aktifleştir
source /opt/ros/<distribution>/setup.bash
```

### 2. Workspace Derleme
```bash
cd ~/ros2_ws
colcon build
```

### 3. Yapı Ortamını Aktifleştir
```bash
source ~/ros2_ws/install/setup.bash
```

## 💡 Kullanım Örnekleri

### C++ Uygulaması Çalıştırma
```bash
# Robot News Station (Publisher)
ros2 run my_cpp_pkg robot_news_station

# Smartphone (Subscriber) - Başka bir terminal penceresinde
ros2 run my_cpp_pkg smartphone
```

### Python Uygulaması Çalıştırma
```bash
# Robot News Station (Publisher)
ros2 run my_py_pkg robot_news_station

# Smartphone (Subscriber) - Başka bir terminal penceresinde
ros2 run my_py_pkg smartphone
```

### Servis Server-Client Örneği
```bash
# Sunucu başlatma
ros2 run my_cpp_pkg add_two_ints_server

# İstemci çalıştırma (başka terminal)
ros2 run my_cpp_pkg add_two_ints_client 5 3
```

### Parametreler ile Çalıştırma
```bash
ros2 run my_py_pkg camera_driver --ros-args --params-file src/yaml_params/camera_params.yaml
```

## 📚 Proje Amacı

Bu proje aşağıdaki konuları öğrenmek ve uygulamak için tasarlanmıştır:

✅ **ROS2 Temel Kavramları**
- Düğümler (Nodes)
- Konular (Topics)
- Servisler (Services)
- Yayıncılar (Publishers) ve Aboneler (Subscribers)

✅ **Dil Seçimi**
- C++ ile yüksek performanslı uygulamalar
- Python ile hızlı prototipleme

✅ **İletişim Protokolleri**
- Pub-Sub modeli
- Senkron Server-Client iletişimi
- Parametreler ile dinamik konfigürasyon

✅ **Robotik Entegrasyonu**
- Donanım kontrolü (LED paneller)
- Sensör verisi işleme (Kamera, Batarya)
- Sistem durumu izleme

## 🎯 Mimari

```
┌─────────────────────────────────────────────────────────────┐
│                      ROS2 Middleware                        │
├─────────────────────────────────────────────────────────────┤
│  Publisher Nodes          │  Service Nodes    │  Parameters  │
│  ─────────────────        │  ──────────────   │  ───────────  │
│  • robot_news_station     │  • add_ints_srv   │  • camera.y  │
│  • camera_driver          │  • led_panel_srv  │  • numbers.y │
│  • hw_status_pub          │  • catch_turtle   │              │
├─────────────────────────────────────────────────────────────┤
│  Subscriber Nodes         │  Client Nodes     │              │
│  ─────────────────        │  ──────────────   │              │
│  • smartphone             │  • add_ints_cli   │              │
│  • battery_monitor        │  • led_panel_cli  │              │
│  • turtle_controller      │  • turtle_spawner │              │
└─────────────────────────────────────────────────────────────┘
```

## 🎮 Proje Örnekleri

### Kaplumbağa Avı Oyunu (Turtle Catch Game)
ROS2'nin güçlü özelliklerini göstermek için geliştirilen interaktif bir oyun.

**Nasıl Çalışır:**
1. `turtle_spawner` düğümü rastgele konumlarda kaplumbağaları oluşturur
2. `turtle_controller` düğümü en yakın (veya ilk) kaplumbağayı hedefler
3. TurtleSim simülasyonunda ana kaplumbağa hedef kaplumbağayı avlamaya çalışır
4. Başarılı yakalama durumunda hedef kaplumbağa yok edilir

**Çalıştırma:**
```bash
ros2 launch my_robot_bringup turtlesim_catch_them_all.launch.xml
```

### Sayı Yayıncı/Abone Uygulaması
Temel Pub-Sub (Publisher-Subscriber) desenini gösteren basit uygulamalar.

**Çalıştırma (Launch ile):**
```bash
ros2 launch my_robot_bringup number_app.launch.xml
```

### Robot Haber İstasyonu
Birden fazla robot örneğini paralel olarak çalıştıran uygulama.

**Çalıştırma:**
```bash
ros2 launch my_robot_bringup robot_news_station.launch.xml
```

## 📊 Gelişmiş Özellikler

✅ **Asenkron Servis Çağrıları** - `functools.partial` ile callback-based servis çağrıları
✅ **Dinamik Parametreler** - YAML dosyalarından parametreleri yükleme
✅ **Namespace & Remapping** - Birden fazla düğümü bir arada çalıştırma
✅ **Timer-based Loops** - Periyodik kontrol döngüleri
✅ **Msg/Srv Tanımlamaları** - Özel veri yapıları
✅ **Launch Files** - Python ve XML tabanlı başlatma sistemleri

**Son Güncelleme:** 2026-02-08
**Proje Durumu:** ✅ Tamamlandı

⭐ Faydalı bulduysanız, lütfen bu projeye star vermeyi unutmayın!
