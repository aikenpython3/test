import time
from gpiozero import OutputDevice

# Укажите здесь пин, который вы хотите протестировать
RELAY_PIN = 17  # GPIO 17 (физический пин 11)

def test_relay(pin):
    """
    Тестирует реле: включает на 10 секунд, затем выключает.
    Использует ту же логику, что и в основном проекте (active_high=False)
    """
    print(f"Тестирование реле на GPIO {pin}...")
    
    try:
        # Создаем устройство с такими же параметрами, как в основном проекте
        # active_high=False означает, что реле активируется низким уровнем
        relay = OutputDevice(pin, active_high=False, initial_value=False)
        
        # Включаем реле
        relay.on()
        print(f"Реле на GPIO {pin} ВКЛЮЧЕНО")
        
        # Ждем 10 секунд
        time.sleep(10)
        
        # Выключаем реле
        relay.off()
        print(f"Реле на GPIO {pin} ВЫКЛЮЧЕНО")
        
        # Освобождаем ресурсы
        relay.close()
        
    except Exception as e:
        print(f"Ошибка при тестировании реле на GPIO {pin}: {e}")

if __name__ == "__main__":
    # Тестируем указанный пин
    test_relay(RELAY_PIN)
    
    print("Тестирование завершено")