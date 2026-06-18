from flask import Flask, jsonify, request
import uuid  # Microsoft pipeline style unique tracking ID banane ke liye

app = Flask(__name__)

# 1. Base Welcome Route
@app.route('/', methods=['GET'])
def home():
    return jsonify({
        "status": "online",
        "message": "Welcome to DataForge AI - Governance Engine Server"
    })

# 2. Data Ingestion Endpoint (Microsoft Requirement)
@app.route('/api/ingest', methods=['POST'])
def ingest_data():
    # Baahar se aane waale JSON data ko read karna
    raw_data = request.get_json()
    
    if not raw_data:
        return jsonify({"error": "Invalid request, no data provided"}), 400
    
    # Clean text print bina kisi emoji ke
    print(f"\n[INGEST ENGINE] New Raw Data Received: {raw_data}")
    
    # Ek unique tracking ID generate karna (e.g., DF-a1b2c3d4)
    tracking_id = f"DF-{str(uuid.uuid4())[:8].upper()}"
    
    return jsonify({
        "status": "Success",
        "message": "Data securely routed to ingestion pipeline.",
        "transaction_id": tracking_id,
        "records_received": len(raw_data) if isinstance(raw_data, list) else 1
    }), 200

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)