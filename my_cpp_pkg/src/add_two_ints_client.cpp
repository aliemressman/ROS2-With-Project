#include "rclcpp/rclcpp.hpp"
#include "example_interfaces/srv/add_two_ints.hpp"

using namespace std::chrono_literals;
using namespace std::placeholders; // _1, _2 gibi yer tutucuları kullanabilmek için

// rclcpp::Node sınıfından miras alan kendi sınıfımızı oluşturuyoruz
class AddTwoIntsClientNode : public rclcpp::Node
{
    public:
        // Constructor: Düğüm ismini "add_two_ints_client" olarak belirliyoruz
        AddTwoIntsClientNode() : Node("add_two_ints_client")
        {
            // İstemciyi (Client) oluşturuyoruz. Kanal adı: "add_two_ints"
            client_ = this->create_client<example_interfaces::srv::AddTwoInts>("add_two_ints");
        }

        // Servisi çağırmak için kullanacağımız ana fonksiyon
        void callAddTwoInts(int a, int b)
        {
            // Servis sunucusu ayakta mı diye kontrol et, yoksa 1sn bekle ve tekrar dene
            while(!client_->wait_for_service(1s))
            {
                RCLCPP_INFO(this->get_logger(), "Servis henüz aktif değil, bekleniyor...");
            }

            // İsteği (Request) hazırlıyoruz
            auto request = std::make_shared<example_interfaces::srv::AddTwoInts::Request>();
            request->a = a;
            request->b = b;

            // İsteği asenkron olarak gönderiyoruz. 
            // Yanıt geldiğinde 'callbackCallAddTwoInts' fonksiyonu otomatik çalışacak.
            client_->async_send_request(
                request,
                std::bind(&AddTwoIntsClientNode::callbackCallAddTwoInts, this, _1));
        }

    private:
        // Yanıt geldiğinde tetiklenen 'Callback' fonksiyonu
        void callbackCallAddTwoInts(rclcpp::Client<example_interfaces::srv::AddTwoInts>::SharedFuture future)
        {
            try {
                // Future nesnesinden yanıtı alıyoruz
                auto response = future.get();
                RCLCPP_INFO(this->get_logger(), "Sonuç: %d", (int)response->sum);
            } catch (const std::exception &e) {
                RCLCPP_ERROR(this->get_logger(), "Servis çağrısı başarısız oldu.");
            }
        }

        // Sınıf içinde kullanacağımız Client nesnesi
        rclcpp::Client<example_interfaces::srv::AddTwoInts>::SharedPtr client_;
    
};

int main(int argc, char **argv){
    rclcpp::init(argc, argv);
    
    // Sınıfımızdan bir düğüm oluşturuyoruz
    auto node = std::make_shared<AddTwoIntsClientNode>();
    
    // Örnek bir servis çağrısı yapıyoruz (5 + 3)
    node->callAddTwoInts(5, 3);
    
    // Düğümü sürekli aktif tutuyoruz (Callback'lerin çalışması için şart)
    rclcpp::spin(node);
    
    rclcpp::shutdown();
    return 0;
}