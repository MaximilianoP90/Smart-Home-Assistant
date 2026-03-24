import React from 'react';
import { useQuery } from '@tanstack/react-query';
import DeviceCard from '../components/DeviceCard';
import { fetchDevices, fetchScenes, triggerScene } from '../services/api';

export default function Dashboard() {
  const { data: devices } = useQuery({
    queryKey: ['devices'],
    queryFn: fetchDevices,
    initialData: [],
  });

  const { data: scenes } = useQuery({
    queryKey: ['scenes'],
    queryFn: fetchScenes,
    initialData: [],
  });

  return (
    <>
      {scenes && scenes.length > 0 && (
        <section className="mb-10">
          <h2 className="text-2xl font-semibold mb-6 text-gray-200">Scenes</h2>
          <div className="flex flex-wrap gap-4">
            {scenes.map(scene => (
              <button 
                key={scene.id}
                onClick={() => triggerScene(scene.id)}
                className="bg-purple-500/20 border border-purple-500/40 hover:bg-purple-500/30 text-purple-200 px-6 py-3 rounded-2xl transition-all font-medium text-lg flex items-center shadow-lg cursor-pointer"
              >
                <span className="mr-2">🎭</span>
                {scene.name}
              </button>
            ))}
          </div>
        </section>
      )}

      <section className="mb-10">
        <h2 className="text-2xl font-semibold mb-6 text-gray-200">Favorite Devices</h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-6">
          {devices.map(device => (
            <DeviceCard key={device.id} device={device} />
          ))}
          {devices.length === 0 && (
            <div className="col-span-full h-32 flex items-center justify-center border border-dashed border-gray-600 rounded-2xl bg-gray-800/30">
              <p className="text-gray-400">No favorite devices found. Go to 'Devices' to add some.</p>
            </div>
          )}
        </div>
      </section>
    </>
  );
}
