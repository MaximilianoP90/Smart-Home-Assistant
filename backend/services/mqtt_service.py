import asyncio
import json
import logging
import threading
import paho.mqtt.client as mqtt_client

logger = logging.getLogger(__name__)

MQTT_BROKER = "localhost"
MQTT_PORT = 1883

class MQTTService:
    def __init__(self):
        self.client = None
        self._loop = None

    async def connect(self):
        self._loop = asyncio.get_event_loop()
        # Run the blocking paho MQTT in a background thread
        thread = threading.Thread(target=self._run_mqtt_thread, daemon=True)
        thread.start()

    def _run_mqtt_thread(self):
        """Runs paho MQTT in a background thread with automatic reconnect."""
        from database import AsyncSessionLocal
        from services.state_machine import state_machine

        def on_connect(client, userdata, flags, rc):
            if rc == 0:
                logger.info("Connected to MQTT Broker")
                client.subscribe("smart_home/#")
                client.subscribe("tuya/#")
            else:
                logger.error(f"Failed to connect to MQTT, return code {rc}")

        def on_message(client, userdata, msg):
            try:
                payload_str = msg.payload.decode()
                try:
                    payload = json.loads(payload_str)
                except json.JSONDecodeError:
                    if payload_str.strip().lower() in ['true', 'on', '1']:
                        payload = {"state": "ON"}
                    elif payload_str.strip().lower() in ['false', 'off', '0']:
                        payload = {"state": "OFF"}
                    else:
                        payload = {"state": payload_str}

                logger.info(f"Received message on {msg.topic}: {payload}")

                # Schedule the async handling in the main event loop
                if self._loop:
                    asyncio.run_coroutine_threadsafe(
                        self._handle_message(msg.topic, payload),
                        self._loop
                    )
            except Exception as e:
                logger.error(f"Error in MQTT on_message: {e}")

        def on_disconnect(client, userdata, rc):
            logger.warning(f"Disconnected from MQTT (rc={rc})")

        client = mqtt_client.Client()
        client.on_connect = on_connect
        client.on_message = on_message
        client.on_disconnect = on_disconnect
        client.reconnect_delay_set(min_delay=1, max_delay=10)

        self.client = client

        try:
            client.connect(MQTT_BROKER, MQTT_PORT, keepalive=60)
            client.loop_forever()  # Blocking loop with auto-reconnect
        except Exception as e:
            logger.error(f"MQTT thread error: {e}")

    async def _handle_message(self, topic: str, payload: dict):
        from database import AsyncSessionLocal
        from services.state_machine import state_machine
        async with AsyncSessionLocal() as db:
            await state_machine.handle_mqtt_feedback(db, topic, payload)

    async def publish(self, topic: str, payload):
        if self.client and self.client.is_connected():
            try:
                message = json.dumps(payload)
                result = self.client.publish(topic, message)
                result.wait_for_publish(timeout=2)
                logger.info(f"Published to {topic}: {message}")
            except Exception as e:
                logger.error(f"Failed to publish to {topic}: {e}")
        else:
            logger.warning(f"MQTT client not connected! Dropping message for {topic}")

mqtt_service = MQTTService()
