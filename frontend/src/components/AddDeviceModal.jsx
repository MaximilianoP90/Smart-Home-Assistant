import React, { useState } from 'react';
import { useQueryClient } from '@tanstack/react-query';
import { addDevice, addTuyaDevice } from '../services/api';

export default function AddDeviceModal({ isOpen, onClose }) {
  const queryClient = useQueryClient();
  const [integrationType, setIntegrationType] = useState('mqtt');
  const [formData, setFormData] = useState({
    name: '',
    mqtt_topic: '',
    room_id: '',
    device_type_id: '',
    tuya_id: '',
    tuya_key: '',
    tuya_ip: '',
    tuya_version: '3.3',
  });
  const [error, setError] = useState(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  if (!isOpen) return null;

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError(null);
    setIsSubmitting(true);

    try {
      if (integrationType === 'tuya') {
        const payload = {
          name: formData.name,
          mqtt_topic: `tuya/${formData.tuya_id}`,
          tuya_id: formData.tuya_id,
          tuya_key: formData.tuya_key,
          tuya_ip: formData.tuya_ip,
          tuya_version: formData.tuya_version || '3.3',
          is_active: true,
        };
        if (formData.room_id) payload.room_id = parseInt(formData.room_id, 10);
        if (formData.device_type_id) payload.device_type_id = parseInt(formData.device_type_id, 10);
        await addTuyaDevice(payload);
      } else {
        const payload = {
          name: formData.name,
          mqtt_topic: formData.mqtt_topic,
          is_active: true,
        };
        if (formData.room_id) payload.room_id = parseInt(formData.room_id, 10);
        if (formData.device_type_id) payload.device_type_id = parseInt(formData.device_type_id, 10);
        await addDevice(payload);
      }
      
      // Refresh device list
      queryClient.invalidateQueries({ queryKey: ['devices'] });
      onClose();
      // Reset form
      setFormData({ name: '', mqtt_topic: '', room_id: '', device_type_id: '', tuya_id: '', tuya_key: '', tuya_ip: '', tuya_version: '3.3' });
      setIntegrationType('mqtt');
    } catch (err) {
      setError(err.message || 'Failed to add device');
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm p-4 overflow-y-auto pt-20 pb-20">
      <div className="w-full max-w-md bg-gray-900 border border-gray-700 rounded-3xl p-6 shadow-2xl relative my-auto">
        <div className="flex justify-between items-center mb-6">
          <h2 className="text-xl font-bold">Add New Device</h2>
          <button onClick={onClose} className="text-gray-400 hover:text-white transition-colors">&times;</button>
        </div>

        {error && (
          <div className="bg-red-500/10 border border-red-500/30 text-red-400 p-3 rounded-xl mb-4 text-sm">
            {error}
          </div>
        )}

        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="flex gap-4 p-1 bg-gray-800 rounded-xl mb-4">
            <button
              type="button"
              className={`flex-1 py-2 text-sm font-medium rounded-lg transition-colors ${integrationType === 'mqtt' ? 'bg-indigo-600 text-white shadow-md' : 'text-gray-400 hover:text-white hover:bg-gray-700'}`}
              onClick={() => setIntegrationType('mqtt')}
            >
              Generic MQTT
            </button>
            <button
              type="button"
              className={`flex-1 py-2 text-sm font-medium rounded-lg transition-colors ${integrationType === 'tuya' ? 'bg-indigo-600 text-white shadow-md' : 'text-gray-400 hover:text-white hover:bg-gray-700'}`}
              onClick={() => setIntegrationType('tuya')}
            >
              Tuya / Nexxt Bulb
            </button>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-400 mb-1">Device Name *</label>
            <input
              type="text"
              name="name"
              required
              value={formData.name}
              onChange={handleChange}
              placeholder="e.g. Living Room Lamp"
              className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-2 focus:outline-none focus:border-indigo-500 transition-colors text-gray-100"
            />
          </div>

          {integrationType === 'mqtt' ? (
            <div>
              <label className="block text-sm font-medium text-gray-400 mb-1">MQTT Topic *</label>
              <input
                type="text"
                name="mqtt_topic"
                required={integrationType === 'mqtt'}
                value={formData.mqtt_topic}
                onChange={handleChange}
                placeholder="zigbee2mqtt/living_room_lamp"
                className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-2 focus:outline-none focus:border-indigo-500 transition-colors text-gray-100"
              />
            </div>
          ) : (
            <>
              <div>
                <label className="block text-sm font-medium text-gray-400 mb-1">Device ID *</label>
                <input
                  type="text"
                  name="tuya_id"
                  required={integrationType === 'tuya'}
                  value={formData.tuya_id}
                  onChange={handleChange}
                  placeholder="Tuya Device ID"
                  className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-2 focus:outline-none focus:border-indigo-500 transition-colors text-gray-100 mt-1"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-400 mb-1">Local Key *</label>
                <input
                  type="text"
                  name="tuya_key"
                  required={integrationType === 'tuya'}
                  value={formData.tuya_key}
                  onChange={handleChange}
                  placeholder="Tuya Local Key"
                  className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-2 focus:outline-none focus:border-indigo-500 transition-colors text-gray-100 mt-1"
                />
              </div>
              <div className="grid grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-400 mb-1">IP Address *</label>
                  <input
                    type="text"
                    name="tuya_ip"
                    required={integrationType === 'tuya'}
                    value={formData.tuya_ip}
                    onChange={handleChange}
                    placeholder="192.168.1.100"
                    className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-2 focus:outline-none focus:border-indigo-500 transition-colors text-gray-100"
                  />
                </div>
                <div>
                  <label className="block text-sm font-medium text-gray-400 mb-1">Version</label>
                  <input
                    type="text"
                    name="tuya_version"
                    value={formData.tuya_version}
                    onChange={handleChange}
                    placeholder="3.3"
                    className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-2 focus:outline-none focus:border-indigo-500 transition-colors text-gray-100"
                  />
                </div>
              </div>
            </>
          )}

          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-400 mb-1">Room ID (Optional)</label>
              <input
                type="number"
                name="room_id"
                value={formData.room_id}
                onChange={handleChange}
                placeholder="1"
                className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-2 focus:outline-none focus:border-indigo-500 transition-colors text-gray-100"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-400 mb-1">Type ID (Optional)</label>
              <input
                type="number"
                name="device_type_id"
                value={formData.device_type_id}
                onChange={handleChange}
                placeholder="2"
                className="w-full bg-gray-800 border border-gray-700 rounded-xl px-4 py-2 focus:outline-none focus:border-indigo-500 transition-colors text-gray-100"
              />
            </div>
          </div>

          <div className="pt-4 flex justify-end gap-3">
            <button
              type="button"
              onClick={onClose}
              className="px-5 py-2 rounded-xl text-gray-300 hover:bg-gray-800 transition-colors"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={isSubmitting}
              className="bg-indigo-600 hover:bg-indigo-500 text-white px-5 py-2 rounded-xl transition-all shadow-lg hover:shadow-indigo-500/25 disabled:opacity-50 flex items-center"
            >
              {isSubmitting ? 'Adding...' : 'Add Device'}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}
