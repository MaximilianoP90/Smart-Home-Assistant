import React, { useState } from 'react';
import { Lightbulb } from 'lucide-react';

export default function DeviceCard({ device }) {
  const [isActive, setIsActive] = useState(device.state === 'ON');
  const [isLoading, setIsLoading] = useState(false);

  const handleToggle = async (e) => {
    e.stopPropagation();
    const nextState = isActive ? 'OFF' : 'ON';
    
    // Optimistic update — flip the switch immediately
    setIsActive(!isActive);
    setIsLoading(true);

    try {
      const resp = await fetch(`http://localhost:8000/devices/${device.id}/command`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ state: nextState })
      });
      if (!resp.ok) {
        // Revert on failure
        setIsActive(isActive);
      }
    } catch (e) {
      console.error("Failed to toggle device", e);
      setIsActive(isActive); // revert on error
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <div
      onClick={handleToggle}
      className={`relative p-6 rounded-3xl overflow-hidden transition-all duration-300 transform hover:scale-105 hover:shadow-2xl cursor-pointer
        ${isActive ? 'bg-gradient-to-br from-indigo-500/20 to-purple-600/20 border-indigo-400/50' : 'bg-gray-800/40 border-gray-700/50'} 
        backdrop-blur-xl border`}
    >
      <div className="flex justify-between items-start mb-4">
        <div className={`p-3 rounded-full ${isActive ? 'bg-indigo-500 text-white' : 'bg-gray-700 text-gray-400'}`}>
          <Lightbulb size={24} />
        </div>
        {/* Toggle switch */}
        <div
          className={`w-12 h-6 rounded-full relative shadow-inner transition-colors duration-300 ${isActive ? 'bg-indigo-500' : 'bg-gray-600'} ${isLoading ? 'opacity-60' : ''}`}
        >
          <div className={`absolute top-1 w-4 h-4 rounded-full bg-white shadow transition-all duration-300 ${isActive ? 'left-7' : 'left-1'}`} />
        </div>
      </div>
      <div>
        <h3 className="text-xl font-semibold text-gray-100">{device.name}</h3>
        <p className={`text-sm mt-1 ${isActive ? 'text-indigo-300' : 'text-gray-500'}`}>
          {isLoading ? 'Updating...' : isActive ? 'Active' : 'Offline'}
        </p>
      </div>

      {isActive && (
        <div className="absolute inset-0 bg-indigo-500/10 blur-xl -z-10 rounded-3xl pointer-events-none mix-blend-screen" />
      )}
    </div>
  );
}
