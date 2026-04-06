from flask import Flask, jsonify
import requests

app = Flask(__name__)

YANDEX_TOKEN = 'y0__xC5873UBRjL_D4gvcnt4BYw9p7l2QcF4HXB_c98L0r7mla7_1mjz5D8yg' 

SCENARIO_ID = 'f3cadbec-be7a-436b-9ceb-49cd7242b2be'

@app.route('/toggle-light', methods=['POST', 'GET'])
def trigger_scenario():
    url = f'https://api.iot.yandex.net/v1.0/scenarios/{SCENARIO_ID}/actions'
    
    headers = {
        'Authorization': f'Bearer {YANDEX_TOKEN}'
    }
    
    try:
        # Отправляем POST-запрос. json={} имитирует пустое JSON-тело из быстрых команд
        response = requests.post(url, headers=headers, json={})
        
        # Проверяем, что запрос прошел успешно (код 200)
        response.raise_for_status() 
        
        return jsonify({
            "status": "success", 
            "message": "Сценарий успешно запущен",
            "yandex_response": response.json() if response.text else "No content"
        }), 200
        
    except requests.exceptions.RequestException as e:
        # Если API Яндекса вернет ошибку сервер отдаст 500
        return jsonify({
            "status": "error", 
            "message": str(e)
        }), 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)

